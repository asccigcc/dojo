import pytest
from payloads import FIXED, MUTABLE_DEFAULT, lesson_payload

from dojo_runner import InvalidRequest
from dojo_runner.executor import Executor
from dojo_runner.run_request import RunRequest


def run(payload):
    return Executor().call(RunRequest.from_payload(payload))


class TestValidation:
    def test_needs_a_target_in_the_files(self):
        payload = lesson_payload(FIXED)
        payload["practice"]["target"] = "work/other.py"
        with pytest.raises(InvalidRequest, match="target"):
            RunRequest.from_payload(payload)

    def test_rejects_odd_rule_codes(self):
        with pytest.raises(InvalidRequest, match="practice.ruff"):
            RunRequest.from_payload(lesson_payload(FIXED, ruff=["B006; rm -rf /"]))

    def test_rejects_odd_check_specs(self):
        with pytest.raises(InvalidRequest, match="practice.ast"):
            RunRequest.from_payload(lesson_payload(FIXED, ruff=[], checks=["max_statements:abc"]))

    def test_needs_at_least_one_rule(self):
        with pytest.raises(InvalidRequest, match="at least one"):
            RunRequest.from_payload(lesson_payload(FIXED, ruff=[]))


class TestTwoChecks:
    def test_passes_when_behavior_and_practice_pass(self):
        result = run(lesson_payload(FIXED))
        assert result["status"] == "passed"
        assert result["checks"] == {"behavior": "passed", "practice": "passed", "violations": []}

    def test_practice_failure_carries_the_friendly_explanation(self):
        result = run(lesson_payload(MUTABLE_DEFAULT, test=LESSON_TEST_BEHAVIOR_ONLY))
        assert result["status"] == "failed"
        assert result["checks"]["behavior"] == "passed"
        assert result["checks"]["practice"] == "failed"
        failure = result["failures"][-1]
        assert failure["name"] == "Practice · B006"
        assert failure["kind"] == "practice"
        assert failure["message"].startswith("Use None as the default")
        assert failure["location"] == "line 1"

    def test_behavior_failure_is_reported_even_when_practice_passes(self):
        result = run(lesson_payload("def add_item(item, bucket=None):\n    return []\n"))
        assert result["status"] == "failed"
        assert result["checks"]["behavior"] == "failed"
        assert result["checks"]["practice"] == "passed"

    def test_ast_checks_run_alongside_ruff(self):
        code = "def total(xs):\n    t = 0\n    for i in range(len(xs)):\n        t += xs[i]\n    return t\n"
        test = "from dojo_helper import part\nfrom practice import total\n\n\ndef test_total():\n    assert total([1, 2]) == 3\n"
        result = run(lesson_payload(code, ruff=[], checks=["no_range_len", "uses_enumerate"], test=test))
        assert [v["rule"] for v in result["checks"]["violations"]] == ["uses_enumerate", "no_range_len"]

    def test_a_syntax_error_is_an_error(self):
        result = run(lesson_payload("def add_item(:\n"))
        assert result["status"] == "error"
        assert result["checks"]["practice"] == "error"

    def test_practice_reads_the_code_before_learner_code_runs(self):
        # Learner code that rewrites itself on import cannot fool the practice check.
        sneaky = MUTABLE_DEFAULT + "open(__file__, 'w').write(" + repr(FIXED) + ")\n"
        result = run(lesson_payload(sneaky, test=LESSON_TEST_BEHAVIOR_ONLY))
        assert result["checks"]["practice"] == "failed"


LESSON_TEST_BEHAVIOR_ONLY = '''from dojo_helper import part
from practice import add_item


def test_appends():
    assert add_item("a", []) == ["a"]
'''
