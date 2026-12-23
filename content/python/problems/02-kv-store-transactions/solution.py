# Undo-log design: each transaction remembers only the first previous value
# of every key it touches, so begin_tx is O(1) and rollback is O(changes).
from collections import Counter

_MISSING = object()  # "key absent", distinct from a stored None


class Store:
    def __init__(self):
        self._data = {}
        self._counts = Counter()
        self._undo_stack: list[dict] = []

    def get(self, key):
        return self._data.get(key)

    def set(self, key, value):
        self._remember(key)
        self._write(key, value)

    def delete(self, key):
        if key not in self._data:
            return False
        self._remember(key)
        self._write(key, _MISSING)
        return True

    def count(self, value):
        return self._counts[value]

    def begin_tx(self):
        self._undo_stack.append({})

    def rollback(self):
        if not self._undo_stack:
            return False
        for key, previous in self._undo_stack.pop().items():
            self._write(key, previous)
        return True

    def commit(self):
        if not self._undo_stack:
            return False
        self._undo_stack.clear()
        return True

    def keys_with_prefix(self, prefix):
        return sorted(key for key in self._data if key.startswith(prefix))

    def _remember(self, key):
        if self._undo_stack:
            self._undo_stack[-1].setdefault(key, self._data.get(key, _MISSING))

    def _write(self, key, value):
        if key in self._data:
            self._counts[self._data[key]] -= 1
        if value is _MISSING:
            self._data.pop(key, None)
        else:
            self._data[key] = value
            self._counts[value] += 1
