from dojo_helper import part  # also puts work/ on the import path

from practice import line_totals, numbered


def test_numbered():
    assert numbered(["ana", "ben"]) == ["1. ana", "2. ben"]
    assert numbered([]) == []


def test_line_totals():
    assert line_totals([100, 250], [3, 2]) == [300, 500]
