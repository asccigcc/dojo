# 31 · pytest idioms: plain asserts, fixtures, parametrize

**The practice.** Write tests as plain functions with plain `assert`.
- Share setup through fixtures (`@pytest.fixture`, requested by naming it as an argument).
- Express "same test, different data" with `@pytest.mark.parametrize`.
- Use `pytest.raises` for expected exceptions and `tmp_path` for temporary files.

**Why.**
- pytest's assertion rewriting shows both sides of a failing `assert`, so `assertEqual` and friends are unnecessary.
- Parametrize turns four copy-pasted tests into one test with a readable data table, and each case still passes or fails on its own.
- Fixtures make setup explicit and reusable.

**Source.** The pytest docs: [How to parametrize fixtures and test functions](https://docs.pytest.org/en/stable/how-to/parametrize.html) and [How to use fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html) (pytest is a tool, not a PEP).

## Before → after

```python
class SlugTest(unittest.TestCase):
    def test_one(self):
        self.assertEqual(slugify("A B"), "a-b")
    def test_two(self):
        self.assertEqual(slugify("C"), "c")
```

```python
@pytest.mark.parametrize(("text", "expected"), [("A B", "a-b"), ("C", "c")])
def test_slugify(text, expected):
    assert slugify(text) == expected
```

## Your exercise

`practice.py` contains `slugify` and a unittest-style test class. Rewrite the tests in pytest style:
- one parametrized test covering the same four cases;
- one test that uses a fixture;
- plain `assert` statements.

The behavior check runs your tests with pytest and requires at least four passing test cases.
