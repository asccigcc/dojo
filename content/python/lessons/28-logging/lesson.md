# 28 · `logging` instead of `print`

**The practice.** In library and application code, report what happened through a module-level logger: `logger = logging.getLogger(__name__)`. Pick a level (`debug`, `info`, `warning`, `error`, `exception`), and pass arguments %-style: `logger.warning("skipping %s", payment_id)`. Leave `print` for command-line output that the user asked for.

**Why.**
- Logs carry a level, a timestamp, and the module name.
- They can be filtered, sent to files or monitoring, or silenced in tests, all without changing code.
- `print` mixes diagnostics into your program's real output.
- %-style arguments are only formatted if the message is actually emitted.

**Source.** The Python docs' [Logging HOWTO](https://docs.python.org/3/howto/logging.html), which recommends `logging.getLogger(__name__)` per module.

## Before → after

```python
print("skipping negative payment", payment["id"])
```

```python
logger = logging.getLogger(__name__)
logger.warning("skipping negative payment %s", payment["id"])
```

## Your exercise

Replace the `print` calls in `reconcile` with a module logger, using a warning for skipped payments and info for the summary.
