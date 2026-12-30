from dojo_helper import part  # also puts work/ on the import path

from practice import schedule_visit


def test_defaults():
    assert schedule_visit("ana", 3) == "ana day 3: routine, notify by sms"


def test_named_flags():
    assert schedule_visit("ben", 5, urgent=True, notify=False) == "ben day 5: urgent, notify by none"
