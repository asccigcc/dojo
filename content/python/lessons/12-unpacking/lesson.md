# 12 · Unpacking

**The practice.** Use unpacking to give the parts of a sequence names:
- `drug, mg = pair` instead of `pair[0]` and `pair[1]`;
- `first, *rest = values` to split off the head;
- `a, b = b, a` to swap two values without a temporary.

**Why.** Names document meaning, so `mg` says what `pair[1]` hides. Unpacking also fails loudly if the shape is wrong (`ValueError: too many values to unpack`), where indexing silently takes whatever is there.

**Source.** [PEP 3132 – Extended Iterable Unpacking](https://peps.python.org/pep-3132/) and the tutorial's [Tuples and Sequences](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences).

## Before → after

```python
print(f"{row[0]} owes {row[1]}")
```

```python
name, cents = row
print(f"{name} owes {cents}")
```

## Your exercise

Replace every constant index in `practice.py` with unpacking.
