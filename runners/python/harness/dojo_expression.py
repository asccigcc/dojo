"""Warm-up checker. Runs prelude.py (shared data) and then answer.py in one
namespace, takes the value of the answer's last expression, and compares it
with expected.py: `==` plus the same numeric types (so 3 and 3.0 differ, and
True is not 1), because those distinctions are what the gotcha reps teach.

expected.py is evaluated against its own fresh copy of the prelude, so an
answer that mutates the shared data cannot change the expected value.
"""

import ast
import builtins
import collections
import dataclasses
import json
import math
import os

RESULT_PATH = os.environ.pop("DOJO_RESULT_PATH")
INSPECT_LIMIT = 2_000
COUNTS = {"runs": 1, "assertions": 1, "failures": 0, "errors": 0, "skips": 0}
NUMBERS = (bool, int, float, complex)
EXPECTED_HELPERS = {"collections": collections, "dataclasses": dataclasses, "math": math,
                    "Counter": collections.Counter, "defaultdict": collections.defaultdict,
                    "deque": collections.deque, "OrderedDict": collections.OrderedDict}


def read(name: str) -> str:
    if not os.path.exists(name):
        return ""
    with open(name) as handle:
        return handle.read()


def fresh_namespace() -> dict:
    namespace = {"__name__": "__main__", "__builtins__": builtins}
    exec(compile(read("prelude.py"), "prelude.py", "exec"), namespace)
    return namespace


def value_of(source: str, namespace: dict):
    """Executes the source; returns its last expression's value (None if it ends in a statement)."""
    tree = ast.parse(source, "answer.py")
    last = tree.body.pop() if tree.body and isinstance(tree.body[-1], ast.Expr) else None
    exec(compile(tree, "answer.py", "exec"), namespace)
    return eval(compile(ast.Expression(last.value), "answer.py", "eval"), namespace) if last else None


def same(expected, actual) -> bool:
    if isinstance(expected, NUMBERS) or isinstance(actual, NUMBERS):
        return type(expected) is type(actual) and expected == actual
    if isinstance(expected, (list, tuple)) and isinstance(actual, (list, tuple)):
        return type(expected) is type(actual) and len(expected) == len(actual) and \
            all(same(e, a) for e, a in zip(expected, actual))
    if isinstance(expected, dict) and isinstance(actual, dict):
        return expected.keys() == actual.keys() and all(same(expected[k], actual[k]) for k in expected)
    return expected == actual


def show(value) -> str:
    try:
        return repr(value)[:INSPECT_LIMIT]
    except Exception:  # noqa: BLE001 - a broken __repr__ must not crash the harness
        return "<unrepresentable>"


def write(verdict: dict) -> None:
    with open(RESULT_PATH, "w") as handle:
        json.dump(verdict, handle)


def main() -> None:
    try:
        expected = eval(read("expected.py"), {**fresh_namespace(), **EXPECTED_HELPERS})
        actual = value_of(read("answer.py"), fresh_namespace())
        passed = same(expected, actual)
    except BaseException as error:  # noqa: BLE001 - SyntaxError and SystemExit must be reported
        location = next((f"answer.py:{tb.lineno}" for tb in _frames(error) if tb.filename == "answer.py"), None)
        failure = {"name": "answer", "kind": "error", "message": f"{type(error).__name__}: {error}"[:INSPECT_LIMIT],
                   "location": location}
        return write({"error": True, "tests": {**COUNTS, "assertions": 0, "errors": 1}, "failures": [failure]})
    if passed:
        return write({"tests": COUNTS, "failures": [], "actual": show(actual)})
    message = f"Expected: {show(expected)}\n  Actual: {show(actual)}"
    write({"tests": {**COUNTS, "failures": 1}, "failures": [{"name": "answer", "kind": "failure", "message": message}]})


def _frames(error):
    import traceback
    if isinstance(error, SyntaxError) and error.filename == "answer.py":
        return [traceback.FrameSummary("answer.py", error.lineno or 0, "<module>")]
    return traceback.extract_tb(error.__traceback__)


main()
