import pytest
from dojo_helper import part  # also puts work/ on the import path

from ledger import Ledger


@pytest.fixture
def ledger():
    ledger = Ledger()
    ledger.charge("pat_a", "clm2", 2000, 10)
    ledger.charge("pat_a", "clm1", 5000, 1)
    ledger.charge("pat_b", "clm9", 1000, 1)
    return ledger


def test_part1_balance(ledger):
    assert ledger.balance("pat_a") == 7000
    assert ledger.balance("pat_b") == 1000
    assert ledger.balance("nobody") == 0


def test_part2_pays_oldest_first(ledger):
    part(2)
    ledger.pay("pat_a", 6000, 20)
    assert ledger.open_charges("pat_a") == [("clm2", 1000)]
    assert ledger.balance("pat_a") == 1000


def test_part2_tie_by_insertion_order(ledger):
    part(2)
    ledger.charge("pat_c", "x1", 100, 5)
    ledger.charge("pat_c", "x2", 100, 5)
    ledger.pay("pat_c", 150, 6)
    assert ledger.open_charges("pat_c") == [("x2", 50)]


def test_part2_overpayment_credit(ledger):
    part(2)
    ledger.pay("pat_b", 1500, 2)
    assert ledger.balance("pat_b") == -500
    assert ledger.open_charges("pat_b") == []
    ledger.charge("pat_b", "clm10", 800, 3)
    assert ledger.balance("pat_b") == 300
    assert ledger.open_charges("pat_b") == [("clm10", 300)]


def test_part3_adjust(ledger):
    part(3)
    assert ledger.adjust("clm1", 1500) == 1500
    assert ledger.balance("pat_a") == 5500
    assert ledger.adjust("clm1", 9999) == 3500
    assert ledger.open_charges("pat_a") == [("clm2", 2000)]
    assert ledger.adjust("nope", 10) == 0


def test_part4_aging(ledger):
    part(4)
    ledger.charge("pat_a", "clm3", 300, 50)
    ledger.charge("pat_a", "clm4", 400, 95)
    ledger.pay("pat_a", 1000, 95)
    # clm1 age 99 (4000 left), clm2 age 90, clm3 age 50, clm4 age 5
    assert ledger.aging("pat_a", 100) == {"0-30": 400, "31-60": 300, "61-90": 2000, "90+": 4000}
    assert ledger.aging("nobody", 1) == {"0-30": 0, "31-60": 0, "61-90": 0, "90+": 0}
