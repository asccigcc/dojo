# Locates the Python used to exercise runners/python locally (unsandboxed,
# test-only). Created by runners/python/bin/setup; override with DOJO_PYTHON.
module PythonRunnerEnv
  RUNNER_DIR = Rails.root.join("runners/python")

  def self.python
    path = ENV.fetch("DOJO_PYTHON") { RUNNER_DIR.join(".venv/bin/python").to_s }
    return path if File.executable?(path)

    raise "Python runner env missing at #{path}. Run runners/python/bin/setup (needs Python 3.12+)."
  end
end
