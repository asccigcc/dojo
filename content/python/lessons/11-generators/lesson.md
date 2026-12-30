# 11 · Generators for large data

**The practice.**
- When you produce a sequence that's consumed once, especially from a large source like a file, a query, or an API page, `yield` items from a generator function instead of returning a list.
- Pass generator expressions, with no brackets, to consumers like `sum`, `any`, `max`, and `"".join`.

**Why.** A generator holds one item at a time, so memory stays flat whether the input has ten lines or ten million. `any` and `all` can also stop early. The tradeoff: a generator can be iterated only once.

**Source.** [PEP 255 – Simple Generators](https://peps.python.org/pep-0255/), [PEP 289 – Generator Expressions](https://peps.python.org/pep-0289/), and the [Generators](https://docs.python.org/3/tutorial/classes.html#generators) section of the tutorial.

## Before → after

```python
def lines_of(path):
    result = []
    for line in open(path):
        result.append(line.strip())
    return result

total = sum([len(line) for line in lines_of(path)])
```

```python
def lines_of(path):
    with open(path) as f:
        for line in f:
            yield line.strip()

total = sum(len(line) for line in lines_of(path))
```

## Your exercise

Make `parse_amounts` a generator, and stop building throwaway lists in `total` and `any_large`.
