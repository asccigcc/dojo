"""AST checks for best-practice lessons, for practices ruff has no rule for.

Each check takes the parsed module (and an optional integer argument written
as "name:N" in the lesson's rules) and returns a list of (line, message)
violations. They only parse the learner's code; nothing here executes it.
"""

import ast
from collections.abc import Callable, Iterator

Violation = tuple[int, str]
LOOPS = (ast.For, ast.AsyncFor, ast.While)
BLOCKS = (ast.If, ast.For, ast.AsyncFor, ast.While, ast.With, ast.AsyncWith, ast.Try, ast.Match)
REDUCERS = {"sum", "min", "max", "any", "all", "sorted", "set", "tuple", "frozenset", "join"}
CHECKS: dict[str, Callable[..., list[Violation]]] = {}


def check(name: str):
    def register(function):
        CHECKS[name] = function
        return function
    return register


def run_checks(tree: ast.Module, specs: list[str]) -> list[dict]:
    """Runs "name" / "name:N" specs; returns violation dicts keyed by the spec name."""
    found = []
    for spec in specs:
        name, _, argument = spec.partition(":")
        args = (int(argument),) if argument else ()
        for line, message in CHECKS[name](tree, *args):
            found.append({"rule": name, "line": line, "message": message})
    return found


def calls(tree: ast.AST) -> Iterator[ast.Call]:
    return (node for node in ast.walk(tree) if isinstance(node, ast.Call))


def call_name(node: ast.Call) -> str | None:
    function = node.func
    if isinstance(function, ast.Name):
        return function.id
    if isinstance(function, ast.Attribute):
        return function.attr
    return None


def functions(tree: ast.AST) -> list[ast.FunctionDef | ast.AsyncFunctionDef]:
    return [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]


def decorator_names(node) -> set[str]:
    names = set()
    for decorator in node.decorator_list:
        target = decorator.func if isinstance(decorator, ast.Call) else decorator
        names.add(ast.unparse(target))
    return names


def missing(tree: ast.AST, predicate, message: str) -> list[Violation]:
    return [] if any(predicate(node) for node in ast.walk(tree)) else [(1, message)]


def inside_loops(tree: ast.AST) -> Iterator[ast.AST]:
    """Yields every node nested inside a loop body."""
    for loop in (n for n in ast.walk(tree) if isinstance(n, LOOPS)):
        for statement in loop.body + loop.orelse:
            yield from ast.walk(statement)


# --- loops and iteration -------------------------------------------------

@check("uses_enumerate")
def uses_enumerate(tree):
    return missing(tree, lambda n: isinstance(n, ast.Call) and call_name(n) == "enumerate",
                   "no enumerate() call found")


@check("uses_zip")
def uses_zip(tree):
    return missing(tree, lambda n: isinstance(n, ast.Call) and call_name(n) == "zip", "no zip() call found")


@check("no_range_len")
def no_range_len(tree):
    return [(n.lineno, "range(len(...)) index loop") for n in calls(tree)
            if call_name(n) == "range" and n.args and isinstance(n.args[0], ast.Call)
            and call_name(n.args[0]) == "len"]


@check("no_nested_loops")
def no_nested_loops(tree):
    return [(n.lineno, "a loop nested inside another loop") for n in inside_loops(tree) if isinstance(n, LOOPS)]


@check("uses_comprehension")
def uses_comprehension(tree):
    kinds = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
    return missing(tree, lambda n: isinstance(n, kinds), "no comprehension found")


@check("uses_yield")
def uses_yield(tree):
    return missing(tree, lambda n: isinstance(n, (ast.Yield, ast.YieldFrom)), "no generator function (yield) found")


@check("no_list_comp_in_reducer")
def no_list_comp_in_reducer(tree):
    return [(n.lineno, f"a list comprehension passed to {call_name(n)}()") for n in calls(tree)
            if call_name(n) in REDUCERS and len(n.args) == 1 and isinstance(n.args[0], ast.ListComp)]


@check("uses_any_all")
def uses_any_all(tree):
    return missing(tree, lambda n: isinstance(n, ast.Call) and call_name(n) in ("any", "all"),
                   "no any() or all() call found")


# --- data access ----------------------------------------------------------

