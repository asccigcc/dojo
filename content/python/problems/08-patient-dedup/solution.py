import re
from collections import Counter, defaultdict

NICKNAMES = {"bob": "robert", "rob": "robert", "bill": "william",
             "will": "william", "liz": "elizabeth", "beth": "elizabeth"}
FIELDS = ("first", "last", "dob", "phone")


def letters(name):
    return re.sub(r"[^a-z]", "", (name or "").lower())


def first_name(name):
    return NICKNAMES.get(letters(name), letters(name))


class Dedup:
    def __init__(self):
        self._records: dict[int, dict] = {}

    def add(self, record_id, first, last, dob, phone=None):
        self._records[record_id] = {"first": first, "last": last, "dob": dob, "phone": phone}

    # Records sharing any match key are connected; groups are connected components.
    def duplicate_groups(self):
        buckets = defaultdict(list)
        for record_id, record in self._records.items():
            for key in self._match_keys(record):
                buckets[key].append(record_id)
        groups = [sorted(group) for group in self._components(buckets.values()) if len(group) > 1]
        return sorted(groups)

    def golden_record(self, ids):
        rows = [self._records[record_id] for record_id in sorted(ids)]
        return {field: self._most_common(row[field] for row in rows) for field in FIELDS}

    @staticmethod
    def _match_keys(record):
        keys = [("name", first_name(record["first"]), letters(record["last"]), record["dob"])]
        digits = re.sub(r"\D", "", record["phone"] or "")
        if len(digits) >= 10:
            keys.append(("phone", digits[-10:], record["dob"]))
        return keys

    def _components(self, buckets):
        neighbors = defaultdict(list)
        for ids in buckets:
            for record_id in ids:
                neighbors[record_id].extend(ids)
        seen, groups = set(), []
        for start in self._records:
            if start in seen:
                continue
            stack, group = [start], []
            while stack:
                current = stack.pop()
                if current not in seen:
                    seen.add(current)
                    group.append(current)
                    stack.extend(neighbors[current])
            groups.append(group)
        return groups

    # Counter keeps first-seen order for ties, and rows arrive sorted by id.
    @staticmethod
    def _most_common(values):
        present = [v for v in values if v is not None and str(v).strip()]
        return Counter(present).most_common(1)[0][0] if present else None
