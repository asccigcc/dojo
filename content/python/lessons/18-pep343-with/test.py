from dojo_helper import part  # also puts work/ on the import path

from practice import append_line, read_lines


def test_append_then_read(tmp_path):
    path = tmp_path / "log.txt"
    append_line(path, "first")
    append_line(path, "second")
    assert read_lines(path) == ["first", "second"]
