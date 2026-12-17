/* What every page that runs Python agrees on: which Pyodide it runs, where
 * that comes from, the Python an interpreter runs as it starts, and how a
 * cell's imports are loaded before it runs.
 *
 * Imported by the engine every page starts Python through
 * (pyodide-engine.js), the Worker it starts (pyodide-worker.js), the
 * tutorial runtime (tutorial-runtime.js), for the release it names, and
 * the Notebook itself (compose/notebook.js), whose HTML download starts its
 * own Pyodide. It also names the Python files every one of them writes
 * beside a page's cells (TOOLS_FILES). build.py and dev/fetch_pyodide.py
 * read PYODIDE_VERSION out of this file (builder/pyodide.py), so a new
 * release is one change here. The Python version in CI's glossary-python
 * job still follows it by hand: ARCHITECTURE.md's rules table says so. */

export const PYODIDE_VERSION = "0.29.5";

/* The CDN's copy of that release. A page points somewhere else by setting
 * window.DEWLAB_PYODIDE_BASE before its own script runs: the downloaded
 * Notebook does, to the copy inside its folder, and so do the browser
 * tests, to the one dev/fetch_pyodide.py puts in dev/pyodide/. */
export const PYODIDE_CDN = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/`;

/* Where to load Pyodide from, as an absolute address. A relative
 * DEWLAB_PYODIDE_BASE is read against `baseURI`, the page's own address:
 * a Worker cannot see the page, so the page works this out and sends it. */
export function pyodideBase(baseURI) {
  return new URL(globalThis.DEWLAB_PYODIDE_BASE || PYODIDE_CDN, baseURI).href;
}

/* The Python a page writes beside its cells before it imports
 * tutorial_tools: dewlab_tools.py, the general tools, and tutorial_tools.py,
 * which adds what only a tutorial page asks for and is the module a cell
 * imports. build.py reads this list too (builder/pyodide.py), for a
 * downloaded page, which carries both files inside it. */
export const TOOLS_FILES = ["dewlab_tools.py", "tutorial_tools.py"];

/* Fetches each of TOOLS_FILES from urlFor(name), all at once, as
 * {name: text}: what writeTools() takes. */
export async function fetchTools(urlFor) {
  const texts = await Promise.all(TOOLS_FILES.map(async (name) => {
    const response = await fetch(urlFor(name));
    if (!response.ok) throw new Error(`${name}: HTTP ${response.status}`);
    return response.text();
  }));
  return Object.fromEntries(TOOLS_FILES.map((name, i) => [name, texts[i]]));
}

/* Writes the tools where `import tutorial_tools` finds them: Pyodide's
 * home folder, which is on its import path. */
export function writeTools(pyodide, sources) {
  for (const name of TOOLS_FILES) {
    pyodide.FS.writeFile(`/home/pyodide/${name}`, sources[name], { encoding: "utf8" });
  }
}

/* Lets urllib, requests and pandas' read_csv() fetch an https:// address.
 * Python's own sockets do not exist in a browser, so without pyodide_http
 * they fail with "unknown url type: https"; with it, they ask the browser
 * to fetch instead. A page loads the pyodide-http package and runs this
 * forgivingly: a Pyodide without the package still has to start. */
export const NETWORK_PATCH_SOURCE = `
try:
    import pyodide_http
    pyodide_http.patch_all()
except Exception:
    pass
`;

/* The editor's help from Jedi: what a name is when the pointer rests on it
 * (_dewlab_hover_doc), the arguments a call takes (_dewlab_signature), and
 * the names that could come next (_dewlab_complete). Run once Jedi and
 * parso are loaded, after the first Run is already possible. */
export const JEDI_HELPER_SOURCE = `
import jedi

def _dewlab_hover_doc(source, line, col):
    try:
        for d in jedi.Script(source).help(line, col):
            doc = d.docstring()
            if doc:
                return doc
    except Exception:
        pass
    return None

