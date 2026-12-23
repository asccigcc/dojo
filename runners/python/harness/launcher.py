"""Applies rlimits to itself, then execs the run. Avoids subprocess's
preexec_fn, which is unsafe in the threaded HTTP server.

It also volunteers this process tree as the OOM killer's first choice: if a
run (say, a fork bomb) fills the container's memory cgroup, the kernel kills
the run instead of the long-lived runner server. Raising oom_score_adj needs
no privileges; lowering it would.
"""

import json
import os
import resource
import sys

OOM_SCORE_ADJ = "/proc/self/oom_score_adj"


def prefer_oom_kill(path: str = OOM_SCORE_ADJ) -> None:
    try:
        with open(path, "w") as handle:
            handle.write("1000")
    except OSError:
        pass  # not Linux (dev mode on macOS): nothing to adjust


def apply_limits(limits: dict) -> None:
    for name, value in limits.items():
        resource.setrlimit(getattr(resource, name), (value, value))


if __name__ == "__main__":
    prefer_oom_kill()
    apply_limits(json.loads(sys.argv[1]))
    os.execv(sys.argv[2], sys.argv[2:])
