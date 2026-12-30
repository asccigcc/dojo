from dojo_helper import part  # also puts work/ on the import path

from practice import describe, total


def test_total_adds_tax():
    assert total([10, 20], 0.5) == 45.0


def test_describe():
    assert describe([]) == "empty"
    assert describe([1, 2]) == "2 items"
