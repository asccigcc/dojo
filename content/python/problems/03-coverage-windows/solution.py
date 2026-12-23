from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class Period:
    start: int
    finish: int
    payer: str
    priority: int

    def covers(self, day: int) -> bool:
        return self.start <= day <= self.finish


class CoverageBook:
    def __init__(self):
        self._periods: dict[str, list[Period]] = defaultdict(list)

    def add(self, member, start, finish, payer="UNKNOWN", priority=99):
        self._periods[member].append(Period(start, finish, payer, priority))

    def is_covered(self, member, day):
        return any(p.covers(day) for p in self._periods.get(member, []))

    def periods(self, member):
        merged: list[list[int]] = []
        for start, finish in sorted((p.start, p.finish) for p in self._periods.get(member, [])):
            if merged and start <= merged[-1][1] + 1:
                merged[-1][1] = max(merged[-1][1], finish)
            else:
                merged.append([start, finish])
        return [(start, finish) for start, finish in merged]

    def gaps(self, member, from_day, to_day):
        cursor, result = from_day, []
        for start, finish in self.periods(member):
            if start > cursor and cursor <= to_day:
                result.append((cursor, min(start - 1, to_day)))
            cursor = max(cursor, finish + 1)
        if cursor <= to_day:
            result.append((cursor, to_day))
        return result

    def primary_payer(self, member, day):
        covering = [p for p in self._periods.get(member, []) if p.covers(day)]
        # min() keeps the first minimum, so ties go to the earliest-added period.
        return min(covering, key=lambda p: p.priority).payer if covering else None
