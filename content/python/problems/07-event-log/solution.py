from bisect import bisect_left
from collections import Counter
from dataclasses import dataclass
from itertools import pairwise


@dataclass(frozen=True)
class Event:
    ts: int
    member: str
    kind: str


class EventLog:
    def __init__(self):
        self._events: list[Event] = []

    def ingest(self, line):
        fields = [field.strip() for field in line.split(",")]
        if len(fields) != 3:
            return False
        ts, member, kind = fields
        if not (ts.isascii() and ts.isdigit()) or not member or not kind:
            return False
        self._events.append(Event(int(ts), member, kind))
        return True

    def count_by_type(self):
        return dict(Counter(e.kind for e in self._events))

    def top_members(self, k):
        counts = Counter(e.member for e in self._events)
        return [member for member, _ in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:k]]

    def sessions(self, member, gap):
        times = sorted(e.ts for e in self._events if e.member == member)
        if not times:
            return 0
        return 1 + sum(1 for a, b in pairwise(times) if b - a > gap)

    def busiest_window(self, window):
        times = sorted(e.ts for e in self._events)
        best = None
        for left, start in enumerate(times):
            count = bisect_left(times, start + window) - left
            if best is None or count > best[1]:
                best = (start, count)
        return best
