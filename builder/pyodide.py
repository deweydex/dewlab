"""Which Pyodide the pages run, and which Python files they write beside a
page's cells, read from the one file that says so.

assets/pyodide-setup.js holds PYODIDE_VERSION for every page that runs
Python. The build needs it too, for the <script> tag of a downloaded page,
and so does dev/fetch_pyodide.py, for the copy the browser tests and the
downloaded Notebook use. Both read it from there through this module, so a
new release is a change to that one line. The same goes for TOOLS_FILES,
which a downloaded page carries inside it (tools_files()).

This module imports nothing else from the builder: dev/fetch_pyodide.py
runs in CI before anything else is installed.
"""

from __future__ import annotations

import re
from pathlib import Path

SETUP_JS = Path(__file__).resolve().parent.parent / "assets" / "pyodide-setup.js"

VERSION_RE = re.compile(r'^export const PYODIDE_VERSION = "(\d+\.\d+\.\d+)";$', re.MULTILINE)


def pyodide_version(path: Path = SETUP_JS) -> str:
    """The release named in `path`, such as "0.29.5"."""
    match = VERSION_RE.search(path.read_text(encoding="utf-8"))
    if match is None:
        raise ValueError(
            f'{path} has no line like: export const PYODIDE_VERSION = "0.29.5";'
        )
    return match.group(1)


TOOLS_RE = re.compile(r"^export const TOOLS_FILES = \[([^\]]*)\];$", re.MULTILINE)


def tools_files(path: Path = SETUP_JS) -> list[str]:
    """The Python files every page writes beside its cells, in the order
    they are written, such as ["dewlab_tools.py", "tutorial_tools.py"]:
    each is in assets/ under that name."""
    match = TOOLS_RE.search(path.read_text(encoding="utf-8"))
    if match is None:
        raise ValueError(f'{path} has no line like: export const TOOLS_FILES = ["a.py"];')
    return re.findall(r'"([^"]+)"', match.group(1))


def pyodide_cdn(version: str | None = None) -> str:
    """The CDN folder of a release, ending in a slash, as PYODIDE_CDN is."""
    return f"https://cdn.jsdelivr.net/pyodide/v{version or pyodide_version()}/full/"


# What the release in PYODIDE_VERSION ships of the libraries that
# requirements-dev.txt pins, read from that release's pyodide-lock.json
# (dev/fetch_pyodide.py downloads it into dev/pyodide/). CI checks every
# tutorial's solutions against the pinned versions, so they must be the ones
# a student's browser runs. tests/test_pyodide_source.py holds the release,
# this record and the pins to each other, so a new release, or a bump of one
# pin on its own (dependabot's, say), fails there rather than passing quietly.
SHIPPED_FOR = "0.29.5"
SHIPPED = {"numpy": "2.2.5", "pandas": "2.3.3"}
