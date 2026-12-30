from collections import Counter, defaultdict


def count_words(words):
    return dict(Counter(words))


def group_by_patient(fills):
    groups = defaultdict(list)
    for fill in fills:
        groups[fill["patient"]].append(fill["id"])
    return dict(groups)


def plan_for(plans, member):
    return plans.get(member, "basic")
