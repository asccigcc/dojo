# 10 · Versioned Set (no `Set` allowed)

Build a set-like collection **without using Ruby's `Set`**, then make every change versioned so past states can be read back. Modeled on a real Thyme Care step 1 interview (2026-11-19).

> Read ONE part at a time. Run `ruby check.rb 10 <part>` after each.

---

## Part 1: add, remove, list

```ruby
s = VersionedSet.new
s.add("a")        # => true   (newly added)
s.add("a")        # => false  (already present)
s.include?("a")   # => true
s.remove("a")     # => true   (false if it wasn't there)
s.list            # => []
```

- `list` returns the items in the order they were **first added**. Removing and re-adding an item moves it to the end.
- Items can be any value, including `nil` and `false`.
- `list` must return a **copy**: changing the returned array must not change the set.

---

## Part 2: versions

Every change creates a new version. A new set starts at version `0` (empty).

```ruby
s = VersionedSet.new   # version 0: []
s.add("a")             # version 1: ["a"]
s.add("b")             # version 2: ["a", "b"]
s.add("a")             # no change, so no new version
s.remove("a")          # version 3: ["b"]
s.version              # => 3
s.list(1)              # => ["a"]
s.list(2)              # => ["a", "b"]
s.list                 # => ["b"]   (no argument = current)
s.list(99)             # => nil     (unknown version)
```

- Only real changes create versions (a duplicate `add` or a missing `remove` does not).
- Past versions must never change, no matter what happens to the set later, or to an array you returned.

---

## Part 3: revert

- `revert_to(version)` makes the set's contents equal to that version **as a new version** (history is kept, not deleted). It returns the new version number, or `nil` for an unknown version.

```ruby
# continuing Part 2 (current version 3: ["b"])
s.revert_to(2)   # => 4
s.list           # => ["a", "b"]
s.list(3)        # => ["b"]   (version 3 is still there)
```

---

## Part 4: diff between versions

- `diff(from, to)` returns `{ added: [...], removed: [...] }`: items in `to` but not `from`, and items in `from` but not `to`. `added` follows `to`'s order; `removed` follows `from`'s order. It returns `nil` if either version is unknown.

```ruby
s.diff(1, 3)   # => { added: ["b"], removed: ["a"] }
```

---

## Interviewer notes (read after solving)

- **Storage choice:** an Array makes `include?`/`remove` O(n); a Hash (keys = items, insertion-ordered) makes them O(1). Say it out loud.
- **The trap:** saving `@items` itself as a version saves a *reference*. Later changes rewrite history. Save a copy (`dup`, or a fresh `keys` array). Same lesson as Problem 02's snapshots.
- **`nil`/`false` items:** if "present?" is checked with `@hash[item]`, a stored `false` looks absent. Use `key?`.
- **Follow-up:** snapshots cost O(n) memory per version. Alternative: store each change (`[:add, x]` / `[:remove, x]`) and rebuild a version by replaying, or keep snapshots every k versions plus the changes in between. That's the time-vs-memory tradeoff to name.
- **Diff:** build a lookup Hash from one side so each check is O(1), giving O(n + m) instead of O(n × m).
