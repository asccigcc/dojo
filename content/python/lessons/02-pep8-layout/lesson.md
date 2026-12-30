# 02 · PEP 8: whitespace and layout

**The practice.**
- One space around `=` and comparisons, and one space after commas.
- Two blank lines between top-level functions and classes, and one between methods.
- One statement per line: no `;`, and no `if x: do()` on one line.

**Why.** Consistent layout makes structure visible. Blank lines show where one idea ends and the next begins, and one statement per line keeps diffs and tracebacks pointing at a single thing.

**Source.** [PEP 8, "Code Lay-out"](https://peps.python.org/pep-0008/#code-lay-out) and its sections on whitespace in expressions and statements.

## Before → after

```python
def area(w,h):
    if w<0: return 0
    a=w*h; return a
def perimeter(w,h): ...
```

```python
def area(w, h):
    if w < 0:
        return 0
    return w * h


def perimeter(w, h): ...
```

## Your exercise

Reformat `practice.py` so it follows PEP 8 layout. Do not change what it computes.
