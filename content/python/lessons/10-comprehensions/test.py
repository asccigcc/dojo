from dojo_helper import part  # also puts work/ on the import path

from practice import active_ids, names_by_id

MEMBERS = [
    {"id": "m1", "name": "Ana", "active": True},
    {"id": "m2", "name": "Ben", "active": False},
    {"id": "m3", "name": "Cy", "active": True},
]


def test_active_ids():
    assert active_ids(MEMBERS) == ["m1", "m3"]


def test_names_by_id():
    assert names_by_id(MEMBERS) == {"m1": "Ana", "m2": "Ben", "m3": "Cy"}
