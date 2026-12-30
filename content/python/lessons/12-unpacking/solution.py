def describe(pair):
    drug, mg = pair
    return f"{drug} takes {mg} mg"


def first_and_rest(values):
    first, *rest = values
    return first, rest


def swap(a, b):
    a, b = b, a
    return a, b
