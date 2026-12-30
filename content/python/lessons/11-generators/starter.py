def parse_amounts(lines):
    amounts = []
    for line in lines:
        stripped = line.strip()
        if stripped:
            amounts.append(int(stripped))
    return amounts


def total(lines):
    return sum([amount for amount in parse_amounts(lines)])


def any_large(lines, limit):
    return any([amount > limit for amount in parse_amounts(lines)])
