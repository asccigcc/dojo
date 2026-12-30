# 30 · PEP 572: the walrus operator (`:=`), used sparingly

**The practice.** An assignment expression, `name := value`, binds a name inside an expression. It earns its place in two spots:
- a `while` loop that reads before testing: `while (chunk := read()):`;
- a comprehension or `if` that would otherwise compute the same thing twice: `if (m := pattern.search(line)):`.

Avoid it anywhere a normal assignment reads just as well.

**Why.** Used well, it removes duplicated code, like the "read once before the loop and again at the end" pattern. Used everywhere, it hides assignments inside conditions. PEP 572 itself recommends limiting it to the cases where it improves clarity.

**Source.** [PEP 572 – Assignment Expressions](https://peps.python.org/pep-0572/)

## Before → after

```python
match = pattern.search(line)
if match:
    use(match.group(1))
```

```python
if (match := pattern.search(line)):
    use(match.group(1))
```

## Your exercise

Use `:=` in `member_ids`, to stop calling `re.search` separately before using the match, and in `read_chunks`, to remove the duplicated `pop` before and inside the loop. Use it at most twice in the file.
