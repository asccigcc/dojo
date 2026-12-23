import pytest
from dojo_helper import part  # also puts work/ on the import path

from coverage_windows import CoverageBook


@pytest.fixture
def book():
    return CoverageBook()


def test_part1_covered(book):
    book.add("m1", 1, 10)
    book.add("m1", 20, 30)
    assert book.is_covered("m1", 1) is True
    assert book.is_covered("m1", 10) is True
    assert book.is_covered("m1", 15) is False
    assert book.is_covered("m1", 30) is True
    assert book.is_covered("m2", 5) is False


def test_part2_merges_overlap_and_adjacent(book):
    part(2)
    book.add("m1", 15, 20)
    book.add("m1", 1, 10)
    book.add("m1", 11, 12)
    book.add("m1", 18, 25)
    book.add("m1", 40, 41)
    assert book.periods("m1") == [(1, 12), (15, 25), (40, 41)]
    assert book.periods("nobody") == []


def test_part2_contained_period(book):
    part(2)
    book.add("m1", 1, 100)
    book.add("m1", 10, 20)
    assert book.periods("m1") == [(1, 100)]


def test_part3_gaps(book):
    part(3)
    book.add("m1", 5, 10)
    book.add("m1", 20, 25)
    assert book.gaps("m1", 1, 30) == [(1, 4), (11, 19), (26, 30)]
    assert book.gaps("m1", 7, 22) == [(11, 19)]
    assert book.gaps("m1", 5, 10) == []
    assert book.gaps("nobody", 1, 3) == [(1, 3)]


def test_part4_primary_payer(book):
    part(4)
    book.add("m1", 1, 30, payer="Medicaid", priority=2)
    book.add("m1", 10, 20, payer="Aetna", priority=1)
    book.add("m1", 25, 40, payer="Humana", priority=2)
    assert book.primary_payer("m1", 5) == "Medicaid"
    assert book.primary_payer("m1", 15) == "Aetna"
    assert book.primary_payer("m1", 27) == "Medicaid"
    assert book.primary_payer("m1", 35) == "Humana"
    assert book.primary_payer("m1", 50) is None


def test_part4_defaults_still_work(book):
    part(4)
    book.add("m1", 1, 5)
    assert book.primary_payer("m1", 3) == "UNKNOWN"
    assert book.periods("m1") == [(1, 5)]
