# 25 · Small functions that do one thing

**The practice.** Give each step of a computation its own small function with a descriptive name: parse a line, compute a discount, then assemble the summary. The top-level function should read like a short recipe.

**Why.** Small functions can be tested on their own, reused, and understood without scrolling. Their names explain the "what", so the body only needs to show the "how". This is a widely shared guideline rather than a PEP. It follows from the Zen's "Simple is better than complex" and "Readability counts".

**Source.** [PEP 20 – The Zen of Python](https://peps.python.org/pep-0020/) (guiding principle; there is no PEP that sets a function size).

## Before → after

```python
def summary(lines):
    # 20 lines: parse, validate, total, discount, format...
```

```python
def summary(lines):
    items = parse_items(lines)
    total = sum(qty * cents for _, qty, cents in items)
    return format_summary(items, total, discount_for(total))
```

## Your exercise

Split `invoice_summary` into at least three functions, each with 6 statements or fewer. Keep its result exactly the same.
