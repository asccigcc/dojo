def has_overdue(rxs, today):
    for rx in rxs:
        if rx["due"] < today:
            return True
    return False


def all_paid(invoices):
    for invoice in invoices:
        if not invoice["paid"]:
            return False
    return True
