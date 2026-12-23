from collections import defaultdict, deque

NONE = frozenset()


class Referrals:
    def __init__(self):
        self._enrolled: set[str] = set()
        self._referred: dict[str, set[str]] = defaultdict(set)  # referrer -> people referred

    def enroll(self, member):
        if member in self._enrolled:
            return False
        self._enrolled.add(member)
        return True

    def is_enrolled(self, member):
        return member in self._enrolled

    def count(self):
        return len(self._enrolled)

    def refer(self, referrer, referred):
        if referrer not in self._enrolled:
            return "unknown_referrer"
        if referred in self._enrolled:
            return "already_enrolled"
        if referred in self._referred_by(referrer):
            return "duplicate"
        self._referred[referrer].add(referred)
        return "ok"

    def unique_referrals(self, referrer):
        return sorted(self._referred_by(referrer))

    # Breadth-first walk; the visited set makes loops harmless.
    def network(self, member):
        visited, queue = {member}, deque([member])
        while queue:
            for person in self._referred_by(queue.popleft()):
                if person not in visited:
                    visited.add(person)
                    queue.append(person)
        return sorted(visited - {member})

    def import_referral(self, referrer, referred):
        self._referred[referrer].add(referred)

    def common_referrers(self, a, b):
        return sorted(referrer for referrer, people in self._referred.items() if a in people and b in people)

    # .get avoids defaultdict's default factory, so reads never create keys.
    def _referred_by(self, member):
        return self._referred.get(member, NONE)
