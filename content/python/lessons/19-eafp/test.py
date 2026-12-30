from dojo_helper import part  # also puts work/ on the import path

from practice import first_dose, port_from


def test_port_from():
    assert port_from({"port": "9000"}) == 9000
    assert port_from({}) == 8000
    assert port_from({"port": "abc"}) == 8000


def test_first_dose():
    assert first_dose({"metformin": [500, 850]}, "metformin") == 500
    assert first_dose({"metformin": []}, "metformin") is None
    assert first_dose({}, "metformin") is None
