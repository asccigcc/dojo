# 03 · PEP 8: maximum line length

**The practice.** Limit lines to 79 characters. To wrap a long expression, use the implied line continuation inside parentheses, brackets, or braces, not backslashes. When a line breaks around a binary operator, put the operator at the start of the new line.

**Why.** Short lines fit side-by-side diffs, code review tools, and split editor panes. The parentheses style also keeps each condition on its own line, so a reviewer can read them one at a time.

**Source.** [PEP 8, "Maximum Line Length"](https://peps.python.org/pep-0008/#maximum-line-length) and "Should a Line Break Before or After a Binary Operator?". Many teams raise the limit, for example to 88 with Black. Follow your project's setting, but know where the default comes from.

## Before → after

```python
ok = member["active"] and member["age"] >= 18 and member["plan"] in ("gold", "silver")
```

```python
ok = (
    member["active"]
    and member["age"] >= 18
    and member["plan"] in ("gold", "silver")
)
```

## Your exercise

Wrap the long lines in `practice.py` so that every line is 79 characters or fewer.
