# 10 · Versioned Set (no `set` allowed)

Build a set-like collection **without using Python's `set` or `frozenset`**, then make every change versioned so past states can be read back. Modeled on a real Thyme Care step 1 interview (2026-11-19).

---

## Part 1: add, remove, list

```python
s = VersionedSet()
s.add("a")        # -> True   (newly added)
s.add("a")        # -> False  (already present)
"a" in s          # -> True   (implement __contains__)
s.remove("a")     # -> True   (False if it wasn't there)
s.items()         # -> []
```

- `items()` returns the items in the order they were **first added**. Removing and re-adding an item moves it to the end.
- Items can be any hashable value, including `None` and `False`.
- `items()` must return a **copy**: changing the returned list must not change the set.

---

## Part 2: versions

Every change creates a new version. A new set starts at version `0` (empty).

```python
s = VersionedSet()     # version 0: []
s.add("a")             # version 1: ["a"]
s.add("b")             # version 2: ["a", "b"]
s.add("a")             # no change, so no new version
s.remove("a")          # version 3: ["b"]
s.version              # -> 3   (a read-only property)
s.items(1)             # -> ["a"]
s.items(2)             # -> ["a", "b"]
s.items()              # -> ["b"]   (no argument = current)
s.items(99)            # -> None    (unknown version)
```

- Only real changes create versions (a duplicate `add` or a missing `remove` does not).
- Past versions must never change, no matter what happens to the set later, or to a list you returned.

---

## Part 3: revert

- `revert_to(version)` makes the set's contents equal to that version **as a new version** (history is kept, not deleted). It returns the new version number, or `None` for an unknown version.

```python
# continuing Part 2 (current version 3: ["b"])
s.revert_to(2)   # -> 4
s.items()        # -> ["a", "b"]
s.items(3)       # -> ["b"]   (version 3 is still there)
```

---

## Part 4: diff between versions

- `diff(older, newer)` returns `{"added": [...], "removed": [...]}`: items in `newer` but not `older`, and items in `older` but not `newer`. `added` follows `newer`'s order; `removed` follows `older`'s order. It returns `None` if either version is unknown.

```python
s.diff(1, 3)   # -> {"added": ["b"], "removed": ["a"]}
```

---

## Interviewer notes (read after solving)

- **Storage choice:** a list makes `in`/`remove` O(n); a dict (keys = items, insertion-ordered since Python 3.7) makes them O(1). Say it out loud.
- **The trap:** saving `self._items` itself as a version saves a *reference*. Later changes rewrite history. Save a copy (`list(self._items)`). Same lesson as Problem 02's snapshots.
- **Falsy items:** if "present?" is checked with `if self._items.get(item):`, a stored `False` or `None` looks absent. Use `item in self._items`.
- **Python gotcha:** `True == 1` and `hash(True) == hash(1)`, so a dict-based set treats `True` and `1` as the same item, exactly like the built-in `set`. Mention it if they ask about mixed types.
- **Follow-up:** snapshots cost O(n) memory per version. Alternative: store each change (`("add", x)` / `("remove", x)`) and rebuild a version by replaying, or keep snapshots every k versions plus the changes in between. That's the time-vs-memory tradeoff to name.
- **Diff:** build a lookup dict from one side so each check is O(1), giving O(n + m) instead of O(n × m).
