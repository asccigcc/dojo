require "rails_helper"

RSpec.describe Checks do
  it "builds a Ruby minitest payload with the Ruby helper" do
    exercise = build(:exercise, :problem)

    payload = described_class.payload_for(exercise, "code", part: 2)

    expect(payload).to include(mode: "minitest", entry: "tests/counter_test.rb", env: { "PART" => "2" })
    expect(payload[:files].keys).to eq(%w[tests/test_helper.rb tests/counter_test.rb work/counter.rb])
  end

  it "builds a Python pytest payload with the Python helper" do
    exercise = build(:exercise, :problem, :python_problem)

    payload = described_class.payload_for(exercise, "code", part: 1)

    expect(payload).to include(mode: "pytest", entry: "tests/test_counter.py")
    expect(payload[:files].keys).to eq(%w[tests/dojo_helper.py tests/test_counter.py work/counter.py])
    expect(payload[:files]["work/counter.py"]).to eq("code")
  end

  it "builds a Python expression payload with .py files" do
    payload = described_class.payload_for(build(:exercise, :python), "Counter(WORDS)", part: 1)

    expect(payload).to include(mode: "expression")
    expect(payload[:files]).to eq("prelude.py" => "WORDS = ['a', 'b', 'a']", "answer.py" => "Counter(WORDS)",
      "expected.py" => "{'a': 2, 'b': 1}")
  end

  it "builds a lesson payload with the practice rules aimed at the learner's file" do
    payload = described_class.payload_for(build(:exercise, :lesson), "code", part: 1)

    expect(payload).to include(mode: "lesson", entry: "tests/test_lesson.py")
    expect(payload[:files].keys).to eq(%w[tests/dojo_helper.py tests/test_lesson.py work/practice.py])
    expect(payload[:practice]).to include("target" => "work/practice.py", "ruff" => [ "B006" ])
  end
end
