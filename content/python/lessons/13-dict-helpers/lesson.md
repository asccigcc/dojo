# 13 · `dict.get`, `setdefault`, `defaultdict` (and `Counter`)

**The practice.** Reach for the tool that matches the job:
- `d.get(key, default)` reads with a fallback;
- `d.setdefault(key, []).append(x)` creates a value on first use;
- `collections.defaultdict(list)` does that for every key;
- `collections.Counter` counts things.

**Why.** It removes a branch and the double lookup (`if k in d: d[k]`), and it states the intent in one call.

**Source.** The Python docs for [`dict.get` / `dict.setdefault`](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict), [`collections.defaultdict`](https://docs.python.org/3/library/collections.html#collections.defaultdict), and [`collections.Counter`](https://docs.python.org/3/library/collections.html#collections.Counter).

## Before → after

```python
if word in counts:
    counts[word] += 1
else:
    counts[word] = 1
```

```python
counts = Counter(words)
```

## Your exercise

Rewrite the three functions in `practice.py` with `Counter`, `defaultdict` (or `setdefault`), and `dict.get`.
