"""Turns a sandbox outcome plus the harness verdict into the /run response."""

EMPTY_TESTS = {"runs": 0, "assertions": 0, "failures": 0, "errors": 0, "skips": 0}


class Report:
    def __init__(self, outcome, verdict: dict | None):
        self.outcome = outcome
        self.verdict = verdict or {}

    def to_dict(self) -> dict:
        return {"status": self.status(), "stdout": self.outcome.stdout, "stderr": self.outcome.stderr,
                "duration_ms": self.outcome.duration_ms, "tests": self.tests(),
                "failures": self.verdict.get("failures", [])}

    def status(self) -> str:
        """passed | failed | error | timeout"""
        if self.outcome.timed_out:
            return "timeout"
        if not self.verdict or self.verdict.get("error"):
            return "error"
        return "passed" if self._green() else "failed"

    def tests(self) -> dict:
        return {**EMPTY_TESTS, **self.verdict.get("tests", {})}

    def _green(self) -> bool:
        tests = self.tests()
        return tests["failures"] == 0 and tests["errors"] == 0 and tests["runs"] > tests["skips"]
