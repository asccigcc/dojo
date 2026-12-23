# dict keys keep insertion order and give O(1) membership; each version is a fresh list.


class VersionedSet:
    def __init__(self):
        self._items: dict = {}
        self._history: list[list] = [[]]

    def add(self, item):
        if item in self._items:
            return False
        self._items[item] = True
        self._record()
        return True

    def remove(self, item):
        if item not in self._items:
            return False
        del self._items[item]
        self._record()
        return True

    def __contains__(self, item):
        return item in self._items

    @property
    def version(self):
        return len(self._history) - 1

    def items(self, version=None):
        if version is None:
            return list(self._items)
        snapshot = self._snapshot(version)
        return None if snapshot is None else list(snapshot)

    def revert_to(self, version):
        snapshot = self._snapshot(version)
        if snapshot is None:
            return None
        self._items = dict.fromkeys(snapshot, True)
        self._record()
        return self.version

    def diff(self, older, newer):
        before, after = self._snapshot(older), self._snapshot(newer)
        if before is None or after is None:
            return None
        before_lookup, after_lookup = dict.fromkeys(before), dict.fromkeys(after)
        return {"added": [x for x in after if x not in before_lookup],
                "removed": [x for x in before if x not in after_lookup]}

    def _record(self):
        self._history.append(list(self._items))

    def _snapshot(self, version):
        return self._history[version] if 0 <= version <= self.version else None
