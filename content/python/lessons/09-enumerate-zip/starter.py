def numbered(names):
    lines = []
    for i in range(len(names)):
        lines.append(f"{i + 1}. {names[i]}")
    return lines


def line_totals(prices, quantities):
    totals = []
    for i in range(len(prices)):
        totals.append(prices[i] * quantities[i])
    return totals
