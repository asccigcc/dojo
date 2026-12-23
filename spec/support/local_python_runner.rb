require "open3"

# Test-only Python counterpart of LocalRunner: pipes the payload into
# runners/python/run_local.py, which runs the real Python harness on this
# machine (unsandboxed). Never used by the app itself.
class LocalPythonRunner
  def run(payload)
    output, errors, status = Open3.capture3(PythonRunnerEnv.python, "run_local.py",
      stdin_data: payload.to_json, chdir: PythonRunnerEnv::RUNNER_DIR.to_s)
    raise "Python runner crashed: #{errors}" unless status.success?

    RunResult.from_response(JSON.parse(output))
  end
end

# Picks the local test runner for a language.
module LocalRunners
  def self.for(language) = { "ruby" => LocalRunner, "python" => LocalPythonRunner }.fetch(language).new
end
