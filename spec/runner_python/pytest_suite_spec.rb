require "rails_helper"
require "open3"

# Runs the Python runner's own pytest suite (runners/python/tests) so a plain
# `bundle exec rspec` covers both runners.
RSpec.describe "Python runner test suite" do
  it "passes" do
    output, status = Open3.capture2e(PythonRunnerEnv.python, "-m", "pytest", "tests", "-q", "-p", "no:cacheprovider",
      chdir: PythonRunnerEnv::RUNNER_DIR.to_s)

    expect(status).to be_success, output
    expect(output).to match(/\d+ passed/)
  end
end
