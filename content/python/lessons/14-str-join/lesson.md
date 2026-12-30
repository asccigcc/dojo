# 14 · `str.join` instead of `+=` in loops

**The practice.** Build text from many pieces with `separator.join(pieces)`, usually passing a generator expression. Don't grow a string with `+=` inside a loop.

**Why.** Strings are immutable, so each `+=` may copy everything built so far, which is quadratic in the worst case. `join` also removes the "don't add a comma before the first item" bookkeeping.

**Source.** [PEP 8, "Programming Recommendations"](https://peps.python.org/pep-0008/#programming-recommendations): don't rely on CPython's in-place string concatenation (`a += b`) in performance-sensitive code; use `''.join()` instead.

## Before → after

```python
line = ""
for i, v in enumerate(values):
    if i:
        line += ","
    line += str(v)
```

```python
line = ",".join(str(v) for v in values)
```

## Your exercise

Rewrite `csv_line` and `report` in `practice.py` using `join`.
