import pytest
from dojo_helper import part  # also puts work/ on the import path

from kv_store import Store


@pytest.fixture
def store():
    return Store()


def test_part1_set_get_delete(store):
    store.set("a", "x")
    assert store.get("a") == "x"
    assert store.get("b") is None
    assert store.delete("a") is True
    assert store.delete("a") is False
    assert store.get("a") is None


def test_part1_overwrite(store):
    store.set("a", "x")
    store.set("a", "y")
    assert store.get("a") == "y"


def test_part2_count(store):
    part(2)
    store.set("a", "high")
    store.set("b", "high")
    store.set("c", "low")
    assert store.count("high") == 2
    store.set("b", "low")
    assert store.count("high") == 1
    store.delete("a")
    assert store.count("high") == 0
    assert store.count("nope") == 0


def test_part2_count_tracks_overwrites(store):
    part(2)
    store.set("a", "high")
    store.set("b", "low")
    store.set("a", "low")
    assert [store.count("high"), store.count("low")] == [0, 2]
    store.set("a", "low")
    assert store.count("low") == 2
    store.delete("b")
    assert store.count("low") == 1


def test_part3_nested_rollback(store):
    part(3)
    store.set("a", 10)
    store.begin_tx()
    store.set("a", 20)
    store.begin_tx()
    store.delete("a")
    assert store.get("a") is None
    assert store.rollback() is True
    assert store.get("a") == 20
    assert store.rollback() is True
    assert store.get("a") == 10
    assert store.rollback() is False


def test_part3_commit_closes_all(store):
    part(3)
    store.begin_tx()
    store.set("a", 1)
    store.begin_tx()
    store.set("b", 2)
    assert store.commit() is True
    assert store.rollback() is False
    assert [store.get("a"), store.get("b")] == [1, 2]
    assert store.commit() is False


def test_part3_rollback_restores_counts_and_new_keys(store):
    part(3)
    store.set("a", "high")
    store.begin_tx()
    store.set("a", "low")
    store.set("a", "mid")
    store.set("new", "high")
    assert store.count("high") == 1
    store.rollback()
    assert store.get("a") == "high"
    assert store.get("new") is None
    assert store.count("high") == 1
    assert store.count("mid") == 0


def test_part3_none_is_a_real_value(store):
    part(3)
    store.begin_tx()
    store.set("a", None)
    assert store.delete("a") is True
    store.rollback()
    assert store.delete("a") is False


def test_part4_prefix_scan(store):
    part(4)
    store.set("m2:risk", "low")
    store.set("m1:risk", "high")
    store.set("m1:plan", "ppo")
    store.set("x", 1)
    assert store.keys_with_prefix("m1:") == ["m1:plan", "m1:risk"]
    store.begin_tx()
    store.delete("m1:plan")
    assert store.keys_with_prefix("m1:") == ["m1:risk"]
    store.rollback()
    assert store.keys_with_prefix("m") == ["m1:plan", "m1:risk", "m2:risk"]