@check("no_constant_index")
def no_constant_index(tree):
    return [(n.lineno, "indexing with a constant position like x[0]") for n in ast.walk(tree)
            if isinstance(n, ast.Subscript) and isinstance(n.ctx, ast.Load)
            and isinstance(n.slice, ast.Constant) and type(n.slice.value) is int]


@check("uses_tuple_unpacking")
def uses_tuple_unpacking(tree):
    def unpacks(node):
        targets = node.targets if isinstance(node, ast.Assign) else [getattr(node, "target", None)]
        return isinstance(node, (ast.Assign, ast.For, ast.comprehension)) and \
            any(isinstance(t, (ast.Tuple, ast.List)) for t in targets)
    return missing(tree, unpacks, "no tuple unpacking (a, b = ...) found")


@check("no_membership_test")
def no_membership_test(tree):
    tests = [n.test for n in ast.walk(tree) if isinstance(n, (ast.If, ast.IfExp))]
    return [(c.lineno, "an `in` check before reading a key") for test in tests for c in ast.walk(test)
            if isinstance(c, ast.Compare) and any(isinstance(op, (ast.In, ast.NotIn)) for op in c.ops)]


@check("uses_dict_helpers")
def uses_dict_helpers(tree):
    helpers = {"get", "setdefault", "defaultdict", "Counter"}
    return missing(tree, lambda n: isinstance(n, ast.Call) and call_name(n) in helpers,
                   "no dict.get / setdefault / defaultdict / Counter found")


@check("no_len_compare")
def no_len_compare(tree):
    return [(n.lineno, "comparing len(...) with 0") for n in ast.walk(tree)
            if isinstance(n, ast.Compare) and isinstance(n.left, ast.Call) and call_name(n.left) == "len"
            and any(isinstance(c, ast.Constant) and c.value == 0 for c in n.comparators)]


# --- strings ----------------------------------------------------------------

@check("no_str_concat_in_loop")
def no_str_concat_in_loop(tree):
    text_names = {t.id for n in ast.walk(tree) if isinstance(n, ast.Assign)
                  and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str)
                  for t in n.targets if isinstance(t, ast.Name)}
    return [(n.lineno, f"`{n.target.id} +=` builds a string inside a loop") for n in inside_loops(tree)
            if isinstance(n, ast.AugAssign) and isinstance(n.op, ast.Add)
            and isinstance(n.target, ast.Name) and n.target.id in text_names]


@check("uses_join")
def uses_join(tree):
    return missing(tree, lambda n: isinstance(n, ast.Call) and call_name(n) == "join", "no str.join() found")


@check("uses_fstring")
def uses_fstring(tree):
    return missing(tree, lambda n: isinstance(n, ast.JoinedStr), "no f-string found")


@check("no_str_concat_format")
def no_str_concat_format(tree):
    def stringy(node):
        is_text = isinstance(node, ast.Constant) and isinstance(node.value, str)
        return is_text or (isinstance(node, ast.Call) and call_name(node) == "str")
    return [(n.lineno, "building text with + and str()") for n in ast.walk(tree)
            if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Add) and (stringy(n.left) or stringy(n.right))]


@check("uses_sorted_key")
def uses_sorted_key(tree):
    return missing(tree, lambda n: isinstance(n, ast.Call) and call_name(n) in ("sorted", "sort")
                   and any(k.arg == "key" for k in n.keywords), "no sorted(..., key=...) found")


# --- errors and resources -------------------------------------------------

@check("uses_with")
def uses_with(tree):
    managed = {id(item.context_expr) for n in ast.walk(tree) if isinstance(n, (ast.With, ast.AsyncWith))
               for item in n.items}
    opens = [n for n in calls(tree) if call_name(n) == "open"]
    unmanaged = [(n.lineno, "open() outside a `with` statement") for n in opens if id(n) not in managed]
    return unmanaged or missing(tree, lambda n: isinstance(n, ast.With), "no `with` statement found")


@check("uses_try_except")
def uses_try_except(tree):
    return missing(tree, lambda n: isinstance(n, ast.Try) and n.handlers, "no try/except found")


