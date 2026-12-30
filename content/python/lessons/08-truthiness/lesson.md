# 08 · Truthiness and `is None`

**The practice.**
- Empty containers, `0`, `""`, and `None` are false, so test a sequence directly: `if not items:`.
- Compare with `None` using `is` / `is not`, never `==`.
- Don't compare booleans with `== True`.

**Why.** It's shorter, it works for any container, and `== None` can be fooled by a custom `__eq__`. `is None` checks identity, which is what you actually mean.

**Source.** [PEP 8, "Programming Recommendations"](https://peps.python.org/pep-0008/#programming-recommendations) and [Truth Value Testing](https://docs.python.org/3/library/stdtypes.html#truth-value-testing) in the Python docs.

## Before → after

```python
if len(queue) == 0 or owner == None or done == True: ...
```

```python
if not queue or owner is None or done: ...
```

## Your exercise

Rewrite the conditions in `summarize` to use truthiness and `is None`.
