# 09 · Member Referral Network (sets everywhere)

Enrolled members can refer friends and family who might need cancer support. Track enrollment and referrals. Every part has a "have I seen this before?" question, so this is the place to practice reaching for a `set`.

---

## Part 1: enrollment

```python
r = Referrals()
r.enroll("ana")       # -> True   (newly enrolled)
r.enroll("ana")       # -> False  (already enrolled)
r.is_enrolled("ana")  # -> True
r.count()             # -> 1
```

---

## Part 2: referrals

- `refer(referrer, referred)` records that `referrer` referred `referred`. It returns:
  - `"unknown_referrer"` if `referrer` is not enrolled,
  - `"already_enrolled"` if `referred` is already enrolled,
  - `"duplicate"` if `referrer` already referred `referred`,
  - `"ok"` otherwise.
- Checks happen in that order. Referring someone does NOT enroll them.
- `unique_referrals(referrer)` returns the distinct people `referrer` referred, sorted.

---

## Part 3: a member's network

People who were referred can enroll later and refer others.

- `network(member)` returns everyone reachable downstream (the people `member` referred, the people THEY referred, and so on), sorted, NOT including `member`.

---

## Part 4: messy legacy data

A partner's old system is being imported, and its data skips every rule.

- `import_referral(referrer, referred)` records a referral with NO checks (nobody needs to be enrolled, and self-referrals and loops are possible). (`import` is a Python keyword, hence the longer name.)
- `network` must still finish and must never include the member themselves, even when loops exist.
- `common_referrers(a, b)` returns everyone who referred BOTH `a` and `b`, sorted.

---

## Interviewer notes (read after solving)

- Part 1: `set` has no `add?` like Ruby's. Check `member in enrolled` first, then `add`, and say both are O(1).
- Part 2: a dict of sets (`referrer -> set of referred`) makes `"duplicate"` a one-line membership check.
- Part 3: breadth-first search (a `deque`) or depth-first (a list as a stack), with a `visited` set. Say: "the visited set guarantees each person is processed once, so this is O(people + referrals)."
- Part 4: if your Part 3 already used a visited set, loops cost nothing. That's the payoff for writing it carefully in Part 3. Watch out: `defaultdict(set)` CREATES keys when you read them; use `.get(key, frozenset())` for reads.
