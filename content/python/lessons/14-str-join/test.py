from dojo_helper import part  # also puts work/ on the import path

from practice import csv_line, report


def test_csv_line():
    assert csv_line([100, "m1", 2.5]) == "100,m1,2.5"
    assert csv_line([]) == ""


def test_report():
    assert report([("ana", 2700), ("ben", 2000)]) == "ana: 2700\nben: 2000\n"
