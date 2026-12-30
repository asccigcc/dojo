def invoice_summary(lines):
    items = []
    for line in lines:
        parts = line.split(",")
        if len(parts) != 3:
            continue
        name, qty, cents = parts[0].strip(), int(parts[1]), int(parts[2])
        items.append((name, qty, cents))
    total = 0
    for name, qty, cents in items:
        total += qty * cents
    if total > 10000:
        discount = total // 10
    else:
        discount = 0
    return {"items": len(items), "total": total - discount, "discount": discount}
