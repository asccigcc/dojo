import pytest
from payloads import expression_payload_for as expression_payload, build_pytest_payload as pytest_payload

from dojo_runner import InvalidRequest
from dojo_runner.run_request import RunRequest


def build(payload):
    return RunRequest.from_payload(payload)


def test_accepts_a_valid_expression_payload():
    assert build(expression_payload("sorted(NUMS)")).mode == "expression"


def test_rejects_unknown_modes():
    with pytest.raises(InvalidRequest, match="mode"):
        build({**expression_payload("1"), "mode": "shell"})


@pytest.mark.parametrize("path", ["../evil.py", "/etc/evil.py", "a/../../b.py", "x.sh", "a/.hidden.py"])
def test_rejects_paths_that_escape_or_are_not_python(path):
    payload = expression_payload("1")
    payload["files"][path] = "1"
    with pytest.raises(InvalidRequest, match="path"):
        build(payload)


def test_only_allows_whitelisted_env():
    with pytest.raises(InvalidRequest, match="PYTHONPATH"):
        build({**expression_payload("1"), "env": {"PYTHONPATH": "/tmp"}})


def test_clamps_timeout():
    assert build({**expression_payload("1"), "timeout_s": 999}).timeout_s == 10
    assert build({**expression_payload("1"), "timeout_s": 0}).timeout_s == 1


def test_requires_an_existing_entry_for_pytest():
    with pytest.raises(InvalidRequest, match="entry"):
        build({**pytest_payload(""), "entry": "tests/test_missing.py"})


def test_requires_expression_files():
    with pytest.raises(InvalidRequest, match="expected.py"):
        build({"mode": "expression", "files": {"answer.py": "1"}})


def test_rejects_malformed_json():
    with pytest.raises(InvalidRequest, match="JSON"):
        RunRequest.parse(b"{nope")
