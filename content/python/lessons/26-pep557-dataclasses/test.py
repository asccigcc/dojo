from dojo_helper import part  # also puts work/ on the import path

from practice import Prescription


def test_fields_and_default():
    rx = Prescription("rx1", "metformin")
    assert (rx.rx_id, rx.drug, rx.refills) == ("rx1", "metformin", 0)


def test_equality_and_repr():
    assert Prescription("rx1", "metformin", 2) == Prescription("rx1", "metformin", 2)
    assert Prescription("rx1", "metformin", 2) != Prescription("rx1", "metformin", 3)
    assert repr(Prescription("rx1", "metformin")) == "Prescription(rx_id='rx1', drug='metformin', refills=0)"
