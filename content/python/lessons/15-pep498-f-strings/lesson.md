# 15 · PEP 498: f-strings

**The practice.** Build text with f-strings: `f"{name} owes ${cents / 100:.2f}"`. They replace `%` formatting, `.format()`, and `+` with `str()` for everyday formatting. Format specs (`:.2f`, `:05d`, `:>10`) and `=` for debugging (`f"{total=}"`) work inside the braces.

**Why.** The values sit right where they appear in the text, so there's no counting `%s`s or matching positions. f-strings are also usually the fastest of the options.

**Source.** [PEP 498 – Literal String Interpolation](https://peps.python.org/pep-0498/). For logging calls, keep `%`-style arguments (`logger.info("paid %s", amount)`), so the message is only formatted when it's actually emitted.

## Before → after

```python
"%s owes $%.2f" % (name, cents / 100)
"Hi {}, due in {} days".format(name, days)
"Member " + str(member_id)
```

```python
f"{name} owes ${cents / 100:.2f}"
f"Hi {name}, due in {days} days"
f"Member {member_id}"
```

## Your exercise

Rewrite all three functions in `practice.py` with f-strings.
