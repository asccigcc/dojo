from dojo_helper import part  # also puts work/ on the import path

from practice import count_words, group_by_patient, plan_for


def test_count_words():
    assert count_words(["call", "sms", "call"]) == {"call": 2, "sms": 1}


def test_group_by_patient():
    fills = [{"id": "rx1", "patient": "ana"}, {"id": "rx2", "patient": "ben"}, {"id": "rx3", "patient": "ana"}]
    assert group_by_patient(fills) == {"ana": ["rx1", "rx3"], "ben": ["rx2"]}


def test_plan_for():
    assert plan_for({"m1": "gold"}, "m1") == "gold"
    assert plan_for({"m1": "gold"}, "m2") == "basic"
