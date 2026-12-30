# 20 · Catch specific exceptions (no bare `except`)

**The practice.** Name the exceptions you expect: `except ValueError:`, or `except (KeyError, IndexError):`. Never use a bare `except:`, and avoid `except Exception:` unless you log the error and re-raise it, at a top-level boundary.

**Why.** A bare `except:` also swallows `KeyboardInterrupt` and `SystemExit`. Even `except Exception` turns real bugs, like a `NameError` from a typo, into quiet wrong answers. A narrow `except` documents exactly which failure you're handling.

**Source.** [PEP 8, "Programming Recommendations"](https://peps.python.org/pep-0008/#programming-recommendations): "When catching exceptions, mention specific exceptions whenever possible instead of using a bare `except:` clause."

## Before → after

```python
try:
    dose = int(text)
except:
    dose = None
```

```python
try:
    dose = int(text)
except ValueError:
    dose = None
```

## Your exercise

Narrow both `except` clauses in `practice.py` to the exception each one actually expects.
