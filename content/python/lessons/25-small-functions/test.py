from dojo_helper import part  # also puts work/ on the import path

from practice import invoice_summary


def test_small_invoice_has_no_discount():
    assert invoice_summary(["metformin, 2, 1200", "bad line"]) == {"items": 1, "total": 2400, "discount": 0}


def test_large_invoice_gets_ten_percent_off():
    assert invoice_summary(["a,10,1000", "b,1,500"]) == {"items": 2, "total": 9450, "discount": 1050}
