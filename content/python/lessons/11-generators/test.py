from dojo_helper import part  # also puts work/ on the import path

from practice import any_large, parse_amounts, total

LINES = ["100\n", "\n", " 250 ", "75"]


def test_parse_amounts():
    assert list(parse_amounts(LINES)) == [100, 250, 75]


def test_total_and_any_large():
    assert total(LINES) == 425
    assert any_large(LINES, 200) is True
    assert any_large(LINES, 300) is False
