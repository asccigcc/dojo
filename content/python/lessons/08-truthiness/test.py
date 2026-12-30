from dojo_helper import part  # also puts work/ on the import path

from practice import summarize


def test_empty():
    assert summarize([], "ana") == "empty"


def test_unowned():
    assert summarize([{}, {}], None) == "2 unowned"


def test_urgent_first_and_normal():
    assert summarize([{"urgent": True}], "ana") == "urgent first"
    assert summarize([{"urgent": False}], "ana") == "normal"
    assert summarize([{}], "ana") == "normal"
