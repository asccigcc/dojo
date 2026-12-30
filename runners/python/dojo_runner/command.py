"""argv per run mode. Harness code loads before any learner code."""

import sys

from . import HARNESS_DIR


def command_for(request) -> list[str]:
    if request.mode in ("pytest", "lesson"):
        return [sys.executable, "-m", "pytest", request.entry, "-q", "--no-header", "--color=no",
                "-p", "no:cacheprovider", "-p", "dojo_pytest_plugin", "-o", "addopts=", "--rootdir", "."]
    return [sys.executable, str(HARNESS_DIR / "dojo_expression.py")]


def practice_command() -> list[str]:
    """The lesson practice check (ruff + AST); it never executes learner code."""
    return [sys.executable, str(HARNESS_DIR / "dojo_practice.py")]