@check("defines_exception")
def defines_exception(tree):
    classes = {n.name for n in ast.walk(tree) if isinstance(n, ast.ClassDef)
               and any(ast.unparse(base).endswith(("Error", "Exception")) for base in n.bases)}
    raised = {call_name(n.exc) for n in ast.walk(tree)
              if isinstance(n, ast.Raise) and isinstance(n.exc, ast.Call)}
    if not classes:
        return [(1, "no exception class (class ...Error(Exception)) defined")]
    return [] if classes & raised else [(1, "your exception class is never raised")]


# --- functions and design -------------------------------------------------

@check("max_nesting")
def max_nesting(tree, limit=2):
    def depth(node, level=0):
        deepest = level
        for child in ast.iter_child_nodes(node):
            deepest = max(deepest, depth(child, level + isinstance(child, BLOCKS)))
        return deepest
    return [(f.lineno, f"`{f.name}` nests blocks {depth(f)} deep (aim for {limit} or less)")
            for f in functions(tree) if depth(f) > limit]


@check("max_statements")
def max_statements(tree, limit=8):
    def count(function):
        return sum(isinstance(n, ast.stmt) for n in ast.walk(function)) - 1
    return [(f.lineno, f"`{f.name}` has {count(f)} statements (aim for {limit} or less)")
            for f in functions(tree) if count(f) > limit]


@check("min_functions")
def min_functions(tree, limit=3):
    found = len(functions(tree))
    return [] if found >= limit else [(1, f"only {found} function(s); split the work into at least {limit}")]


@check("keyword_only")
def keyword_only(tree):
    def bool_default(node):
        return isinstance(node, ast.Constant) and isinstance(node.value, bool)
    found = []
    for function in functions(tree):
        positional = function.args.posonlyargs + function.args.args
        defaults = function.args.defaults
        for arg, default in zip(positional[len(positional) - len(defaults):], defaults):
            if bool_default(default):
                found.append((function.lineno, f"`{arg.arg}` is a positional flag; make it keyword-only"))
    return found or missing(tree, lambda n: isinstance(n, ast.arguments) and n.kwonlyargs,
                            "no keyword-only parameters (after `*`) found")


@check("uses_dataclass")
def uses_dataclass(tree):
    return missing(tree, lambda n: isinstance(n, ast.ClassDef)
                   and any(name.split(".")[-1] == "dataclass" for name in decorator_names(n)),
                   "no @dataclass class found")


@check("no_dunder_boilerplate")
def no_dunder_boilerplate(tree):
    boilerplate = {"__init__", "__repr__", "__eq__"}
    return [(f.lineno, f"hand-written `{f.name}`") for f in functions(tree) if f.name in boilerplate]


@check("uses_logging")
def uses_logging(tree):
    return missing(tree, lambda n: isinstance(n, ast.Call) and call_name(n) == "getLogger",
                   "no logging.getLogger(...) found")


DEFINITIONS = (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef,
               ast.Assign, ast.AnnAssign)


@check("main_guard")
def main_guard(tree):
    def is_guard(node):
        return isinstance(node, ast.If) and "__name__" in ast.unparse(node.test) and "__main__" in ast.unparse(node.test)

    def is_docstring(node):
        return isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str)
    loose = [(n.lineno, "code that runs on import") for n in tree.body
             if not (isinstance(n, DEFINITIONS) or is_guard(n) or is_docstring(n))]
    return loose or missing(tree, is_guard, 'no `if __name__ == "__main__":` block found')


@check("uses_walrus")
def uses_walrus(tree):
    count = sum(isinstance(n, ast.NamedExpr) for n in ast.walk(tree))
    if count == 0:
        return [(1, "no := assignment expression found")]
    return [(1, f"{count} := expressions; use it sparingly (1 or 2)")] if count > 2 else []


# --- tests --------------------------------------------------------------------

@check("uses_parametrize")
def uses_parametrize(tree):
    return missing(tree, lambda n: isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
                   and any(name.endswith("mark.parametrize") for name in decorator_names(n)),
                   "no @pytest.mark.parametrize found")


@check("uses_fixture")
def uses_fixture(tree):
    return missing(tree, lambda n: isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
                   and any(name.endswith("fixture") for name in decorator_names(n)), "no @pytest.fixture found")


@check("max_test_functions")
def max_test_functions(tree, limit=2):
    tests = [f for f in functions(tree) if f.name.startswith("test_")]
    return [] if len(tests) <= limit else [(tests[limit].lineno, f"{len(tests)} near-duplicate tests (aim for {limit} or less)")]
