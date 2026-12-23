import math
from dataclasses import dataclass


@dataclass
class Prescription:
    rx_id: str
    patient: str
    drug: str
    days_supply: int
    remaining: int
    last_fill: int | None = None

    @property
    def due_day(self) -> int | None:
        return None if self.last_fill is None else self.last_fill + self.days_supply


class RefillTracker:
    def __init__(self):
        self._rxs: dict[str, Prescription] = {}

    def add_prescription(self, rx_id, patient, drug, days_supply, fills):
        self._rxs[rx_id] = Prescription(rx_id, patient, drug, days_supply, fills)

    def fill(self, rx_id, day):
        rx = self._rxs[rx_id]
        if rx.remaining == 0:
            return "no_refills"
        if rx.last_fill is not None and day < rx.last_fill + math.ceil(rx.days_supply * 0.75):
            return "too_early"
        rx.remaining -= 1
        rx.last_fill = day
        return "ok"

    def remaining(self, rx_id):
        return self._rxs[rx_id].remaining

    def next_due(self, rx_id):
        return self._rxs[rx_id].due_day

    def overdue(self, today):
        late = [rx for rx in self._rxs.values()
                if rx.remaining > 0 and rx.due_day is not None and rx.due_day < today]
        return [rx.rx_id for rx in sorted(late, key=lambda rx: (rx.due_day, rx.rx_id))]

    def patient_summary(self, patient):
        return {rx.drug: rx.remaining for rx in self._rxs.values() if rx.patient == patient}
