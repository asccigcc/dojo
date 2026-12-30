def total_cents(prices: list[int], tax_rate: float) -> int:
    return round(sum(prices) * (1 + tax_rate))


def find_member(members: dict[str, str], member_id: str) -> str | None:
    return members.get(member_id)
