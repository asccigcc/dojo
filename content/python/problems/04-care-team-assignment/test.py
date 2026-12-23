import pytest
from dojo_helper import part  # also puts work/ on the import path

from care_team import Assigner


@pytest.fixture
def a():
    return Assigner()


def test_part1_round_robin(a):
    for name in ["ana", "ben", "cy"]:
        a.add_nurse(name)
    assert [a.assign(t) for t in ["t1", "t2", "t3", "t4"]] == ["ana", "ben", "cy", "ana"]
    assert a.tasks_for("ana") == ["t1", "t4"]
    other = Assigner()
    other.add_nurse("z")
    assert other.tasks_for("z") == []


def test_part2_capacity_and_waiting(a):
    part(2)
    a.add_nurse("ana", capacity=1)
    a.add_nurse("ben", capacity=2)
    assert a.assign("t1") == "ana"
    assert a.assign("t2") == "ben"
    assert a.assign("t3") == "ben"
    assert a.assign("t4") is None
    assert a.assign("t5") is None
    assert a.waiting() == ["t4", "t5"]
    assert a.complete("t1") is True
    assert a.tasks_for("ana") == ["t4"]
    assert a.waiting() == ["t5"]
    assert a.complete("nope") is False


def test_part2_complete_drains_multiple(a):
    part(2)
    a.add_nurse("ana", capacity=2)
    for task in ["t1", "t2", "t3", "t4"]:
        a.assign(task)
    assert a.waiting() == ["t3", "t4"]
    a.complete("t1")
    a.complete("t2")
    assert a.tasks_for("ana") == ["t3", "t4"]
    assert a.waiting() == []


def test_part3_off_shift_reassigns(a):
    part(3)
    for name in ["ana", "ben", "cy"]:
        a.add_nurse(name)
    for task in ["t1", "t2", "t3", "t4"]:
        a.assign(task)
    a.off_shift("ana")
    assert a.tasks_for("ben") == ["t2", "t1"]
    assert a.tasks_for("cy") == ["t3", "t4"]
    assert a.assign("t5") == "ben"


def test_part3_off_shift_to_waiting(a):
    part(3)
    a.add_nurse("ana")
    a.add_nurse("ben", capacity=1)
    for task in ["t1", "t2", "t3"]:
        a.assign(task)
    a.off_shift("ana")
    assert a.tasks_for("ben") == ["t2"]
    assert a.waiting() == ["t1", "t3"]


def test_part4_urgent_jumps_queue(a):
    part(4)
    a.add_nurse("ana", capacity=1)
    a.assign("t1")
    a.assign("t2")
    a.assign("t3", priority="urgent")
    a.assign("t4", priority="urgent")
    a.assign("t5")
    assert a.waiting() == ["t3", "t4", "t2", "t5"]
    a.complete("t1")
    assert a.tasks_for("ana") == ["t3"]
