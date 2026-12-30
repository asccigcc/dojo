"""Small helpers for prescription labels."""


def dose_per_day(total_mg, days):
    """Return the daily dose in mg."""
    return total_mg / days


def label(drug, mg):
    """Return a printable label such as "metformin 500 mg"."""
    return f"{drug} {mg} mg"
