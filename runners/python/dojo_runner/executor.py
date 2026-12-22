"""Runs one validated request: workspace in, report out."""

import tempfile

from . import HARNESS_DIR
from .command import command_for
from .report import Report
from .sandbox import BASE_PATH, Sandbox
from .workspace import open_workspace


class Executor:
    def __init__(self, sandbox: Sandbox | None = None, tmp_root: str | None = None):
        self.sandbox = sandbox or Sandbox()
        self.tmp_root = tmp_root or tempfile.gettempdir()

    def call(self, request) -> dict:
        with open_workspace(request.files, root=self.tmp_root) as workspace:
            outcome = self.sandbox.run(command_for(request), cwd=str(workspace.dir),
                                       env=self._env(request, workspace), timeout_s=request.timeout_s)
            return Report(outcome, workspace.read_result()).to_dict()

    @staticmethod
    def _env(request, workspace) -> dict:
        return {**request.env, "DOJO_RESULT_PATH": str(workspace.result_path), "HOME": str(workspace.dir),
                "TMPDIR": str(workspace.dir), "PATH": BASE_PATH, "LANG": "C.UTF-8",
                "PYTHONPATH": str(HARNESS_DIR), "PYTHONDONTWRITEBYTECODE": "1", "PYTHONHASHSEED": "0"}
