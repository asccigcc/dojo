from dojo_helper import part  # also puts work/ on the import path

from practice import badge, receipt, reminder


def test_receipt():
    assert receipt("Ana", 2750) == "Ana owes $27.50"


def test_reminder():
    assert reminder("Ben", 3) == "Hi Ben, your refill is due in 3 days"


def test_badge():
    assert badge(42, "gold") == "Member 42 (gold)"
