"""Combines a lesson's two checks into one /run response.

behavior: the lesson's pytest tests on the learner's code (dojo_runner.report).
practice: ruff rules + AST checks from harness/dojo_practice.py.
"""

from .report import Report

PRACTICE_KIND = "practice"


class PracticeResult:
    def __init__(self, outcome, verdict: dict | None):
        self.outcome = outcome
        self.verdict = verdict or {}

    def status(self) -> str:
        if self.outcome.timed_out:
            return "timeout"
        if not self.verdict or self.verdict.get("error"):
            return "error"
        return "failed" if self.violations() else "passed"

    def violations(self) -> list[dict]:
        return self.verdict.get("violations", [])

    def failures(self) -> list[dict]:
        """Violations in the shared failure shape, so the results panel lists them."""
        if self.status() == "error":
            return [{"name": "practice check", "kind": "error", "message": self.verdict.get("error") or self.outcome.stderr}]
        return [{"name": f"Practice · {v['rule']}", "kind": PRACTICE_KIND, "location": f"line {v['line']}",
                 "message": v["explanation"] if v["explanation"] == v["message"] else f"{v['explanation']}\n({v['message']})"}
                for v in self.violations()]


class LessonReport:
    def __init__(self, behavior: tuple, practice: tuple):
        self.behavior = Report(*behavior)
        self.practice = PracticeResult(*practice)

    def to_dict(self) -> dict:
        base = self.behavior.to_dict()
        practice_status = self.practice.status()
        return {**base, "status": self._combined(base["status"], practice_status),
                "duration_ms": base["duration_ms"] + self.practice.outcome.duration_ms,
                "failures": base["failures"] + self.practice.failures(),
                "checks": {"behavior": base["status"], "practice": practice_status,
                           "violations": self.practice.violations()}}

    @staticmethod
    def _combined(behavior: str, practice: str) -> str:
        if behavior in ("timeout", "error"):
            return behavior
        if practice in ("timeout", "error"):
            return "error"
        return "passed" if behavior == practice == "passed" else "failed"
