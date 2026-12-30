from pathlib import Path

from dojo_helper import part  # also puts work/ on the import path

from practice import read_note, save_note


def test_save_then_read(tmp_path):
    saved = save_note(tmp_path / "notes", "ana", "call back")
    assert Path(saved) == tmp_path / "notes" / "ana.txt"
    assert read_note(tmp_path / "notes", "ana") == "call back"


def test_missing_note(tmp_path):
    assert read_note(tmp_path, "nobody") is None
