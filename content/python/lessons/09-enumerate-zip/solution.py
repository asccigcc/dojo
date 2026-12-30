def numbered(names):
    return [f"{number}. {name}" for number, name in enumerate(names, start=1)]


def line_totals(prices, quantities):
    return [price * qty for price, qty in zip(prices, quantities, strict=True)]
