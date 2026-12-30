# 01 · PEP 8: naming

**The practice.** Classes use `CapWords`. Functions, methods, arguments, and variables use `lowercase_with_underscores`. Constants use `UPPER_CASE`.

**Why.** Python code is read far more often than it is written. When every codebase uses the same naming, you can tell at a glance whether `Thing` is a class or a function, and reviewers stop arguing about style.

**Source.** [PEP 8 – Style Guide for Python Code, "Naming Conventions"](https://peps.python.org/pep-0008/#naming-conventions)

## Before → after

```python
class patientRecord:
    def getName(self, firstName): ...
```

```python
class PatientRecord:
    def get_name(self, first_name): ...
```

## Your exercise

Rename everything in `practice.py` to PEP 8 names: the class becomes `RefillTracker`, and the methods become `add_fill` and `last_fill`. The tests accept either the old names or the new ones, so the behavior check keeps passing while you rename.
