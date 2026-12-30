# 07 · PEP 484: type hints

**The practice.** Annotate function parameters and return types. Use the built-in generics (`list[int]`, `dict[str, str]`) and `X | None` for values that may be missing.

**Why.** Hints are documentation that tools check. Editors autocomplete from them, type checkers (mypy, pyright) catch whole classes of bugs before runtime, and FastAPI and Pydantic use them to validate data. Python does not enforce them at runtime.

**Source.** [PEP 484 – Type Hints](https://peps.python.org/pep-0484/). `list[int]` comes from PEP 585 and `X | None` from PEP 604.

## Before → after

```python
def find(members, member_id):
    return members.get(member_id)
```

```python
def find(members: dict[str, str], member_id: str) -> str | None:
    return members.get(member_id)
```

## Your exercise

Add type hints to every parameter and return value in `practice.py`.
