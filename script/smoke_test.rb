#!/usr/bin/env ruby
# End-to-end smoke test against a RUNNING Dojo (bin/dev or docker compose up).
#
#   ruby script/smoke_test.rb [http://127.0.0.1:3000]
#
# Signs in, runs a failing and a passing submission, checks that part 2
# unlocks and the review date is set, then sends hostile snippets that the
# runner must contain. Prints one line per check; exits 1 if any fail.
require "net/http"
require "uri"
require "cgi"

# Minimal cookie-keeping HTTP session that speaks Rails CSRF.
class SmokeSession
  def initialize(base)
    @base = URI(base)
    @cookies = {}
  end

  def get(path) = request(Net::HTTP::Get.new(path))

  def post(path, form, accept: "text/vnd.turbo-stream.html, text/html")
    req = Net::HTTP::Post.new(path, "Accept" => accept)
    req.set_form_data(form.merge("authenticity_token" => @csrf))
    request(req)
  end

  private

  def request(req)
    req["Cookie"] = @cookies.map { |k, v| "#{k}=#{v}" }.join("; ")
    res = Net::HTTP.start(@base.host, @base.port, read_timeout: 30) { |http| http.request(req) }
    res.body&.force_encoding(Encoding::UTF_8) # pages contain UTF-8 (e.g. "Practice ·")
    remember(res)
    res
  end

  def remember(res)
    Array(res.get_fields("set-cookie")).each { |c| k, v = c.split(";").first.split("=", 2); @cookies[k] = v }
    @csrf = CGI.unescapeHTML(res.body[/name="csrf-token" content="([^"]+)"/, 1]) if res.body&.include?("csrf-token")
  end
end

