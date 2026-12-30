def port_from(config):
    try:
        return int(config["port"])
    except (KeyError, ValueError):
        return 8000


def first_dose(schedule, drug):
    try:
        return schedule[drug][0]
    except (KeyError, IndexError):
        return None
