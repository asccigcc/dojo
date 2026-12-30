def receipt(name, cents):
    return f"{name} owes ${cents / 100:.2f}"


def reminder(name, days):
    return f"Hi {name}, your refill is due in {days} days"


def badge(member_id, tier):
    return f"Member {member_id} ({tier})"
