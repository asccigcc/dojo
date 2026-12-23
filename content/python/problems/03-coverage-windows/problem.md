# 03 · Insurance Coverage Windows (intervals)

Members have insurance coverage periods. Days are integers and ranges are inclusive (`(1, 10)` covers days 1 through 10). This connects to your eligibility work, so mention that while you solve it.

---

## Part 1: add and check

```python
book = CoverageBook()
book.add("m1", 1, 10)
book.is_covered("m1", 5)   # -> True
book.is_covered("m1", 11)  # -> False
book.is_covered("m2", 5)   # -> False
```

---

## Part 2: merged periods

- `periods(member)` returns a sorted list of merged `(start, end)` tuples.
- Merge both overlapping AND adjacent periods: `(1, 10)` + `(11, 20)` → `(1, 20)`.

---

## Part 3: gaps

- `gaps(member, from_day, to_day)` returns the uncovered `(start, end)` sub-ranges inside `[from_day, to_day]`, sorted.

```python
# coverage (5, 10), (20, 25)
book.gaps("m1", 1, 30)  # -> [(1, 4), (11, 19), (26, 30)]
```

---

## Part 4: primary payer

`add` now accepts `payer=` and `priority=` keyword arguments (defaults `"UNKNOWN"` and `99`). A lower priority number means primary.

- `primary_payer(member, day)` returns the payer with the lowest priority covering that day, or `None`.
- Ties go to the period that was added first.
- `is_covered`, `periods`, and `gaps` ignore payers (all coverage counts).

---

## Interviewer notes (read after solving)

- Sort-then-sweep merge is O(n log n). Explain the adjacent-merge choice: coverage on day 10 and day 11 means no gap.
- Edge cases: an empty member, a range fully covered (`[]`), periods that extend past `from_day`/`to_day`, and periods added out of order.
- `min(periods, key=lambda p: p.priority)` returns the FIRST minimum, which is exactly the tie rule. Say so.
