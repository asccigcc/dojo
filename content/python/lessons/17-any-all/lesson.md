# 17 · `any` and `all`

**The practice.** For "is there at least one?" use `any(cond for x in xs)`, and for "do they all?" use `all(cond for x in xs)`. Both stop as soon as the answer is known.

**Why.** One line replaces a loop with a flag or early returns, and the name says exactly which question you're asking. Note that `all([])` is `True` and `any([])` is `False`.

**Source.** The Python docs for the built-ins [`any`](https://docs.python.org/3/library/functions.html#any) and [`all`](https://docs.python.org/3/library/functions.html#all).

## Before → after

```python
for rx in rxs:
    if rx.overdue:
        return True
return False
```

```python
return any(rx.overdue for rx in rxs)
```

## Your exercise

Replace both loops in `practice.py` with `any` and `all`.
