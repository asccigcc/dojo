# 27 · PEP 428: `pathlib` instead of `os.path`

**The practice.** Represent filesystem paths with `pathlib.Path`:
- join them with `/`;
- use methods like `exists()`, `mkdir(parents=True, exist_ok=True)`, `read_text()`, `write_text()`, `glob()`;
- use attributes like `.name`, `.suffix`, `.parent`.

**Why.** Paths become objects instead of strings, so there are no more nested `os.path.join(os.path.dirname(...))` calls. They also work the same on Windows and Unix. Most standard library functions accept `Path` objects directly.

**Source.** [PEP 428 – The pathlib module – object-oriented filesystem paths](https://peps.python.org/pep-0428/) and [`pathlib`](https://docs.python.org/3/library/pathlib.html).

## Before → after

```python
path = os.path.join(folder, name + ".txt")
if os.path.exists(path):
    with open(path) as f:
        text = f.read()
```

```python
path = Path(folder) / f"{name}.txt"
if path.exists():
    text = path.read_text(encoding="utf-8")
```

## Your exercise

Rewrite `save_note` and `read_note` with `pathlib`, without using `os` at all.