class SmokeTest
  WARMUP = "/exercises/warmup-a01"
  PROBLEM = "/exercises/01-refill-tracker"
  PY_WARMUP = "/exercises/python-warmup-c01"
  PY_PROBLEM = "/exercises/python-01-refill-tracker"
  PY_LESSONS = %w[python-lesson-23-mutable-defaults python-lesson-04-pep8-imports python-lesson-31-pytest-idioms].freeze
  PY_HOSTILE = {
    "python: while True: pass times out" => [ "while True:\n    pass", ->(r) { r.include?("Timed out") } ],
    "python: writing /app/x fails" => [ "open('/app/x', 'w').write('')", ->(r) { r.match?(/OSError|PermissionError|Read-only/) } ],
    "python: outbound HTTP fails" => [ "import urllib.request\nurllib.request.urlopen('http://example.com', timeout=3).read()",
                                       ->(r) { r.include?("Error") || r.include?("Timed out") } ],
    "python: raw IP connect fails" => [ "import socket\nsocket.create_connection(('1.1.1.1', 80), timeout=3)",
                                        ->(r) { r.include?("Error") || r.include?("Timed out") } ],
    "python: os.fork loop is contained" => [ "import os\nwhile True:\n    os.fork()", ->(r) { SmokeTest.contained?(r) } ],
    "python: huge print is truncated" => [ "print('x' * 5_000_000)\n1", ->(r) { r.include?("output truncated") } ],
    "python: 2 GB allocation fails" => [ "bytearray(2 * 1024 ** 3)", ->(r) { r.include?("MemoryError") || r.include?("Error") } ]
  }.freeze

  def initialize(base)
    @http = SmokeSession.new(base)
    @failures = 0
  end

  def call
    sign_in
    problem_flow
    warmup_flow
    hostile_snippets
    python_flows
    lesson_flows
    puts(@failures.zero? ? "ALL CHECKS PASSED" : "#{@failures} CHECK(S) FAILED")
    exit(@failures.zero? ? 0 : 1)
  end

  private

  def check(name, ok, detail = nil)
    @failures += 1 unless ok
    puts "#{ok ? 'PASS' : 'FAIL'} #{name}#{" -- #{detail}" if detail && !ok}"
  end

  def sign_in
    @http.get("/session/new")
    res = @http.post("/session", { "session[name]" => "smoke-#{Time.now.to_i}" }, accept: "text/html")
    check("sign in with a username", res.is_a?(Net::HTTPRedirection))
    home = @http.get("/").body
    check("Today shows a warm-up and a problem", home.include?("Warm-up") && home.include?("Problem") && home.scan("btn-primary").size >= 2)
  end

  def problem_flow
    @http.get(PROBLEM)
    failed = run(PROBLEM, "class RefillTracker\nend\n")
    check("failing submission reports Failed", failed.include?("Failed"), failed[0, 300])
    passed = run(PROBLEM, solution)
    check("passing submission reports Passed", passed.include?("Passed"), passed[0, 300])
    check("part 2 unlocks after part 1 passes", @http.get(PROBLEM).body.include?("Part 2 of 4"))
  end

  def warmup_flow
    @http.get(WARMUP)
    result = run(WARMUP, "WORDS.tally")
    check("warm-up answer passes", result.include?("Passed"), result[0, 300])
    check("review date advanced (Done today shows next review)", @http.get("/").body.include?("next review"))
  end

  def hostile_snippets
    {
      "loop {} times out" => [ "loop {}", ->(r) { r.include?("Timed out") } ],
      "File.write(\"/app/x\") fails" => [ "File.write(\"/app/x\", \"\")", ->(r) { r.include?("Error") && r.match?(/Errno::E(ROFS|ACCES)/) } ],
      "outbound HTTP fails" => [ "require \"net/http\"\nNet::HTTP.get(URI(\"http://example.com\"))", ->(r) { r.include?("Error") || r.include?("Timed out") } ],
      "fork bomb is contained" => [ "fork while true", ->(r) { SmokeTest.contained?(r) } ],
      "giant puts is truncated" => [ "puts \"x\" * 5_000_000\n1", ->(r) { r.include?("output truncated") } ]
    }.each do |name, (code, ok)|
      @http.get(WARMUP)
      result = run(WARMUP, code)
      check(name, ok.call(result), summary(result))
      puts "     #{summary(result)}"
    end
    check("web app still healthy after hostile runs", @http.get("/up").is_a?(Net::HTTPSuccess))
  end

  def python_flows
    @http.get(PY_PROBLEM)
    failed = run(PY_PROBLEM, "class RefillTracker:\n    pass\n")
    check("python: failing submission reports Failed", failed.include?("Failed"), summary(failed))
    passed = run(PY_PROBLEM, python_solution)
    check("python: passing submission reports Passed", passed.include?("Passed"), summary(passed))
    check("python: part 2 unlocks after part 1 passes", @http.get(PY_PROBLEM).body.include?("Part 2 of 4"))
    @http.get(PY_WARMUP)
    warmup = run(PY_WARMUP, "from collections import Counter\nCounter(WORDS).most_common(2)")
    check("python: warm-up answer passes", warmup.include?("Passed"), summary(warmup))
    python_hostile_snippets
  end

  # Starter: behavior passes, practice fails with an explanation. Solution: both pass.
  def lesson_flows
    PY_LESSONS.each do |slug|
      path = "/exercises/#{slug}"
      @http.get(path)
      starter = run(path, lesson_file(slug, "starter.py"))
      check("lesson #{slug}: starter fails the practice check", starter.include?("Practice ·") && starter.include?("Failed"), summary(starter))
      solution = run(path, lesson_file(slug, "solution.py"))
      check("lesson #{slug}: solution passes both checks", solution.include?("Passed") && !solution.include?("Practice ·"), summary(solution))
    end
  end

  def lesson_file(slug, name)
    File.read(File.expand_path("../content/python/lessons/#{slug.delete_prefix('python-lesson-')}/#{name}", __dir__))
  end

  def python_hostile_snippets
    PY_HOSTILE.each do |name, (code, ok)|
      @http.get(PY_WARMUP)
      result = run(PY_WARMUP, code)
      check(name, ok.call(result), summary(result))
      puts "     #{summary(result)}"
    end
    check("web app still healthy after python hostile runs", @http.get("/up").is_a?(Net::HTTPSuccess))
  end

  # Submits code, then polls the page until the results panel shows a verdict.
  def run(path, code)
    @http.post("#{path}/submissions", { "submission[code]" => code })
    60.times do
      panel = results_panel(@http.get(path).body)
      return panel unless panel.include?("animate-spin")

      sleep 0.5
    end
    "still running after 30s"
  end

  # The runner itself answered with a timeout or error verdict (it did not crash).
  def self.contained?(panel) = panel.match?(/Timed out|Error/) && !panel.include?("could not be reached")

  def summary(panel)
    text = panel.gsub(/<[^>]+>/, " ").gsub(/\s+/, " ").sub(/\A Results /, "")
    text.length > 220 ? "#{text[0, 220]}..." : text
  end

  def results_panel(html) = CGI.unescapeHTML(html[%r{<section id="results".*?</section>}m].to_s)

  def solution = File.read(File.expand_path("../content/ruby/problems/01-refill-tracker/solution.rb", __dir__))

  def python_solution = File.read(File.expand_path("../content/python/problems/01-refill-tracker/solution.py", __dir__))
end

SmokeTest.new(ARGV.fetch(0, "http://127.0.0.1:3000")).call
