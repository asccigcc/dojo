# 16 · `sorted(key=...)`

**The practice.** Use `sorted(items, key=...)`, or `list.sort(key=...)` to sort in place. The key returns what to compare. Return a tuple to break ties, and pass `reverse=True` for descending. `operator.itemgetter` and `attrgetter` are handy keys.

**Why.** The built-in sort is stable and O(n log n). The decorate-sort-undecorate and hand-rolled loops it replaces are slower, longer, and easy to get wrong.

**Source.** The Python docs' [Sorting Techniques](https://docs.python.org/3/howto/sorting.html) HOWTO.

## Before → after

```python
pairs = [(cents, name) for name, cents in totals.items()]
pairs.sort()
pairs.reverse()
top = [name for cents, name in pairs[:3]]
```

```python
top = sorted(totals, key=totals.get, reverse=True)[:3]
```

## Your exercise

Replace the hand-written sort in `by_day` and the decorate-sort-undecorate in `top_spenders` with `sorted(..., key=...)`.
