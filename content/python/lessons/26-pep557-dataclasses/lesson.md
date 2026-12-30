# 26 · PEP 557: dataclasses

**The practice.** For classes that mainly hold data, declare the fields with type hints under `@dataclass`. You get `__init__`, `__repr__`, and `__eq__` for free.
- `frozen=True` makes instances immutable.
- `field(default_factory=list)` gives each instance its own mutable default.
- `order=True` adds comparisons.

**Why.** It removes error-prone boilerplate: forgetting a field in `__eq__` is a classic bug. The field list becomes the documentation. FastAPI users will recognize the same idea in Pydantic models.

**Source.** [PEP 557 – Data Classes](https://peps.python.org/pep-0557/) and [`dataclasses`](https://docs.python.org/3/library/dataclasses.html).

## Before → after

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y
    def __eq__(self, other): ...
    def __repr__(self): ...
```

```python
@dataclass
class Point:
    x: int
    y: int
```

## Your exercise

Turn `Prescription` into a dataclass with the same fields, default, repr, and equality.
