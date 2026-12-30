"""Payload builders shared by the runner tests."""

HELPER = '''import os
import sys
from pathlib import Path

import pytest

PART = int(os.environ.get("PART", "1"))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "work"))


def part(number):
    if PART < number:
        pytest.skip(f"unlocks at part {number}")
'''

COUNTER_TEST = '''from dojo_helper import part
from counter import Counter


def test_part1_starts_at_zero():
    assert Counter().value == 0


def test_part2_increments():
    part(2)
    counter = Counter()
    counter.increment()
    assert counter.value == 1
'''


def build_pytest_payload(code, part="1", timeout_s=5):
    return {"mode": "pytest", "entry": "tests/test_counter.py", "env": {"PART": part}, "timeout_s": timeout_s,
            "files": {"tests/dojo_helper.py": HELPER, "tests/test_counter.py": COUNTER_TEST, "work/counter.py": code}}


def expression_payload_for(answer, expected="[1, 2]", prelude="NUMS = [2, 1]", timeout_s=5):
    return {"mode": "expression", "timeout_s": timeout_s,
            "files": {"prelude.py": prelude, "answer.py": answer, "expected.py": expected}}


LESSON_TEST = '''from dojo_helper import part
from practice import add_item


def test_appends():
    assert add_item("a", []) == ["a"]


def test_calls_do_not_share_state():
    assert add_item("a") == ["a"]
    assert add_item("b") == ["b"]
'''

MUTABLE_DEFAULT = "def add_item(item, bucket=[]):\n    bucket.append(item)\n    return bucket\n"
FIXED = "def add_item(item, bucket=None):\n    bucket = [] if bucket is None else bucket\n    bucket.append(item)\n    return bucket\n"


def lesson_payload(code, ruff=("B006",), checks=(), explain=None, test=LESSON_TEST):
    return {"mode": "lesson", "entry": "tests/test_lesson.py", "timeout_s": 5,
            "files": {"tests/dojo_helper.py": HELPER, "tests/test_lesson.py": test, "work/practice.py": code},
            "practice": {"target": "work/practice.py", "ruff": list(ruff), "ast": list(checks),
                         "explain": explain or {"B006": "Use None as the default and create the list inside."}}}
