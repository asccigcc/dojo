from dojo_helper import part  # also puts work/ on the import path

from practice import parse_dose, ratio


def test_parse_dose():
    assert parse_dose("500") == 500
    assert parse_dose("abc") is None


def test_ratio():
    assert ratio(1, 4) == 0.25
    assert ratio(1, 0) is None
