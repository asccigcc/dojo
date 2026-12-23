import pytest
from dojo_helper import part  # also puts work/ on the import path

from scheduler import Scheduler


@pytest.fixture
def s():
    return Scheduler()


def test_part1_book_overlap_and_ids(s):
    assert s.book("lee", 540, 30) == "A1"
    assert s.book("lee", 555, 30) is None
    assert s.book("lee", 500, 41) is None
    assert s.book("lee", 570, 30) == "A2"
    assert s.book("lee", 510, 30) == "A3"
    assert s.book("kim", 540, 30) == "A4"


def test_part1_cancel_frees_slot(s):
    appointment = s.book("lee", 540, 30)
    assert s.cancel(appointment) is True
    assert s.cancel(appointment) is False
    assert s.cancel("A99") is False
    assert s.book("lee", 540, 30) == "A2"


def test_part2_schedule_sorted(s):
    part(2)
    s.book("lee", 600, 30)
    s.book("lee", 540, 15)
    cancelled = s.book("lee", 560, 20)
    s.cancel(cancelled)
    assert s.schedule("lee") == [(540, 555), (600, 630)]
    assert s.schedule("nobody") == []


def test_part3_next_available(s):
    part(3)
    s.book("lee", 540, 30)  # 540-570
    s.book("lee", 580, 20)  # 580-600
    assert s.next_available("lee", 520, 20, 1020) == 520
    assert s.next_available("lee", 530, 10, 1020) == 530
    assert s.next_available("lee", 535, 10, 1020) == 570
    assert s.next_available("lee", 530, 15, 1020) == 600
    assert s.next_available("lee", 530, 30, 620) is None
    assert s.next_available("kim", 0, 60, 60) == 0


def test_part4_book_any_fewest(s):
    part(4)
    s.book("lee", 600, 30)
    s.book("lee", 700, 30)
    s.book("kim", 800, 30)
    providers = ["lee", "kim", "park"]
    assert s.book_any(providers, 540, 30) == ("park", "A4")
    assert s.book_any(providers, 540, 30) == ("kim", "A5")
    assert s.book_any(providers, 540, 30) == ("lee", "A6")
    assert s.book_any(providers, 550, 10) is None
