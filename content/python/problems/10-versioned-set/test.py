import pytest
from dojo_helper import part  # also puts work/ on the import path

from versioned_set import VersionedSet


@pytest.fixture
def s():
    return VersionedSet()


def build_history(s):
    s.add("a")      # v1 [a]
    s.add("b")      # v2 [a, b]
    s.add("a")      # no-op
    s.remove("a")   # v3 [b]


def test_part1_add_remove_contains(s):
    assert s.add("a") is True
    assert s.add("a") is False
    assert "a" in s
    assert s.remove("a") is True
    assert s.remove("a") is False
    assert "a" not in s
    assert s.items() == []


def test_part1_insertion_order_and_readd(s):
    for item in ["c", "a", "b"]:
        s.add(item)
    s.remove("c")
    s.add("c")
    assert s.items() == ["a", "b", "c"]


def test_part1_none_and_false_items(s):
    assert s.add(None) is True
    assert s.add(False) is True
    assert False in s
    assert s.add(False) is False
    assert s.items() == [None, False]


def test_part1_items_returns_a_copy(s):
    s.add("a")
    s.items().append("hacked")
    assert s.items() == ["a"]


def test_part2_versions(s):
    part(2)
    assert s.version == 0
    assert s.items(0) == []
    build_history(s)
    assert s.version == 3
    assert s.items(1) == ["a"]
    assert s.items(2) == ["a", "b"]
    assert s.items(3) == ["b"]
    assert s.items() == ["b"]
    assert s.items(99) is None
    assert s.items(-1) is None


def test_part2_history_never_changes(s):
    part(2)
    build_history(s)
    s.add("z")
    s.items(2).append("hacked")
    assert s.items(2) == ["a", "b"]
    assert s.items(1) == ["a"]
    assert s.version == 4


def test_part3_revert_to(s):
    part(3)
    build_history(s)
    assert s.revert_to(2) == 4
    assert s.items() == ["a", "b"]
    assert s.items(3) == ["b"]
    assert "a" in s
    assert s.add("b") is False
    assert s.add("c") is True
    assert s.version == 5
    assert s.revert_to(42) is None
    assert s.version == 5


def test_part4_diff(s):
    part(4)
    build_history(s)
    s.add("c")   # v4 [b, c]
    assert s.diff(1, 3) == {"added": ["b"], "removed": ["a"]}
    assert s.diff(0, 4) == {"added": ["b", "c"], "removed": []}
    assert s.diff(2, 0) == {"added": [], "removed": ["a", "b"]}
    assert s.diff(3, 3) == {"added": [], "removed": []}
    assert s.diff(1, 99) is None
