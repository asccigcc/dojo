"""rlimits applied by harness/launcher.py before it execs the run.

Address-space and process-count caps are Linux-only: macOS counts every
process of the user against RLIMIT_NPROC and rejects most RLIMIT_AS values,
so the dev-only local runner skips them (it is labeled NOT SANDBOXED).
"""

import os
import sys

MB = 1024 * 1024


def spawn_limits(timeout_s: int, linux: bool | None = None) -> dict:
    """Maps resource.RLIMIT_* names to the value applied as soft and hard limit."""
    limits = {"RLIMIT_CPU": timeout_s + 1, "RLIMIT_FSIZE": MB, "RLIMIT_NOFILE": 256, "RLIMIT_CORE": 0}
    if sys.platform.startswith("linux") if linux is None else linux:
        limits["RLIMIT_AS"] = int(os.environ.get("DOJO_MAX_MEMORY_MB", "768")) * MB
        limits["RLIMIT_NPROC"] = int(os.environ.get("DOJO_MAX_PROCS", "64"))
    return limits
