"""dewlab's tutorial-facing runtime: the module a student's cell sees.

Everything general lives in dewlab_tools.py: running a cell, rendering what
it produced, `input()`, the widgets, `show`, `load_csv`, `run_query` and the
rest. This module adds what only a tutorial page asks for:

  * `holds()` and the run report (`run_cell_report()`): whether an author's
    `expect:` line is true yet, for staged hints and predictions;

  * `compare()`, the comparison view (#312), which shows what a reader's
    code gives beside what a solution gives, when they ask. It never says
    which is right. `check()`, which did, was retired in #314;

  * the toolkit (`_load_toolkit()`): earlier pages' functions, loaded into
    this page's namespace.

Nothing about this is assessment-shaped: no scoring, no submission, no record
kept anywhere, and no verdict.

It is also every name a cell, a saved notebook or a page has ever used from
tutorial_tools: dewlab_tools' public names are re-exported, and any other
name falls through to dewlab_tools as it stands now (`__getattr__()` below).
So `import tutorial_tools` and `from tutorial_tools import load_csv` keep
working, and `tutorial_tools._current` reads the cell running now rather
than a copy taken when this module was imported. To change a value in
dewlab_tools, change it there: setting it here is refused (`_Facade`
below), since it would only hide the real one.
"""

from __future__ import annotations

import asyncio
import io
import json
import sys
import types

import dewlab_tools
from dewlab_tools import *  # noqa: F403 - every cell's names, re-exported
# What the code below calls. None of these is ever rebound, so a name
# taken here stays the one dewlab_tools uses.
from dewlab_tools import _RecordingSink, _Stdin, _begin, _describe_error, _end, _page_globals

__all__ = list(dewlab_tools.__all__)


def __getattr__(name: str):
    """Any other name, from dewlab_tools as it stands now: its rebindable
    state (`_current`, `_data_index`, `_live_reader`) and everything a page
    calls through this module (`run_cell`, `_set_widget_value`,
    `_query_rows`, `describe_globals`)."""
    return getattr(dewlab_tools, name)


class _Facade(types.ModuleType):
    """Refuses to rebind, through this module, a name dewlab_tools owns.

    `tutorial_tools._data_index = {}` would not change what dewlab_tools
    reads: it would put a second `_data_index` here, and from then on this
    module would show that one while dewlab_tools went on using its own.
    Nothing would fail; the two would just disagree, quietly. A test that
    patched the wrong module once did exactly that. So the attempt fails at
    once, naming the module to set instead. Names this module defines for
    itself (`compare`, `holds`, `_report`) are set as usual."""

    def __setattr__(self, name: str, value) -> None:
        owned = vars(dewlab_tools)
        if name in owned and vars(self).get(name, owned[name]) is owned[name]:
            raise AttributeError(
                f"{name} belongs to dewlab_tools: set dewlab_tools.{name}, "
                f"not tutorial_tools.{name}"
            )
        super().__setattr__(name, value)


sys.modules[__name__].__class__ = _Facade


# What input() says inside compare() once a ```typed block runs out, or when
# there was none: the comparison runs both programs at once and cannot stop
# to let the reader type.
_NO_TYPING = "The comparison cannot wait for typing, so input() has nothing to read."


def holds(expression: str) -> bool:
    """Whether an author's `expect:` line is true of the page namespace right
    now. Anything that goes wrong evaluating it —
    a name not yet defined, a comparison that raises — is "not yet", not an
    error to show: the expression is the author's and the reader has never
    seen it."""
    try:
        return bool(eval(expression, _page_globals))  # noqa: S307 - the author's own expression
    except BaseException:  # noqa: BLE001
        return False


def _report(summary: dict, expect: str | None) -> dict:
    """What one run amounted to, for the page's attempt counters: the run's
    own summary (dewlab_tools._summary(): whether it raised and which
    error, whether a SQL query came back empty), and whether `expect:`
    holds. All plain values, so it can cross the Worker's postMessage
    boundary as JSON."""
    return {**summary, "reached": holds(expect) if expect else None}


async def run_cell_report(
    cell_id: str, output_target, code: str, expect: str | None = None, label: str | None = None,
) -> str:
    """run_cell(), plus a JSON report of what the run amounted to — see
    `_report()`. Every page calls this one, through
    assets/pyodide-engine.js; `run_cell()` itself keeps returning a plain
    boolean for the Notebook's HTML download (compose/notebook.js), which
    starts its own Pyodide and reads it that way. A string rather than a
    dict so the same value crosses both the main-thread call and the
    Worker's postMessage unchanged."""
    await dewlab_tools.run_cell(cell_id, output_target, code, label)
    # After the run rather than inside it: the expression is the author's,
    # and asks only what the namespace holds once the cell is done.
    return json.dumps(_report(dewlab_tools._last_run, expect))


