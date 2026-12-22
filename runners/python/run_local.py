"""Test-only CLI: reads one /run payload as JSON on stdin, prints the response.

Used by the Rails content spec to prove reference solutions pass through the
real harness. UNSANDBOXED; the web app never calls this.
"""

import json
import sys

from dojo_runner.executor import Executor
from dojo_runner.run_request import RunRequest

if __name__ == "__main__":
    request = RunRequest.from_payload(json.load(sys.stdin))
    json.dump(Executor().call(request), sys.stdout)
