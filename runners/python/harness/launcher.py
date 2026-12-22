"""Applies rlimits to itself, then execs the run. Avoids subprocess's
preexec_fn, which is unsafe in the threaded HTTP server."""

import json
import os
import resource
import sys

if __name__ == "__main__":
    for name, value in json.loads(sys.argv[1]).items():
        resource.setrlimit(getattr(resource, name), (value, value))
    os.execv(sys.argv[2], sys.argv[2:])
