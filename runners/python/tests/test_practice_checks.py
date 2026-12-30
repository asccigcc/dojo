import ast
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "harness"))

from practice_checks import CHECKS, run_checks  # noqa: E402


def rules(source, *specs):
    return [v["rule"] for v in run_checks(ast.parse(source), list(specs))]


@pytest.mark.parametrize(("spec", "bad", "good"), [
    ("uses_with", "f = open('x')\ndata = f.read()\nf.close()", "with open('x') as f:\n    data = f.read()"),
    ("no_range_len", "for i in range(len(xs)):\n    print(xs[i])", "for i, x in enumerate(xs):\n    print(i, x)"),
    ("uses_enumerate", "i = 0\nfor x in xs:\n    i += 1", "for i, x in enumerate(xs):\n    pass"),
    ("uses_zip", "for i in range(3):\n    a[i] + b[i]", "for x, y in zip(a, b):\n    x + y"),
    ("no_nested_loops", "for a in xs:\n    for b in ys:\n        pass", "for a in xs:\n    pass"),
    ("uses_yield", "def f(xs):\n    return [x for x in xs]", "def f(xs):\n    yield from xs"),
    ("no_list_comp_in_reducer", "sum([x for x in xs])", "sum(x for x in xs)"),
    ("no_constant_index", "name = pair[0]", "name, dose = pair"),
    ("uses_tuple_unpacking", "name = pair[0]", "name, dose = pair"),
    ("no_membership_test", "if k in d:\n    v = d[k]", "v = d.get(k)"),
    ("uses_dict_helpers", "v = d[k] if k in d else 0", "v = d.get(k, 0)"),
    ("no_len_compare", "if len(xs) == 0:\n    pass", "if not xs:\n    pass"),
    ("no_str_concat_in_loop", "s = ''\nfor x in xs:\n    s += x", "s = ''.join(xs)"),
    ("uses_join", "s = ''\nfor x in xs:\n    s += x", "s = ', '.join(xs)"),
    ("uses_fstring", "msg = 'hi ' + name", "msg = f'hi {name}'"),
    ("no_str_concat_format", "msg = 'n=' + str(n)", "msg = f'n={n}'"),
    ("uses_sorted_key", "xs.sort()", "xs.sort(key=len)"),
    ("uses_any_all", "found = False\nfor x in xs:\n    found = found or x", "found = any(xs)"),
    ("uses_try_except", "if k in d:\n    v = d[k]", "try:\n    v = d[k]\nexcept KeyError:\n    v = 0"),
    ("defines_exception", "raise ValueError('x')", "class NoRefillsError(ValueError):\n    pass\n\nraise NoRefillsError('x')"),
    ("max_nesting:2", "def f(x):\n    if x:\n        if x > 1:\n            if x > 2:\n                return 1",
     "def f(x):\n    if x > 2:\n        return 1"),
    ("max_statements:2", "def f():\n    a = 1\n    b = 2\n    return a + b", "def f():\n    return 3"),
    ("min_functions:2", "def f():\n    pass", "def f():\n    pass\n\ndef g():\n    pass"),
    ("keyword_only", "def f(x, urgent=False):\n    pass", "def f(x, *, urgent=False):\n    pass"),
    ("uses_dataclass", "class P:\n    def __init__(self, x):\n        self.x = x",
     "from dataclasses import dataclass\n\n@dataclass\nclass P:\n    x: int"),
    ("no_dunder_boilerplate", "class P:\n    def __repr__(self):\n        return 'P'", "class P:\n    pass"),
    ("uses_logging", "print('x')", "import logging\nlog = logging.getLogger(__name__)"),
    ("main_guard", "def main():\n    pass\n\nmain()", "def main():\n    pass\n\nif __name__ == '__main__':\n    main()"),
    ("main_guard", "def main():\n    return []\n\nfor line in main():\n    print(line)",
     '"""Doc."""\nimport sys\nLIMIT = 3\n\ndef main():\n    return []\n\nif __name__ == "__main__":\n    main()'),
    ("uses_comprehension", "out = []\nfor x in xs:\n    out.append(x)", "out = [x for x in xs]"),
    ("uses_walrus", "x = f()\nif x:\n    pass", "if (x := f()):\n    pass"),
    ("uses_parametrize", "def test_a():\n    assert 1", "import pytest\n\n@pytest.mark.parametrize('x', [1])\ndef test_a(x):\n    assert x"),
    ("uses_fixture", "def test_a():\n    assert 1", "import pytest\n\n@pytest.fixture\ndef cart():\n    return []"),
    ("max_test_functions:1", "def test_a():\n    pass\n\ndef test_b():\n    pass", "def test_a():\n    pass"),
])
def test_each_check_flags_the_bad_form_and_accepts_the_good_one(spec, bad, good):
    name = spec.partition(":")[0]
    assert rules(bad, spec) == [name] * len(rules(bad, spec)) and rules(bad, spec)
    assert rules(good, spec) == []


def test_every_registered_check_is_covered_above():
    covered = {"uses_with", "no_range_len", "uses_enumerate", "uses_zip", "no_nested_loops", "uses_yield",
               "no_list_comp_in_reducer", "no_constant_index", "uses_tuple_unpacking", "no_membership_test",
               "uses_dict_helpers", "no_len_compare", "no_str_concat_in_loop", "uses_join", "uses_fstring",
               "no_str_concat_format", "uses_sorted_key", "uses_any_all", "uses_try_except", "defines_exception",
               "max_nesting", "max_statements", "min_functions", "keyword_only", "uses_dataclass",
               "no_dunder_boilerplate", "uses_logging", "main_guard", "uses_walrus", "uses_parametrize",
               "uses_fixture", "max_test_functions", "uses_comprehension"}
    assert set(CHECKS) == covered


def test_walrus_is_capped_at_two():
    source = "if (a := f()):\n    pass\nif (b := g()):\n    pass\nif (c := h()):\n    pass"
    assert rules(source, "uses_walrus") == ["uses_walrus"]
