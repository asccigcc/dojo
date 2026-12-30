# 19 · EAFP vs LBYL

**The practice.** Python favors EAFP, "Easier to Ask for Forgiveness than Permission". Try the operation, and catch the specific exception if it fails. The alternative is LBYL, "Look Before You Leap", where you test every precondition first with chains of `if key in d and ...`.

**Why.** EAFP code is shorter and covers cases your checks forget, like `"12a".isdigit()` vs. `int("-5")`. LBYL can also be wrong in concurrent code, because the world can change between the check and the use, for example when a file is deleted after `exists()` returned `True`. Use LBYL when the failure is expensive or very common.

**Source.** The Python glossary entries [EAFP](https://docs.python.org/3/glossary.html#term-EAFP) and [LBYL](https://docs.python.org/3/glossary.html#term-LBYL).

## Before → after

```python
if "port" in config and config["port"].isdigit():
    port = int(config["port"])
else:
    port = 8000
```

```python
try:
    port = int(config["port"])
except (KeyError, ValueError):
    port = 8000
```

## Your exercise

Rewrite both functions in `practice.py` in EAFP style, catching only the exceptions you expect.
