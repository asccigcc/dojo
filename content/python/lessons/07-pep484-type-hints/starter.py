def total_cents(prices, tax_rate):
    return round(sum(prices) * (1 + tax_rate))


def find_member(members, member_id):
    return members.get(member_id)