# ---------------------------------------------------------------- comparing
#
# The comparison view (#312): what the reader's code gives for each of an
# author's inputs, beside what one solution gives. It never says which is
# right. It shows two values, and marks the rows where they differ.

# Long enough for a short list or a small table's first lines; a value
# longer than this is cut, and says so.
_SHOWN_LIMIT = 400


def _copy_namespace(namespace: dict) -> dict:
    """A copy of the page namespace that running code in cannot change the
    original through: every value deep-copied, with one memo shared across
    them, so two names for one list are still two names for one list in the
    copy. A value that cannot be copied (a module, an open database
    connection) is shared as it is, and so is every dunder name, which is
    Python's own bookkeeping rather than the reader's."""
    import copy  # noqa: PLC0415 - only a comparison needs it

    memo: dict = {}
    out: dict = {}
    for name, value in namespace.items():
        if name.startswith("__"):
            out[name] = value
            continue
        try:
            out[name] = copy.deepcopy(value, memo)
        except Exception:  # noqa: BLE001 - uncopyable values are shared instead
            out[name] = value
    return out


async def _run_code(code: str, namespace: dict, filename: str) -> None:
    """Run `code` in `namespace`, top-level `await` included: a solution may
    `await load_csv(...)` the way a cell does."""
    import ast  # noqa: PLC0415

    compiled = compile(code, filename, "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
    result = eval(compiled, namespace)  # noqa: S307 - the author's own solution
    if asyncio.iscoroutine(result):
        await result


async def _evaluate(expression: str, namespace: dict) -> dict:
    """One input's outcome: what it gave, or the error it raised."""
    import ast  # noqa: PLC0415

    try:
        compiled = compile(expression, "<input>", "eval",
                           flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
        value = eval(compiled, namespace)  # noqa: S307 - the author's own input
        if asyncio.iscoroutine(value):
            value = await value
    except BaseException as exc:  # noqa: BLE001 - an error is an outcome to show
        kind, message = _describe_error(exc)
        return {"error": kind, "message": message}
    return {"value": value}


def _shown(outcome: dict) -> dict:
    """An outcome as the page shows it: plain strings, safe to send across
    the Worker's postMessage boundary."""
    if "error" in outcome:
        text = outcome["error"] + (f": {outcome['message']}" if outcome["message"] else "")
        return {"error": text}
    if outcome.get("statement"):
        return {"shown": "no error"}
    try:
        text = repr(outcome["value"])
    except Exception:  # noqa: BLE001
        text = f"<a {type(outcome['value']).__name__} that cannot be shown>"
    if len(text) > _SHOWN_LIMIT:
        text = text[:_SHOWN_LIMIT] + " … (cut short)"
    return {"shown": text}


def _same(a, b) -> bool:
    """Whether two values should read as the same in the table.

    Close floats are the same: 0.1 + 0.2 and 0.3 differ only in a digit
    nobody asked about, and marking that row would be noise. True and 1 are
    not: they print differently, and a reader who wrote one meant it.
    Instances of two separately defined classes compare by their names and
    their attributes, since the reader's class and the solution's are
    never the same class object."""
    import numbers  # noqa: PLC0415

    if isinstance(a, bool) or isinstance(b, bool):
        return type(a) is type(b) and a == b
    if isinstance(a, numbers.Number) and isinstance(b, numbers.Number):
        try:
            import cmath  # noqa: PLC0415

            return cmath.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12)
        except TypeError:
            return a == b
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return (type(a) is type(b) and len(a) == len(b)
                and all(_same(x, y) for x, y in zip(a, b)))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_same(a[k], b[k]) for k in a)
    numpy = sys.modules.get("numpy")
    if numpy is not None and (isinstance(a, numpy.ndarray) or isinstance(b, numpy.ndarray)):
        try:
            return bool(numpy.shape(a) == numpy.shape(b)
                        and numpy.allclose(a, b, equal_nan=True))
        except Exception:  # noqa: BLE001 - not numbers; fall through
            pass
    pandas = sys.modules.get("pandas")
    if pandas is not None and isinstance(a, (pandas.DataFrame, pandas.Series)):
        try:
            return type(a) is type(b) and bool(a.equals(b))
        except Exception:  # noqa: BLE001
            return False
    if (type(a).__name__ == type(b).__name__ and type(a).__eq__ is object.__eq__
            and hasattr(a, "__dict__") and hasattr(b, "__dict__")):
        return _same(vars(a), vars(b))
    try:
        return bool(a == b)
    except Exception:  # noqa: BLE001 - an == that raises; compare what is shown
        return repr(a) == repr(b)


