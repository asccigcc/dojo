"""Spawns one command in its own session (process group) under rlimits,
SIGKILLs the whole group at the wall-clock timeout, and bounds the output."""

import json
import os
import signal
import subprocess
import sys
import time
from dataclasses import dataclass

from . import HARNESS_DIR
from .bounded_reader import BoundedReader
from .limits import spawn_limits

OUTPUT_LIMIT = 64 * 1024
BASE_PATH = "/usr/local/bin:/usr/bin:/bin"
LAUNCHER = str(HARNESS_DIR / "launcher.py")


@dataclass(frozen=True)
class Outcome:
    exit_status: int | None
    timed_out: bool
    stdout: str
    stderr: str
    duration_ms: int


class Sandbox:
    def __init__(self, output_limit: int = OUTPUT_LIMIT):
        self.output_limit = output_limit

    def run(self, command: list[str], cwd: str, env: dict, timeout_s: int) -> Outcome:
        """Runs argv with exactly `env` as its environment."""
        started = time.monotonic()
        argv = [sys.executable, LAUNCHER, json.dumps(spawn_limits(timeout_s)), *command]
        process = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE, start_new_session=True, close_fds=True)
        readers = [BoundedReader(process.stdout, self.output_limit).start(),
                   BoundedReader(process.stderr, self.output_limit).start()]
        timed_out = _wait(process, timeout_s)
        _kill_group(process.pid)  # also reaps anything the program forked
        return Outcome(exit_status=process.returncode, timed_out=timed_out, stdout=readers[0].value(),
                       stderr=readers[1].value(), duration_ms=round((time.monotonic() - started) * 1000))


def _wait(process: subprocess.Popen, timeout_s: int) -> bool:
    try:
        process.wait(timeout_s)
        return False
    except subprocess.TimeoutExpired:
        _kill_group(process.pid)
        process.wait()
        return True


def _kill_group(pid: int) -> None:
    try:
        os.killpg(pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        pass
