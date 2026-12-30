def describe(pair):
    return f"{pair[0]} takes {pair[1]} mg"


def first_and_rest(values):
    return values[0], values[1:]


def swap(a, b):
    temporary = a
    a = b
    b = temporary
    return a, b
