from dojo_helper import part  # also puts work/ on the import path

from practice import dose_per_day, label


def test_dose_per_day():
    assert dose_per_day(3000, 30) == 100.0


def test_label():
    assert label("metformin", 500) == "metformin 500 mg"
