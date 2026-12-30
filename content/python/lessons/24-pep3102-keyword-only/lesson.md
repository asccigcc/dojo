# 24 · PEP 3102: keyword-only arguments

**The practice.** Put a bare `*` in the signature, and every parameter after it must be passed by name. Use this for boolean flags and for options that are easy to mix up.

**Why.** `schedule_visit("ana", 3, True, False)` is unreadable, and swapping the two booleans is a silent bug. `schedule_visit("ana", 3, urgent=True)` documents itself, and you can add or reorder options later without breaking callers.

**Source.** [PEP 3102 – Keyword-Only Arguments](https://peps.python.org/pep-3102/)

## Before → after

```python
def export(rows, header=True, compress=False): ...
export(rows, False, True)
```

```python
def export(rows, *, header=True, compress=False): ...
export(rows, header=False, compress=True)
```

## Your exercise

Make the two flags of `schedule_visit` keyword-only.
