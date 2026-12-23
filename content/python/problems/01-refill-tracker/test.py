import pytest
from dojo_helper import part  # also puts work/ on the import path

from refill_tracker import RefillTracker


@pytest.fixture
def tracker():
    t = RefillTracker()
    t.add_prescription("rx1", "pat_a", "metformin", 30, 3)
    t.add_prescription("rx2", "pat_a", "lisinopril", 90, 1)
    t.add_prescription("rx3", "pat_b", "atorvastatin", 30, 2)
    return t


def test_part1_fill_uses_a_refill(tracker):
    assert tracker.fill("rx1", 0) == "ok"
    assert tracker.remaining("rx1") == 2


def test_part1_no_refills_left(tracker):
    assert tracker.fill("rx2", 0) == "ok"
    assert tracker.fill("rx2", 200) == "no_refills"
    assert tracker.remaining("rx2") == 0


def test_part2_next_due(tracker):
    part(2)
    assert tracker.next_due("rx1") is None
    tracker.fill("rx1", 5)
    assert tracker.next_due("rx1") == 35


def test_part3_overdue_sorted_and_filtered(tracker):
    part(3)
    tracker.fill("rx1", 10)  # due 40
    tracker.fill("rx3", 0)   # due 30
    tracker.fill("rx2", 0)   # due 90, but no fills left
    assert tracker.overdue(100) == ["rx3", "rx1"]
    assert tracker.overdue(35) == ["rx3"]
    assert tracker.overdue(30) == []


def test_part3_overdue_tie_breaks_by_id(tracker):
    part(3)
    tracker.add_prescription("rx0", "pat_c", "metformin", 30, 2)
    tracker.fill("rx1", 0)
    tracker.fill("rx0", 0)
    assert tracker.overdue(50) == ["rx0", "rx1"]


def test_part4_too_early(tracker):
    part(4)
    tracker.fill("rx1", 0)
    assert tracker.fill("rx1", 22) == "too_early"  # ceil(22.5) = 23
    assert tracker.remaining("rx1") == 2
    assert tracker.fill("rx1", 23) == "ok"


def test_part4_patient_summary(tracker):
    part(4)
    tracker.fill("rx1", 0)
    assert tracker.patient_summary("pat_a") == {"metformin": 2, "lisinopril": 1}
    assert tracker.patient_summary("nobody") == {}
