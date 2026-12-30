# 22 · Custom exception classes

**The practice.** When callers need to handle a specific failure of your code, give it a named exception class ending in `Error`, for example `class OutOfStockError(ValueError):`. Subclass the closest built-in exception so existing `except ValueError:` handlers still work, and attach useful data as attributes.

**Why.** Callers can write `except OutOfStockError:` instead of matching on message strings, which break when someone rewords them. The class name also documents the failure modes of your API.

**Source.** The Python tutorial's [User-defined Exceptions](https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions), and [PEP 8, "Exception Names"](https://peps.python.org/pep-0008/#exception-names) for the "Error" suffix.

## Before → after

```python
raise ValueError("not enough metformin")
```

```python
class OutOfStockError(ValueError):
    def __init__(self, drug, requested, available):
        super().__init__(f"not enough {drug}: requested {requested}, have {available}")
        self.drug = drug

raise OutOfStockError("metformin", 30, 10)
```

## Your exercise

Give `Pharmacy.dispense` its own exception class and raise it. Keep it a subclass of `ValueError`, and keep the message starting with "not enough <drug>".
