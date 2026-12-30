"""A fresh temp directory per run, always removed afterwards."""

import json
import shutil
import tempfile
from contextlib import contextmanager
from pathlib import Path

RESULT_FILE = ".dojo-result.json"
PRACTICE_FILE = ".dojo-practice.json"
MAX_RESULT_BYTES = 1_000_000


class Workspace:
    def __init__(self, directory: Path):
        self.dir = directory

    def write(self, files: dict) -> None:
        for relative, content in files.items():
            target = self.dir / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content)

    @property
    def result_path(self) -> Path:
        return self.dir / RESULT_FILE

    def write_practice(self, practice: dict) -> None:
        """Lesson rules for harness/dojo_practice.py, written by the runner itself."""
        (self.dir / PRACTICE_FILE).write_text(json.dumps(practice))

    def take_result(self) -> dict | None:
        """Reads and removes the verdict, so a second run in this workspace starts clean."""
        verdict = self.read_result()
        self.result_path.unlink(missing_ok=True)
        return verdict

    def read_result(self) -> dict | None:
        """The harness verdict, or None if it never got written."""
        try:
            with open(self.result_path, "rb") as handle:
                return json.loads(handle.read(MAX_RESULT_BYTES))
        except (OSError, ValueError):
            return None


@contextmanager
def open_workspace(files: dict, root: str | None = None):
    directory = Path(tempfile.mkdtemp(prefix="run-", dir=root))
    try:
        workspace = Workspace(directory)
        workspace.write(files)
        yield workspace
    finally:
        shutil.rmtree(directory, ignore_errors=True)
