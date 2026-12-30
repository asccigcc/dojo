def parse_dose(text):
    try:
        return int(text)
    except:
        return None


def ratio(part, whole):
    try:
        return part / whole
    except Exception:
        return None
