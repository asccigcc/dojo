class OutOfStockError(ValueError):
    """Raised when a drug cannot be dispensed in the requested quantity."""

    def __init__(self, drug, requested, available):
        super().__init__(f"not enough {drug}: requested {requested}, have {available}")
        self.drug = drug
        self.requested = requested
        self.available = available


class Pharmacy:
    def __init__(self, stock):
        self.stock = dict(stock)

    def dispense(self, drug, quantity):
        available = self.stock.get(drug, 0)
        if available < quantity:
            raise OutOfStockError(drug, quantity, available)
        self.stock[drug] = available - quantity
        return self.stock[drug]
