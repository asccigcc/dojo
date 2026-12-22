"""Executes untrusted Python in a throwaway workspace under OS resource limits.

The HTTP layer (dojo_runner.app) is a thin shell over dojo_runner.executor,
mirroring runners/ruby so the web app sees one API for every language.
"""

import os
from pathlib import Path

HARNESS_DIR = Path(__file__).resolve().parent.parent / "harness"


class InvalidRequest(Exception):
    """A /run payload is malformed or asks for something unsafe."""


def sandboxed() -> bool:
    """True when running inside the hardened container."""
    return os.environ.get("DOJO_SANDBOXED") == "1"
