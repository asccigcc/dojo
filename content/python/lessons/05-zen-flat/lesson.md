# 05 · PEP 20, the Zen of Python: flat is better than nested

**The practice.** Run `import this` in any Python shell to read the 19 aphorisms. This lesson is about two of them, "Flat is better than nested" and "Readability counts". Handle the special cases first with early returns (guard clauses), and return a boolean expression directly instead of wrapping it in `if ...: return True`.

**Why.** Every level of nesting is one more condition the reader must hold in their head. Guard clauses put the edge cases at the top, and the main logic reads straight down.

**Source.** [PEP 20 – The Zen of Python](https://peps.python.org/pep-0020/)

## Before → after

```python
def can_ship(order):
    if order:
        if order.paid:
            if not order.shipped:
                return True
    return False
```

```python
def can_ship(order):
    return bool(order) and order.paid and not order.shipped
```

## Your exercise

Flatten `can_refill` in `practice.py`. Use early returns, keep blocks at most two levels deep, and return the final condition directly.
