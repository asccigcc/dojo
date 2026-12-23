import pytest
from dojo_helper import part  # also puts work/ on the import path

from dedup import Dedup


# Each test builds its own data so earlier parts keep passing after later parts land.
@pytest.fixture
def d():
    return Dedup()


def add_marys(d):
    d.add(3, first="Mary ", last="O'Neil", dob="1980-02-01")
    d.add(1, first="mary", last="ONEIL", dob="1980-02-01")
    d.add(4, first="Mary", last="Oneil", dob="1999-09-09")


def test_part1_name_groups(d):
    add_marys(d)
    assert d.duplicate_groups() == [[1, 3]]


def test_part1_no_duplicates(d):
    d.add(1, first="Ann", last="Lee", dob="1990-01-01")
    assert d.duplicate_groups() == []


def test_part2_phone_and_transitive(d):
    part(2)
    add_marys(d)
    d.add(2, first="Maria", last="Smith", dob="1980-02-01", phone="1-501-555-0100")
    d.add(5, first="Zed", last="Zee", dob="1980-02-01", phone="(501) 555-0100")
    d.add(6, first="Short", last="Phone", dob="1980-02-01", phone="555-0100")
    d.add(7, first="Other", last="Dob", dob="2001-01-01", phone="5015550100")
    assert d.duplicate_groups() == [[1, 3], [2, 5]]
    d.add(8, first="MARY", last="oneil", dob="1980-02-01", phone="501.555.0100")
    assert d.duplicate_groups() == [[1, 2, 3, 5, 8]]


def test_part3_golden_record_ties_go_to_lowest_id(d):
    part(3)
    d.add(3, first="Mary ", last="O'Neil", dob="1980-02-01", phone="(501) 555-0100")
    d.add(1, first="mary", last="ONEIL", dob="1980-02-01")
    d.add(2, first="Mary", last="Smith", dob="1980-02-01", phone="1-501-555-0100")
    expected = {"first": "mary", "last": "ONEIL", "dob": "1980-02-01", "phone": "1-501-555-0100"}
    assert d.golden_record([3, 2, 1]) == expected


def test_part3_golden_record_majority(d):
    part(3)
    add_marys(d)
    d.add(8, first="Mary", last="Oneil", dob="1980-02-01", phone="")
    d.add(9, first="Mary", last="Oneil", dob="1980-02-01")
    record = d.golden_record([1, 3, 8, 9])
    assert [record["first"], record["last"], record["phone"]] == ["Mary", "Oneil", None]


def test_part4_nicknames(d):
    part(4)
    d.add(5, first="Bob", last="Ray", dob="1970-01-01")
    d.add(6, first="Robert", last="Ray", dob="1970-01-01")
    d.add(7, first="Rob", last="Ray", dob="1970-01-01")
    d.add(8, first="Bill", last="Ray", dob="1970-01-01")
    assert d.duplicate_groups() == [[5, 6, 7]]
