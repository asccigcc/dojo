# 09 · `enumerate` and `zip` instead of index loops

**The practice.** Iterate over items directly. When you also need a position, use `enumerate(items, start=1)`. To walk several sequences together, use `zip(a, b)`, and pass `strict=True` when they must be the same length.

**Why.** Index loops are noisy (`names[i]` everywhere), easy to get off by one, and fail on iterables you can't index, like generators and files. `enumerate` and `zip` say what you mean.

**Source.** [PEP 279 – The enumerate() built-in function](https://peps.python.org/pep-0279/), and [PEP 618 – Add Optional Length-Checking To zip](https://peps.python.org/pep-0618/) for `strict=True`.

## Before → after

```python
for i in range(len(names)):
    print(i + 1, names[i], ages[i])
```

```python
for number, (name, age) in enumerate(zip(names, ages, strict=True), start=1):
    print(number, name, age)
```

## Your exercise

Replace both index loops in `practice.py`: one with `enumerate`, the other with `zip`.
