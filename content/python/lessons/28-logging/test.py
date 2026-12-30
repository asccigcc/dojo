from dojo_helper import part  # also puts work/ on the import path

from practice import reconcile


def test_reconcile_skips_negative_payments():
    payments = [{"id": "p1", "cents": 500}, {"id": "p2", "cents": -100}, {"id": "p3", "cents": 250}]
    assert reconcile(payments) == 750
