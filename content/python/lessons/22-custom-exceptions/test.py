import pytest
from dojo_helper import part  # also puts work/ on the import path

from practice import Pharmacy


def test_dispense_reduces_stock():
    assert Pharmacy({"metformin": 50}).dispense("metformin", 20) == 30


def test_not_enough_stock_is_still_a_value_error():
    with pytest.raises(ValueError, match="not enough metformin"):
        Pharmacy({"metformin": 5}).dispense("metformin", 20)