def _dewlab_signature(source, line, col):
    try:
        sigs = jedi.Script(source).get_signatures(line, col)
        if sigs:
            return sigs[0].to_string()
    except Exception:
        pass
    return None

import json as _dewlab_json
import re as _dewlab_re

def _dewlab_complete(source, line, col):
    """Jedi's completions at (line, col), as JSON [[name, type], ...].

    An Interpreter, not a Script: it reads the page's live namespace as
    well as the text, so after a cell has run, a name bound there
    completes its own attributes (a DataFrame's columns and methods, not
    just a guess from source). Private and dunder names wait until the
    reader types an underscore, and file paths inside strings are left
    out: neither is what a beginner reaching for a name wants first.
    """
    try:
        import tutorial_tools
        typed = _dewlab_re.search(r"\\w*$", source.split(chr(10))[line - 1][:col]).group()
        found = jedi.Interpreter(source, [tutorial_tools._page_globals]).complete(line, col)
        names = []
        for completion in found:
            if completion.type == "path":
                continue
            if completion.name.startswith("_") and not typed.startswith("_"):
                continue
            names.append([completion.name, completion.type])
            if len(names) == 100:
                break
        return _dewlab_json.dumps(names)
    except Exception:
        return None
`;

/* Puts tutorial_tools' own names (show, load_csv and the rest) into the
 * namespace every cell runs in, at the start and again after each reset,
 * and names that namespace's module "__dewlab__". */
export const RESEED_GLOBALS_SOURCE = `
import tutorial_tools
tutorial_tools._page_globals.update({
    name: getattr(tutorial_tools, name)
    for name in tutorial_tools.__all__
})
tutorial_tools._page_globals["__name__"] = "__dewlab__"
`;

/* A new, empty SQLite database called `db`, closing the one before it. The
 * Notebook always has one; a tutorial page has one only when it has a sql
 * cell (its manifest's needsSqlite). Run after RESEED_GLOBALS_SOURCE. */
export const SEED_SQL_DB_SOURCE = `
import sqlite3
_dewlab_previous_db = tutorial_tools._page_globals.get("db")
if _dewlab_previous_db is not None:
    _dewlab_previous_db.close()
tutorial_tools._page_globals["db"] = sqlite3.connect(":memory:")
`;

/* Loads the libraries a piece of code imports, before it runs. A page
 * starts with a few packages (numpy, pandas and matplotlib on a tutorial
 * page); without this, the rest of what Pyodide ships, scipy, sympy,
 * statsmodels and scikit-learn among them, fails with "No module named".
 * Pyodide reads the imports without running the code and fetches any
 * library on its own list that is not loaded yet. Code that imports nothing
 * new costs one parse, and code that does not parse loads nothing: its
 * SyntaxError comes from the run. A library that cannot be fetched (offline,
 * or a copy of Pyodide without it) is left for the import to report, so the
 * reader sees Python's error, not this one's.
 *
 * `sources` is one piece of code or a list of them, each read on its own so
 * that a slip in one does not hide the imports of another. `onStatus` shows
 * "Loading scipy…" while a download runs and clears it after. A library
 * that only a reader's own module imports, not the cell itself, is not seen
 * here. */
export async function loadImportedPackages(pyodide, sources, onStatus = () => {}) {
  for (const code of [].concat(sources)) {
    if (typeof code !== "string" || !code.trim()) continue;
    let shown = false;
    try {
      await pyodide.loadPackagesFromImports(code, {
        messageCallback: (message) => {
          if (message.startsWith("Loading ")) {
            onStatus(`${message}…`);
            shown = true;
          } else if (message.startsWith("Failed to load")) {
            console.warn(`dewlab: ${message}`);
          }
        },
        errorCallback: (message) => console.warn(`dewlab: ${message}`),
      });
    } catch (err) {
      console.warn("dewlab: could not load what this code imports", err);
    } finally {
      if (shown) onStatus("");
    }
  }
}
