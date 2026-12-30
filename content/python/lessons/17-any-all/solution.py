def has_overdue(rxs, today):
    return any(rx["due"] < today for rx in rxs)


def all_paid(invoices):
    return all(invoice["paid"] for invoice in invoices)
