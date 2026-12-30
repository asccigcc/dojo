from dojo_helper import part  # also puts work/ on the import path

from practice import describe, first_and_rest, swap


def test_describe():
    assert describe(("metformin", 500)) == "metformin takes 500 mg"


def test_first_and_rest():
    assert first_and_rest([1, 2, 3]) == (1, [2, 3])


def test_swap():
    assert swap("a", "b") == ("b", "a")
