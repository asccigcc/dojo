from dojo_helper import part  # also puts work/ on the import path

from practice import can_refill

RX = {"fills_left": 2, "last_fill": 10, "days": 30}


def test_due_prescription_can_refill():
    assert can_refill(RX, 40) is True


def test_too_early():
    assert can_refill(RX, 39) is False


def test_no_fills_left_or_no_prescription():
    assert can_refill({**RX, "fills_left": 0}, 100) is False
    assert can_refill(None, 100) is False
