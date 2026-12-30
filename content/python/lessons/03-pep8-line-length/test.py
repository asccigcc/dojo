from dojo_helper import part  # also puts work/ on the import path

from practice import eligible, greeting

ANA = {"name": "Ana", "active": True, "age": 40, "plan": "gold", "flagged": False, "renews": "2027-01-01"}


def test_eligible():
    assert eligible(ANA) is True
    assert eligible({**ANA, "plan": "bronze"}) is False
    assert eligible({**ANA, "flagged": True}) is False


def test_greeting():
    assert greeting(ANA) == "Hello Ana, your plan is gold and it renews on 2027-01-01"
