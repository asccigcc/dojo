# 23 · No mutable default arguments

**The practice.** Never use a list, dict, or set literal as a default argument. Default to `None`, and build a fresh object inside the function. Also avoid mutating the caller's argument unless that's the point of the function.

**Why.** Default values are evaluated **once**, when the `def` statement runs, not on each call. A `tags=[]` default is a single list shared by every call that omits `tags`, so state leaks from one call into the next. It's one of the most common Python interview gotchas.

**Source.** The Python tutorial's [Default Argument Values](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values), the "Important warning" there.

## Before → after

```python
def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags
```

```python
def add_tag(tag, tags=None):
    tags = [] if tags is None else tags
    tags.append(tag)
    return tags
```

## Your exercise

Remove the mutable defaults from both functions in `practice.py`. `merge_settings` should also return a new dict instead of changing its `base`.
