import pytest
from dojo_helper import part  # also puts work/ on the import path

from event_log import EventLog

LINES = [
    "100,m1,call_completed",
    " 105 , m2 , sms_sent ",
    "110,m1,sms_sent",
    "bad line",
    "abc,m3,call_completed",
    "120,,call_completed",
    "130,m3,call_completed,extra",
    "400,m1,call_completed",
    "90,m2,call_completed",
]


@pytest.fixture
def log():
    log = EventLog()
    log.results = [log.ingest(line) for line in LINES]
    return log


def test_part1_validation(log):
    assert log.results == [True, True, True, False, False, False, False, True, True]


def test_part1_rejects_non_ascii_digits():
    assert EventLog().ingest("²,m1,call") is False


def test_part1_count_by_type(log):
    assert log.count_by_type() == {"call_completed": 3, "sms_sent": 2}


def test_part2_top_members(log):
    part(2)
    log.ingest("500,m0,sms_sent")
    log.ingest("501,m0,sms_sent")
    assert log.top_members(2) == ["m1", "m0"]
    assert log.top_members(10) == ["m1", "m0", "m2"]


def test_part3_sessions(log):
    part(3)
    assert log.sessions("m1", 30) == 2   # 100,110 | 400
    assert log.sessions("m1", 300) == 1
    assert log.sessions("m2", 15) == 1   # 90,105 diff 15 is not > 15
    assert log.sessions("m2", 14) == 2
    assert log.sessions("ghost", 10) == 0


def test_part4_busiest_window(log):
    part(4)
    assert log.busiest_window(21) == (90, 4)   # 90,100,105,110
    assert log.busiest_window(16) == (90, 3)   # 90,100,105 (tie with 100,105,110 -> earliest)
    assert log.busiest_window(1) == (90, 1)
    assert EventLog().busiest_window(10) is None
