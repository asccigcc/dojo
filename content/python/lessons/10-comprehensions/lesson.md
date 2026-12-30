# 10 · Comprehensions (and when not to use them)

**The practice.** For a simple "filter and transform into a new collection" loop, use a comprehension: `[f(x) for x in xs if cond(x)]`, or `{k: v for ...}` for a dict. Don't use one when the body has side effects (printing, writing), needs more than one or two `for` and `if` clauses, or when a plain loop with names would read better.

**Why.** A comprehension says "this builds a collection" in one expression, with no half-built list for readers to track. A comprehension crammed with logic is harder to read than the loop it replaced.

**Source.** [PEP 202 – List Comprehensions](https://peps.python.org/pep-0202/), [PEP 274 – Dict Comprehensions](https://peps.python.org/pep-0274/), and the tutorial's [List Comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions).

## Before → after

```python
ids = []
for m in members:
    if m["active"]:
        ids.append(m["id"])
```

```python
ids = [m["id"] for m in members if m["active"]]
```

## Your exercise

Turn both loops in `practice.py` into comprehensions: a list comprehension and a dict comprehension.
