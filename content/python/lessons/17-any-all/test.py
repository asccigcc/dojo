from dojo_helper import part  # also puts work/ on the import path

from practice import all_paid, has_overdue


def test_has_overdue():
    assert has_overdue([{"due": 5}, {"due": 30}], 10) is True
    assert has_overdue([{"due": 30}], 10) is False
    assert has_overdue([], 10) is False


def test_all_paid():
    assert all_paid([{"paid": True}, {"paid": True}]) is True
    assert all_paid([{"paid": True}, {"paid": False}]) is False
    assert all_paid([]) is True
