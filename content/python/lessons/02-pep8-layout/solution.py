def total(prices, tax):
    subtotal = sum(prices)
    return subtotal + subtotal * tax


def describe(prices):
    if not prices:
        return "empty"
    count = len(prices)
    return f"{count} items"
