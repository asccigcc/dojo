from dojo_helper import part  # also puts work/ on the import path

from practice import by_day, top_spenders

FILLS = [{"id": "rx3", "day": 9}, {"id": "rx4", "day": 2}, {"id": "rx1", "day": 5}, {"id": "rx2", "day": 2}]


def test_by_day_with_id_tie_break():
    assert [f["id"] for f in by_day(FILLS)] == ["rx2", "rx4", "rx1", "rx3"]


def test_top_spenders():
    assert top_spenders({"ana": 2700, "ben": 2000, "cy": 1200}, 2) == ["ana", "ben"]
