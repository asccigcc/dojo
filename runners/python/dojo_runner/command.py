"""argv per run mode. Harness code loads before any learner code."""

import sys

from . import HARNESS_DIR


def command_for(request) -> list[str]:
    if request.mode == "pytest":
        return [sys.executable, "-m", "pytest", request.entry, "-q", "--no-header", "--color=no",
                "-p", "no:cacheprovider", "-p", "dojo_pytest_plugin", "-o", "addopts=", "--rootdir", "."]
    return [sys.executable, str(HARNESS_DIR / "dojo_expression.py")]
