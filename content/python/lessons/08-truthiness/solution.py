def summarize(items, owner):
    if not items:
        return "empty"
    if owner is None:
        return f"{len(items)} unowned"
    if items[0].get("urgent"):
        return "urgent first"
    return "normal"
