# 18 · PEP 343: `with` and context managers

**The practice.** Acquire resources such as files, locks, database connections, and temporary directories with a `with` statement. The context manager releases the resource when the block ends, whether it finishes normally or raises. Pass `encoding="utf-8"` when opening text files.

**Why.** With a manual `f.close()`, an exception in between leaks the file handle (or the lock, or the connection). `with` makes cleanup automatic. Write your own context managers with `contextlib.contextmanager`.

**Source.** [PEP 343 – The "with" Statement](https://peps.python.org/pep-0343/) and [`contextlib`](https://docs.python.org/3/library/contextlib.html).

## Before → after

```python
f = open(path)
data = f.read()
f.close()
```

```python
with open(path, encoding="utf-8") as f:
    data = f.read()
```

## Your exercise

Use `with` for both file operations in `practice.py`.
