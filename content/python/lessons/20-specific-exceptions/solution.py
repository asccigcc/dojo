def parse_dose(text):
    try:
        return int(text)
    except ValueError:
        return None


def ratio(part, whole):
    try:
        return part / whole
    except ZeroDivisionError:
        return None
