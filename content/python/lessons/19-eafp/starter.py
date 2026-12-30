def port_from(config):
    if "port" in config and config["port"].isdigit():
        return int(config["port"])
    return 8000


def first_dose(schedule, drug):
    if drug in schedule and len(schedule[drug]) > 0:
        return schedule[drug][0]
    return None
