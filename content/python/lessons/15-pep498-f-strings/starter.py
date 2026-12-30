def receipt(name, cents):
    return "%s owes $%.2f" % (name, cents / 100)


def reminder(name, days):
    return "Hi {}, your refill is due in {} days".format(name, days)


def badge(member_id, tier):
    return "Member " + str(member_id) + " (" + tier + ")"
