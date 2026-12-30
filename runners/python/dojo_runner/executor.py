"""Runs one validated request: workspace in, report out."""

import tempfile

from . import HARNESS_DIR
from .command import command_for, practice_command
from .lesson_report import LessonReport
from .report import Report
from .sandbox import BASE_PATH, Sandbox
from .workspace import open_workspace


class Executor:
    def __init__(self, sandbox: Sandbox | None = None, tmp_root: str | None = None):
        self.sandbox = sandbox or Sandbox()
        self.tmp_root = tmp_root or tempfile.gettempdir()

    def call(self, request) -> dict:
        with open_workspace(request.files, root=self.tmp_root) as workspace:
            if request.mode == "lesson":
                return self._lesson(request, workspace)
            return Report(*self._run(request, workspace, command_for(request))).to_dict()

    def _lesson(self, request, workspace) -> dict:
        # Practice first: it only parses the code, and it must see the files
        # before any learner code has had a chance to run and change them.
        workspace.write_practice(request.practice)
        practice = self._run(request, workspace, practice_command())
        behavior = self._run(request, workspace, command_for(request))
        return LessonReport(behavior, practice).to_dict()

    def _run(self, request, workspace, command) -> tuple:
        outcome = self.sandbox.run(command, cwd=str(workspace.dir), env=self._env(request, workspace),
                                   timeout_s=request.timeout_s)
        return outcome, workspace.take_result()

    @staticmethod
    def _env(request, workspace) -> dict:
        return {**request.env, "DOJO_RESULT_PATH": str(workspace.result_path), "HOME": str(workspace.dir),
                "TMPDIR": str(workspace.dir), "PATH": BASE_PATH, "LANG": "C.UTF-8",
                "PYTHONPATH": str(HARNESS_DIR), "PYTHONDONTWRITEBYTECODE": "1", "PYTHONHASHSEED": "0"}
