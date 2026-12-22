import os
import time

from payloads import expression_payload_for as expression_payload, build_pytest_payload as pytest_payload

from dojo_runner.executor import Executor
from dojo_runner.run_request import RunRequest

SOLUTION = """class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1
"""


def run(payload):
    return Executor().call(RunRequest.from_payload(payload))


class TestPytestMode:
    def test_passes_with_counts_from_the_json_plugin(self):
        result = run(pytest_payload(SOLUTION, part="2"))
        assert result["status"] == "passed"
        assert result["tests"] | {} == {"runs": 2, "assertions": 0, "failures": 0, "errors": 0, "skips": 0}

    def test_locked_parts_are_skipped(self):
        result = run(pytest_payload("class Counter:\n    value = 0\n", part="1"))
        assert result["status"] == "passed"
        assert result["tests"]["skips"] == 1

    def test_failures_carry_the_test_name_and_assertion(self):
        result = run(pytest_payload("class Counter:\n    value = 7\n"))
        assert result["status"] == "failed"
        failure = result["failures"][0]
        assert failure["name"] == "test_part1_starts_at_zero"
        assert failure["kind"] == "failure"
        assert "7 == 0" in failure["message"]

    def test_exceptions_in_a_test_count_as_errors(self):
        result = run(pytest_payload("class Counter:\n    @property\n    def value(self):\n        raise KeyError('x')\n"))
        assert result["status"] == "failed"
        assert result["tests"]["errors"] == 1
        assert result["failures"][0]["kind"] == "error"

    def test_a_syntax_error_in_the_code_is_an_error(self):
        result = run(pytest_payload("class Counter(:\n"))
        assert result["status"] == "error"
        assert "SyntaxError" in (result["failures"][0]["message"] + result["stdout"])


class TestExpressionMode:
    def test_passes_when_the_last_expression_equals_expected(self):
        assert run(expression_payload("sorted(NUMS)"))["status"] == "passed"

    def test_fails_showing_expected_and_actual(self):
        result = run(expression_payload("NUMS"))
        assert result["status"] == "failed"
        assert result["failures"][0]["message"] == "Expected: [1, 2]\n  Actual: [2, 1]"

    def test_numeric_types_must_match(self):
        assert run(expression_payload("7 / 2", expected="3"))["status"] == "failed"
        assert run(expression_payload("7 // 2", expected="3"))["status"] == "passed"
        assert run(expression_payload("1", expected="True"))["status"] == "failed"

    def test_dict_subclasses_compare_as_dicts(self):
        payload = expression_payload("from collections import Counter\nCounter('aab')", expected="{'a': 2, 'b': 1}")
        assert run(payload)["status"] == "passed"

    def test_exceptions_are_errors_with_a_location(self):
        result = run(expression_payload("x = 1\nNUMS[9]"))
        assert result["status"] == "error"
        assert result["failures"][0]["message"].startswith("IndexError")
        assert result["failures"][0]["location"] == "answer.py:2"

    def test_an_answer_ending_in_a_statement_returns_none(self):
        assert run(expression_payload("x = sorted(NUMS)", expected="None"))["status"] == "passed"

    def test_mutating_the_data_cannot_change_the_expected_value(self):
        assert run(expression_payload("NUMS.sort()\nNUMS", expected="sorted(NUMS)"))["status"] == "passed"
        assert run(expression_payload("NUMS.append(0)\nNUMS", expected="NUMS"))["status"] == "failed"

    def test_dataclasses_work_in_answers(self):
        code = "from dataclasses import dataclass\n@dataclass\nclass P:\n    x: int\nP(1) == P(1)"
        assert run(expression_payload(code, expected="True"))["status"] == "passed"


class TestLimits:
    def test_infinite_loop_times_out(self):
        result = run(expression_payload("while True:\n    pass", timeout_s=1))
        assert result["status"] == "timeout"
        assert result["duration_ms"] < 3000

    def test_giant_print_is_truncated(self):
        result = run(expression_payload("print('x' * 1_000_000)\nsorted(NUMS)"))
        assert len(result["stdout"].encode()) < 66 * 1024
        assert "output truncated" in result["stdout"]

    def test_forked_children_are_killed_with_the_group(self):
        code = "import os, sys, time\npid = os.fork()\nif pid == 0:\n    time.sleep(30)\nprint(pid, flush=True)\ntime.sleep(30)"
        result = run(expression_payload(code, timeout_s=1))
        child = int(result["stdout"].split()[0])
        time.sleep(0.2)
        try:
            os.kill(child, 0)
            alive = True
        except ProcessLookupError:
            alive = False
        except PermissionError:
            alive = True
        assert result["status"] == "timeout"
        assert not alive

    def test_parent_environment_is_not_passed_through(self, monkeypatch):
        monkeypatch.setenv("DOJO_SECRET_PROBE", "leak")
        result = run(expression_payload("import os\nprint(sorted(os.environ))\nsorted(NUMS)"))
        assert "DOJO_SECRET_PROBE" not in result["stdout"]
        assert "DOJO_RESULT_PATH" not in result["stdout"]

    def test_workspace_is_removed(self):
        result = run(expression_payload("import os\nprint(os.getcwd())\nsorted(NUMS)"))
        assert not os.path.exists(result["stdout"].strip())
