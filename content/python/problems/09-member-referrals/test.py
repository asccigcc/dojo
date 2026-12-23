import pytest
from dojo_helper import part  # also puts work/ on the import path

from referrals import Referrals


@pytest.fixture
def r():
    return Referrals()


def build_network(r):
    for member in ["ana", "ben"]:
        r.enroll(member)
    r.refer("ana", "cy")
    r.enroll("cy")
    r.refer("cy", "eve")
    r.refer("cy", "fay")
    r.enroll("eve")
    r.refer("eve", "gus")
    r.refer("ben", "fay")


def test_part1_enroll(r):
    assert r.enroll("ana") is True
    assert r.enroll("ana") is False
    assert r.enroll("ben") is True
    assert r.is_enrolled("ana") is True
    assert r.is_enrolled("cy") is False
    assert r.count() == 2


def test_part2_refer_rules(r):
    part(2)
    for member in ["ana", "ben"]:
        r.enroll(member)
    assert r.refer("ana", "cy") == "ok"
    assert r.refer("ana", "cy") == "duplicate"
    assert r.refer("dee", "eve") == "unknown_referrer"
    assert r.refer("dee", "ana") == "unknown_referrer"
    assert r.refer("ana", "ben") == "already_enrolled"
    assert r.refer("ana", "dan") == "ok"
    assert r.is_enrolled("cy") is False


def test_part2_unique_referrals(r):
    part(2)
    r.enroll("ana")
    r.refer("ana", "zoe")
    r.refer("ana", "cy")
    r.refer("ana", "zoe")
    assert r.unique_referrals("ana") == ["cy", "zoe"]
    assert r.unique_referrals("nobody") == []


def test_part3_network(r):
    part(3)
    build_network(r)
    assert r.network("ana") == ["cy", "eve", "fay", "gus"]
    assert r.network("ben") == ["fay"]
    assert r.network("gus") == []
    assert r.network("stranger") == []


def test_part4_import_with_loops(r):
    part(4)
    build_network(r)
    r.import_referral("gus", "ana")
    r.import_referral("zed", "zed")
    assert r.network("ana") == ["cy", "eve", "fay", "gus"]
    assert r.network("gus") == ["ana", "cy", "eve", "fay"]
    assert r.network("zed") == []


def test_part4_common_referrers(r):
    part(4)
    build_network(r)
    r.import_referral("ben", "eve")
    assert r.common_referrers("eve", "fay") == ["ben", "cy"]
    assert r.common_referrers("cy", "gus") == []
