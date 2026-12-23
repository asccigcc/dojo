"""Shared by every problem's tests: PART gating and the import path.

PART unlocks tests progressively so later parts stay hidden while you work.
Importing this module also puts work/ (your code) on sys.path.
"""

import os
import sys
from pathlib import Path

import pytest

PART = int(os.environ.get("PART", "1"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "work"))


def part(number: int) -> None:
    """Skips the calling test until PART reaches `number`."""
    if PART < number:
        pytest.skip(f"unlocks at part {number}")
