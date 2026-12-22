"""Loaded with `-p dojo_pytest_plugin`: writes the run's verdict as JSON so the
runner never scrapes pytest's human-readable output."""

import json
import os

import pytest

RESULT_PATH = os.environ.pop("DOJO_RESULT_PATH", None)
MESSAGE_LIMIT = 2_000
_tests: dict[str, dict] = {}
_collect_errors: list[dict] = []


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    report.dojo_assertion = call.excinfo is not None and call.excinfo.errisinstance(AssertionError)
    return report


def pytest_runtest_logreport(report):
    entry = _tests.setdefault(report.nodeid, {"outcome": "passed", "name": report.nodeid.split("::")[-1]})
    if report.skipped and entry["outcome"] == "passed":
        entry["outcome"] = "skipped"
    elif report.failed and entry["outcome"] in ("passed", "skipped"):
        is_failure = report.when == "call" and getattr(report, "dojo_assertion", False)
        entry.update(outcome="failure" if is_failure else "error", **_details(report))


def pytest_collectreport(report):
    if report.failed:
        _collect_errors.append({"name": report.nodeid or "collection", "kind": "error", **_details(report)})


def pytest_sessionfinish(session, exitstatus):
    if RESULT_PATH is None:
        return
    entries = list(_tests.values())
    counts = {"runs": len(entries), "assertions": 0,
              "failures": sum(e["outcome"] == "failure" for e in entries),
              "errors": sum(e["outcome"] == "error" for e in entries) + len(_collect_errors),
              "skips": sum(e["outcome"] == "skipped" for e in entries)}
    failures = _collect_errors + [_public(e) for e in entries if e["outcome"] in ("failure", "error")]
    verdict = {"tests": counts, "failures": failures}
    if _collect_errors and not entries:
        verdict["error"] = True
    with open(RESULT_PATH, "w") as handle:
        json.dump(verdict, handle)


def _details(report) -> dict:
    crash = getattr(report.longrepr, "reprcrash", None)
    message = crash.message if crash else str(report.longrepr)
    location = f"{crash.path.split('/')[-1]}:{crash.lineno}" if crash else None
    return {"message": message[:MESSAGE_LIMIT], "location": location}


def _public(entry: dict) -> dict:
    kind = "failure" if entry["outcome"] == "failure" else "error"
    return {"name": entry["name"], "kind": kind, "message": entry.get("message"), "location": entry.get("location")}
