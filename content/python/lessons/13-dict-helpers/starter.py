def count_words(words):
    counts = {}
    for word in words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts


def group_by_patient(fills):
    groups = {}
    for fill in fills:
        if fill["patient"] not in groups:
            groups[fill["patient"]] = []
        groups[fill["patient"]].append(fill["id"])
    return groups


def plan_for(plans, member):
    if member in plans:
        plan = plans[member]
    else:
        plan = "basic"
    return plan
