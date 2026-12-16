"""Which Pyodide the pages run, read from the one file that says so.

assets/pyodide-setup.js holds PYODIDE_VERSION for every page that runs
Python. The build needs it too, for the <script> tag of a downloaded page,
and so does dev/fetch_pyodide.py, for the copy the browser tests and the
downloaded Notebook use. Both read it from there through this module, so a
new release is a change to that one line.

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


def pyodide_cdn(version: str | None = None) -> str:
    """The CDN folder of a release, ending in a slash, as PYODIDE_CDN is."""
    return f"https://cdn.jsdelivr.net/pyodide/v{version or pyodide_version()}/full/"
