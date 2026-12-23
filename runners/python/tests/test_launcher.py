import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "harness"))

import launcher  # noqa: E402


def test_volunteers_for_the_oom_killer(tmp_path):
    target = tmp_path / "oom_score_adj"
    target.write_text("0")
    launcher.prefer_oom_kill(str(target))
    assert target.read_text() == "1000"


def test_missing_proc_file_is_ignored(tmp_path):
    launcher.prefer_oom_kill(str(tmp_path / "missing" / "oom_score_adj"))
