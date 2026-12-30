def active_ids(members):
    ids = []
    for member in members:
        if member["active"]:
            ids.append(member["id"])
    return ids


def names_by_id(members):
    index = {}
    for member in members:
        index[member["id"]] = member["name"]
    return index
