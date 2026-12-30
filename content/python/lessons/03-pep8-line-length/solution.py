def eligible(member):
    return (
        member["active"]
        and member["age"] >= 18
        and member["plan"] in ("gold", "silver")
        and not member["flagged"]
    )


def greeting(member):
    return (
        f"Hello {member['name']}, your plan is {member['plan']} "
        f"and it renews on {member['renews']}"
    )