def _outcomes_same(yours: dict, theirs: dict) -> bool:
    if "error" in yours or "error" in theirs:
        return yours.get("error") == theirs.get("error")
    return _same(yours["value"], theirs["value"])


def _statements(code: str) -> list[str]:
    """A reader's test cell, one top-level statement at a time, as source."""
    import ast  # noqa: PLC0415

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return [code] if code.strip() else []
    return [ast.get_source_segment(code, node) or "" for node in tree.body]


async def _run_statement(statement: str, namespace: dict) -> dict:
    """One test statement's outcome. An expression gives its value; any
    other statement (an `assert`, an assignment) gives None when it runs
    without raising."""
    import ast  # noqa: PLC0415

    try:
        ast.parse(statement, mode="eval")
    except SyntaxError:
        try:
            await _run_code(statement, namespace, "<your test>")
        except BaseException as exc:  # noqa: BLE001
            kind, message = _describe_error(exc)
            return {"error": kind, "message": message}
        return {"value": None, "statement": True}
    return await _evaluate(statement, namespace)


async def compare(solution: str | None, inputs_json: str = "[]",
                  tests: str | None = None, typed_json: str | None = None) -> str:
    """What the reader's code gives for each input, beside what a solution
    gives, as JSON for the page to draw.

    Nothing here changes the reader's namespace. Their side runs in one copy
    of it, taken now, after their own cell; the solution runs in a second
    copy, so it sees the same data their code saw, and whatever it defines
    replaces theirs only in that copy. With no solution, only their side is
    filled in. `tests` is a cell of the reader's own tests: each statement
    runs against their code and against the solution before the author's
    inputs do. Printed output from either side is swallowed, and a figure
    either side draws is closed, so none of it lands in the next cell run.

    Nobody can type during a comparison. `typed_json` is the cell's
    ```typed block, a JSON list of lines: the solution, and each case on
    each side, read them from the first line again, as a program run with
    its input from a file would. Without one, `input()` raises.
    """
    import contextlib  # noqa: PLC0415

    inputs = json.loads(inputs_json or "[]")
    typed = json.loads(typed_json) if typed_json else None

    @contextlib.contextmanager
    def typing():
        saved = sys.stdin
        sys.stdin = _Stdin(typed, cannot_wait=_NO_TYPING)
        try:
            yield
        finally:
            sys.stdin = saved

    pyplot = sys.modules.get("matplotlib.pyplot")
    figures_before = set(pyplot.get_fignums()) if pyplot else set()
    swallowed = io.StringIO()
    result: dict = {"rows": [], "tests": [], "solutionError": None}
    with contextlib.redirect_stdout(swallowed), contextlib.redirect_stderr(swallowed):
        yours = _copy_namespace(_page_globals)
        theirs = None
        if solution is not None:
            theirs = _copy_namespace(_page_globals)
            try:
                with typing():
                    await _run_code(solution, theirs, "<a solution>")
            except BaseException as exc:  # noqa: BLE001
                kind, message = _describe_error(exc)
                result["solutionError"] = f"{kind}: {message}" if message else kind
                theirs = None

        async def row(source: str, run, label: str | None = None) -> dict:
            with typing():
                mine = await run(source, yours)
            entry = {"input": source, "label": label, "yours": _shown(mine)}
            if theirs is not None:
                with typing():
                    other = await run(source, theirs)
                entry["solution"] = _shown(other)
                entry["differ"] = not _outcomes_same(mine, other)
            return entry

        for statement in _statements(tests or ""):
            result["tests"].append(await row(statement, _run_statement))
        for case in inputs:
            result["rows"].append(await row(case["expr"], _evaluate, case.get("label")))
    if pyplot:
        for number in set(pyplot.get_fignums()) - figures_before:
            pyplot.close(number)
    return json.dumps(result)


def _run_toolkit_code(filename: str, code: str, namespace: dict) -> tuple[str, str] | None:
    """Run one piece of toolkit code into `namespace`, with everything it
    prints or shows collected and thrown away. None when it ran, or the
    error as `_describe_error()` gives it."""
    _begin(filename, _RecordingSink(), code)
    try:
        exec(compile(code, dewlab_tools._current.filename, "exec"), namespace)  # noqa: S102 - the page's own toolkit
        return None
    except BaseException as exc:  # noqa: BLE001 - a reader's broken version is expected
        return _describe_error(exc)
    finally:
        _end(None)


def _is_placeholder(statement) -> bool:
    """A statement that stands in for a body nobody has written yet: a
    docstring, `...`, `pass`, or `raise NotImplementedError`."""
    import ast  # noqa: PLC0415 - only the toolkit needs it

    if isinstance(statement, ast.Pass):
        return True
    if isinstance(statement, ast.Expr) and isinstance(statement.value, ast.Constant):
        return isinstance(statement.value.value, str) or statement.value.value is Ellipsis
    if isinstance(statement, ast.Raise) and statement.exc is not None:
        raised = statement.exc.func if isinstance(statement.exc, ast.Call) else statement.exc
        return isinstance(raised, ast.Name) and raised.id == "NotImplementedError"
    return False


