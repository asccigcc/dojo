def summarize(items, owner):
    if len(items) == 0:
        return "empty"
    if owner == None:
        return f"{len(items)} unowned"
    if items[0].get("urgent") == True:
        return "urgent first"
    return "normal"
