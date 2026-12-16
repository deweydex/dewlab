"""assets/pyodide-setup.js is the one place that names the Pyodide release and
holds the Python an interpreter runs as it starts. Before it, the same lines
were copied into the tutorial runtime, the Notebook's engine, the Worker and
the Notebook's HTML download, and nothing noticed when one copy changed and
the others did not. These tests are what notices now."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))
from builder.downloads import PYODIDE_CLASSIC  # noqa: E402
from builder.pyodide import SETUP_JS, pyodide_cdn, pyodide_version, tools_files  # noqa: E402

# The source files that start or describe a Pyodide: the pages' own scripts,
# the build and the tools beside it. assets/vendor/ is left out because its
# bundle is built from these, and so carries the setup module inside it.
# builder/solution_runner.py is left out too: it is the solutions checker's
# stand-in for a page, in ordinary Python with no Pyodide to run the setup
# in, so it puts the same names in place with two lines of its own.
SOURCES = sorted(
    [p for p in (REPO / "assets").glob("*.js") if p != SETUP_JS]
    + list((REPO / "compose").glob("*.js"))
    + [p for p in (REPO / "builder").glob("*.py") if p.name not in ("pyodide.py", "solution_runner.py")]
    + list((REPO / "dev").glob("*.py"))
)

# What only the setup module may contain: a release number written out, and
# the start of each piece of Python it holds.
ONLY_IN_SETUP = {
    "a Pyodide release": re.compile(r"pyodide/v\d|PYODIDE_VERSION = \"\d"),
    # As a line of Python: the Notebook's import hints name it in prose.
    "the network patch": re.compile(r"^\s+pyodide_http\.patch_all\(\)$", re.MULTILINE),
    "Jedi's helpers": re.compile(r"def _dewlab_(hover_doc|signature|complete)\b"),
    "the globals reset": re.compile(r"_page_globals\[\"__name__\"\] = \"__dewlab__\""),
    "the SQLite seed": re.compile(r"_page_globals\[\"db\"\] = sqlite3\.connect"),
}


def test_the_build_reads_the_python_files_the_pages_write():
    """TOOLS_FILES: the general tools first, since tutorial_tools imports
    them. A downloaded page carries each, and the Notebook's folder has
    each (builder/downloads.py)."""
    names = tools_files()
    assert names == ["dewlab_tools.py", "tutorial_tools.py"]
    for name in names:
        assert (REPO / "assets" / name).is_file(), name


def test_no_page_writes_one_tools_file_by_name():
    """Every page writes the tools from TOOLS_FILES. One that wrote a file
    by its name would write only that one, and `import tutorial_tools`
    would then fail on the file it left out."""
    by_name = re.compile(r"/home/pyodide/(dewlab|tutorial)_tools\.py")
    assert [str(p.relative_to(REPO)) for p in SOURCES if by_name.search(p.read_text())] == []


def test_the_build_reads_the_release_the_pages_load():
    text = SETUP_JS.read_text()
    version = pyodide_version()
    assert f'export const PYODIDE_VERSION = "{version}";' in text
    assert PYODIDE_CLASSIC == f'<script src="{pyodide_cdn()}pyodide.js"></script>'
    assert f"/v{version}/full/" in PYODIDE_CLASSIC


def test_a_setup_file_without_a_version_is_an_error_not_a_guess(tmp_path):
    broken = tmp_path / "pyodide-setup.js"
    broken.write_text('export const PYODIDE_VERSION = "latest";\n')
    with pytest.raises(ValueError, match="PYODIDE_VERSION"):
        pyodide_version(broken)


@pytest.mark.parametrize("what", sorted(ONLY_IN_SETUP))
def test_nothing_else_keeps_its_own_copy(what):
    pattern = ONLY_IN_SETUP[what]
    assert pattern.search(SETUP_JS.read_text()), f"assets/pyodide-setup.js no longer has {what}"
    copies = [str(p.relative_to(REPO)) for p in SOURCES if pattern.search(p.read_text(encoding="utf-8"))]
    assert copies == [], f"{what} is written out again in {copies}: import it from assets/pyodide-setup.js"


def test_the_ci_cache_of_pyodide_changes_with_the_release():
    """CI keeps the copy dev/fetch_pyodide.py downloads between runs. A key
    that left out the setup module would go on serving the old release
    after a new one is named there."""
    keys = []
    for workflow in (REPO / ".github" / "workflows").glob("*.yml"):
        keys += re.findall(r"key: pyodide-.*", workflow.read_text())
    assert keys
    for key in keys:
        assert "assets/pyodide-setup.js" in key and "dev/fetch_pyodide.py" in key, key



def _pins() -> tuple[str | None, dict[str, str]]:
    """The release requirements-dev.txt says its pins came from, and the
    pins themselves."""
    text = (REPO / "requirements-dev.txt").read_text()
    named = re.search(r"the versions Pyodide (\d+\.\d+\.\d+) ships", text)
    pins = dict(re.findall(r"^(numpy|pandas)==(\S+)$", text, re.MULTILINE))
    return (named.group(1) if named else None), pins


def test_the_pinned_libraries_name_the_release_pages_load():
    """numpy and pandas are pinned to what the browser's Pyodide ships, so
    CI checks solutions against the pandas a student runs. A new release in
    pyodide-setup.js fails here until the pins are read again from its
    pyodide-lock.json and requirements-dev.txt names it."""
    release, pins = _pins()
    assert release == pyodide_version(), (
        f"requirements-dev.txt pins numpy and pandas for Pyodide {release}, but "
        f"pages load {pyodide_version()}: read their versions from that "
        "release's pyodide-lock.json and update both"
    )
    assert set(pins) == {"numpy", "pandas"}


def test_the_pins_match_the_staged_pyodide():
    """Where the browser tests' Pyodide is staged (dev/fetch_pyodide.py),
    its own list says what it ships."""
    lock = REPO / "dev" / "pyodide" / "pyodide-lock.json"
    if not lock.is_file():
        pytest.skip("no Pyodide staged in dev/pyodide")
    import json  # noqa: PLC0415

    shipped = json.loads(lock.read_text())["packages"]
    for name, version in _pins()[1].items():
        assert shipped[name]["version"] == version, name
