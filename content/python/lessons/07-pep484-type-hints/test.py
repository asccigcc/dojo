from dojo_helper import part  # also puts work/ on the import path

from practice import find_member, total_cents


def test_total_cents():
    assert total_cents([1000, 500], 0.1) == 1650


def test_find_member():
    assert find_member({"m1": "Ana"}, "m1") == "Ana"
    assert find_member({"m1": "Ana"}, "m2") is None
