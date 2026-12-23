from dataclasses import dataclass
from itertools import count


@dataclass(frozen=True)
class Appointment:
    appointment_id: str
    provider: str
    start: int
    finish: int


class Scheduler:
    def __init__(self):
        self._appointments: dict[str, Appointment] = {}
        self._sequence = count(1)

    def book(self, provider, start, duration):
        if not self._free(provider, start, start + duration):
            return None
        appointment_id = f"A{next(self._sequence)}"
        self._appointments[appointment_id] = Appointment(appointment_id, provider, start, start + duration)
        return appointment_id

    def cancel(self, appointment_id):
        return self._appointments.pop(appointment_id, None) is not None

    def schedule(self, provider):
        return sorted((a.start, a.finish) for a in self._for(provider))

    def next_available(self, provider, after, duration, day_end):
        candidates = sorted({after, *(a.finish for a in self._for(provider) if a.finish > after)})
        return next((start for start in candidates
                     if start + duration <= day_end and self._free(provider, start, start + duration)), None)

    def book_any(self, providers, start, duration):
        free = [p for p in providers if self._free(p, start, start + duration)]
        if not free:
            return None
        provider = min(free, key=lambda p: len(self._for(p)))
        return provider, self.book(provider, start, duration)

    def _for(self, provider):
        return [a for a in self._appointments.values() if a.provider == provider]

    def _free(self, provider, start, finish):
        return not any(start < a.finish and a.start < finish for a in self._for(provider))
