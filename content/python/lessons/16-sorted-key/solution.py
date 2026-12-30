def by_day(fills):
    return sorted(fills, key=lambda fill: (fill["day"], fill["id"]))


def top_spenders(totals, n):
    return sorted(totals, key=lambda name: (totals[name], name), reverse=True)[:n]
