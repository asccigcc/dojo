def parse_line(line):
    parts = [part.strip() for part in line.split(",")]
    if len(parts) != 3:
        return None
    name, qty, cents = parts
    return name, int(qty), int(cents)


def parse_items(lines):
    parsed = (parse_line(line) for line in lines)
    return [item for item in parsed if item is not None]


def discount_for(total):
    return total // 10 if total > 10000 else 0


def invoice_summary(lines):
    items = parse_items(lines)
    total = sum(qty * cents for _, qty, cents in items)
    discount = discount_for(total)
    return {"items": len(items), "total": total - discount, "discount": discount}
