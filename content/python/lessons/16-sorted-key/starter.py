def by_day(fills):
    result = list(fills)
    for i in range(len(result)):
        for j in range(i + 1, len(result)):
            if (result[j]["day"], result[j]["id"]) < (result[i]["day"], result[i]["id"]):
                result[i], result[j] = result[j], result[i]
    return result


def top_spenders(totals, n):
    pairs = [(cents, name) for name, cents in totals.items()]
    pairs.sort()
    pairs.reverse()
    return [name for cents, name in pairs[:n]]
