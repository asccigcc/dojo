from collections import Counter
from dataclasses import dataclass

# (label, lowest age, highest age or None for "and up")
BUCKETS = [("0-30", 0, 30), ("31-60", 31, 60), ("61-90", 61, 90), ("90+", 91, None)]


@dataclass
class Charge:
    claim_id: str
    patient: str
    day: int
    seq: int
    remaining: int


class Ledger:
    def __init__(self):
        self._charges: dict[str, Charge] = {}
        self._credit = Counter()  # patient -> money waiting to be applied

    def charge(self, patient, claim_id, amount, day):
        self._charges[claim_id] = Charge(claim_id, patient, day, len(self._charges), amount)
        self._apply_credit(patient)

    def balance(self, patient):
        return sum(c.remaining for c in self._open(patient)) - self._credit[patient]

    def pay(self, patient, amount, day):
        self._credit[patient] += amount
        self._apply_credit(patient)

    def open_charges(self, patient):
        return [(c.claim_id, c.remaining) for c in self._open(patient)]

    def adjust(self, claim_id, amount):
        charge = self._charges.get(claim_id)
        if charge is None:
            return 0
        applied = min(amount, charge.remaining)
        charge.remaining -= applied
        return applied

    def aging(self, patient, today):
        totals = {label: 0 for label, _, _ in BUCKETS}
        for charge in self._open(patient):
            age = today - charge.day
            label = next(label for label, low, high in BUCKETS if age >= low and (high is None or age <= high))
            totals[label] += charge.remaining
        return totals

    def _open(self, patient):
        charges = [c for c in self._charges.values() if c.patient == patient and c.remaining > 0]
        return sorted(charges, key=lambda c: (c.day, c.seq))

    # Payments and credit are the same thing: money waiting to be applied oldest-first.
    def _apply_credit(self, patient):
        for charge in self._open(patient):
            applied = min(self._credit[patient], charge.remaining)
            charge.remaining -= applied
            self._credit[patient] -= applied
