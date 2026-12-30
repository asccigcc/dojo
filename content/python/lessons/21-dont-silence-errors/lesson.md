# 21 · Errors should never pass silently

**The practice.** If you decide to recover from an error, do it explicitly:
- catch the specific exception;
- record what happened (log it with context);
- then return a fallback.

Never write `except: pass` or `except Exception: pass`.

**Why.** Silent failures turn into mysterious behavior far from the cause, like "why are my settings empty?". One log line saves an hour of debugging. If you can't recover meaningfully, let the exception propagate.

**Source.** [PEP 20 – The Zen of Python](https://peps.python.org/pep-0020/): "Errors should never pass silently. Unless explicitly silenced."

## Before → after

```python
try:
    return json.loads(text)
except Exception:
    pass
return {}
```

```python
try:
    return json.loads(text)
except json.JSONDecodeError:
    logger.warning("ignoring invalid settings: %r", text[:40])
    return {}
```

## Your exercise

Make the failure in `load_settings` visible. Catch `json.JSONDecodeError` and log a warning with a module logger, then keep returning `{}` for invalid input.
