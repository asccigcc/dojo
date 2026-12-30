# 29 · `if __name__ == "__main__":`

**The practice.** Put a module's script behavior (reading `sys.argv`, printing, starting work) in a `main()` function. Call it only under `if __name__ == "__main__":`. At the top level, keep only imports, constants, functions, and classes.

**Why.** Every `import` runs the module's top-level code. Without the guard, importing your module from a test or another module would run the script, printing, parsing the wrong argv, or doing real work. With the guard, `python practice.py` still works and `import practice` is side-effect free.

**Source.** The Python docs: [`__main__` — Top-level code environment](https://docs.python.org/3/library/__main__.html).

## Before → after

```python
def main(): ...

main()
```

```python
def main(): ...


if __name__ == "__main__":
    main()
```

## Your exercise

Move the script part of `practice.py` under a main guard. Leave `main(argv)` itself unchanged.