def _functions_in(code: str) -> dict[str, bool]:
    """The functions `code` defines at its top level, each with whether its
    body is written (anything beyond `_is_placeholder()` statements). Empty
    for code that does not parse: running it will say why."""
    import ast  # noqa: PLC0415

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return {}
    return {
        node.name: not all(_is_placeholder(statement) for statement in node.body)
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }


def _imported_names(code: str) -> set[str]:
    """The names `code`'s top-level `import` and `from ... import` lines
    bind. Empty for code that does not parse."""
    import ast  # noqa: PLC0415

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return set()
    names = set()
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                names.add(alias.asname or alias.name.split(".")[0])
    return names


def _load_toolkit(entries_json: str) -> str:
    """Load the toolkit earlier pages built into this page's namespace.

    `entries_json` is a JSON list, in course order, of `{tutorial, cell,
    reference, mine}`: `mine` is the reader's own saved code for that
    cell, or null to use the reference (with `unsaved` true when that is
    because the reader has nothing saved). Output is discarded.

    Each entry runs in a namespace of its own, like a module: a copy of
    the page's namespace as it stands, so it sees the seeded tools and
    every earlier entry. Only what it defines comes back to the page:
    every public name it bound, except the names its own `import` lines
    bound (`_imported_names()`) and modules. So an entry's
    `from itertools import product` stays inside it, and a later entry
    or a page cell that makes its own `product` cannot break the
    functions that relied on the first one: their globals are their own
    entry's namespace.

    The fallback is per function. The reader's code runs; then every
    function the reference defines is taken from the reference where the
    reader's code does not define it, or defines it with an unwritten body
    (a stub: `_is_placeholder()`), read from the reader's source before it
    runs. Those reference functions come from running the reference in a
    namespace of their own, so they call the reference's own helpers. If
    the reader's code raises, everything it did is undone and the whole
    reference runs in its place.

    Returns JSON `{names, entries}`: `names` is every new function or
    class the toolkit defined, in order. Each entry says which code ran
    (`used`: "mine" or "reference"), whether the reader's raised
    (`fell_back`), which functions came from the reference and why
    (`from_reference`: `[{name, why}]`, why being "unwritten" or
    "raised"), what the reference raised if it did (`error`), and the
    names the entry defined. A name counts when it is callable and was
    made here, not imported: its `__module__` is this namespace's own
    `__name__`.
    """
    entries = json.loads(entries_json)
    home = _page_globals.get("__name__")
    all_names: list[str] = []
    report = []
    for entry in entries:
        before = dict(_page_globals)
        space = dict(before)
        label = f"toolkit {entry.get('tutorial', '')} {entry.get('cell', '')}".strip()
        reference = entry.get("reference") or ""
        reference_functions = list(_functions_in(reference))
        mine = entry.get("mine")
        used, fell_back, error = "reference", False, None
        from_reference: list[dict] = []
        imported: set[str] = set()

        if mine is not None:
            written = _functions_in(mine)
            if _run_toolkit_code(label, mine, space) is None:
                used = "mine"
                imported = _imported_names(mine)
                missing = [
                    name for name in reference_functions
                    if not written.get(name, name in space
                                       and space[name] is not before.get(name))
                ]
                if missing:
                    scratch = dict(before)
                    error = _run_toolkit_code(label, reference, scratch)
                    for name in missing:
                        if name in scratch:
                            space[name] = scratch[name]
                            from_reference.append({"name": name, "why": "unwritten"})
            else:
                fell_back = True
                space = dict(before)

        if used == "reference":
            error = _run_toolkit_code(label, reference, space)
            imported = _imported_names(reference)
            if fell_back or entry.get("unsaved"):
                why = "raised" if fell_back else "unwritten"
                from_reference = [{"name": name, "why": why} for name in reference_functions]

        names = []
        for name, value in space.items():
            if (name.startswith("_") or name in imported or isinstance(value, types.ModuleType)
                    or before.get(name) is value):
                continue
            _page_globals[name] = value
            if callable(value) and getattr(value, "__module__", None) == home:
                names.append(name)
        for name in names:
            if name not in all_names:
                all_names.append(name)
        report.append({
            "tutorial": entry.get("tutorial"),
            "cell": entry.get("cell"),
            "used": used,
            "fell_back": fell_back,
            "from_reference": from_reference,
            "error": list(error) if error else None,
            "names": names,
        })
    return json.dumps({"names": all_names, "entries": report})
