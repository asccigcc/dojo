def parse_amounts(lines):
    for line in lines:
        stripped = line.strip()
        if stripped:
            yield int(stripped)


def total(lines):
    return sum(parse_amounts(lines))


def any_large(lines, limit):
    return any(amount > limit for amount in parse_amounts(lines))
