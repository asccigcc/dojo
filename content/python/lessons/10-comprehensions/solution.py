def active_ids(members):
    return [member["id"] for member in members if member["active"]]


def names_by_id(members):
    return {member["id"]: member["name"] for member in members}
