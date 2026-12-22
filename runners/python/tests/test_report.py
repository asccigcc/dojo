from dojo_runner.report import Report
from dojo_runner.sandbox import Outcome


def outcome(timed_out=False):
    return Outcome(exit_status=0, timed_out=timed_out, stdout="", stderr="", duration_ms=3)


def counts(**values):
    return {"tests": {"runs": 2, "skips": 0, "failures": 0, "errors": 0, **values}}


def test_timeout_first():
    assert Report(outcome(timed_out=True), counts()).status() == "timeout"


def test_error_without_a_verdict():
    assert Report(outcome(), None).status() == "error"


def test_passed_and_failed():
    assert Report(outcome(), counts()).status() == "passed"
    assert Report(outcome(), counts(failures=1)).status() == "failed"
    assert Report(outcome(), counts(errors=1)).status() == "failed"


def test_all_skipped_is_not_a_pass():
    assert Report(outcome(), counts(skips=2)).status() == "failed"
