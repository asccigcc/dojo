class Pharmacy:
    def __init__(self, stock):
        self.stock = dict(stock)

    def dispense(self, drug, quantity):
        if self.stock.get(drug, 0) < quantity:
            raise ValueError(f"not enough {drug}")
        self.stock[drug] -= quantity
        return self.stock[drug]
