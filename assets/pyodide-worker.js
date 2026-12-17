/* The inside of the Web Worker that Python runs in, for tutorial pages
 * and the Notebook alike: pyodide-engine.js starts it and talks to it for
 * both (tutorial-runtime.js and compose/notebook.js). A Worker
 * cannot touch the page, so everything arrives as a message naming what is
 * wanted ("run-cell", "hover-doc", "fs-write") and leaves as a message with
 * the answer. Two things cross without a message, as shared memory: the
 * interrupt buffer Stop writes to, and the buffer input() waits on
 * (input-wait.js). */

import { importPathSource, importedModuleTimesSource, reloadModulesSource, workingDirectorySource } from "./module-watch.js";
import { waitForLine } from "./input-wait.js";
import {
  NETWORK_PATCH_SOURCE, JEDI_HELPER_SOURCE, RESEED_GLOBALS_SOURCE, SEED_SQL_DB_SOURCE,
  fetchTools, writeTools,
  loadImportedPackages,
} from "./pyodide-setup.js";

let pyodide = null; // the Pyodide interpreter, once boot() finishes
let tools = null; // the imported tutorial_tools Python module, which re-exports dewlab_tools
let inspectModule = null; // Python's `inspect` module, for hover docs
let builtinsModule = null; // Python's `builtins` module, for e.g. `len`

let jediHoverFn = null; // the _dewlab_hover_doc Python function, defined below
let jediSignatureFn = null; // the _dewlab_signature Python function, defined below
let jediCompleteFn = null; // the _dewlab_complete Python function, defined below

/* A tiny wrapper around the Worker's own global postMessage() — just
 * gives the rest of this file one consistent name to call. */
function post(message) {
  postMessage(message);
}

function lookupLiveName(name) {
  if (!tools || !/^[A-Za-z_]\w*$/.test(name)) return undefined;
  try {
    const local = tools._page_globals.get(name);
    if (local !== undefined) return local;
  } catch {
    /* fall through to builtins */
  }
  if (!builtinsModule) return undefined;
  try {
    return builtinsModule[name];
  } catch {
    return undefined;
  }
}

function docFor(name) {
  if (!tools || !inspectModule) return null;
  const obj = lookupLiveName(name);
  if (obj === undefined || obj === null) return null;
  try {
    return inspectModule.getdoc(obj) || null;
  } catch {
    return null;
  } finally {
    if (obj && typeof obj.destroy === "function") obj.destroy();
  }
}

/* Same idea as docFor, but for a function's signature (its name and
 * parameter list) rather than its docstring. */
function signatureFor(name) {
  if (!tools || !inspectModule) return null;
  const obj = lookupLiveName(name);
  if (obj === undefined || obj === null) return null;
  let sig;
  try {
    sig = inspectModule.signature(obj);
    return name + sig.toString();
  } catch {
    return null;
  } finally {
    if (sig && typeof sig.destroy === "function") sig.destroy();
    if (obj && typeof obj.destroy === "function") obj.destroy();
  }
}

function jediDoc(source, line, col) {
  if (!jediHoverFn) return null;
  try {
    return jediHoverFn(source, line, col) || null;
  } catch {
    return null;
  }
}

/* Completions at a cursor, from Jedi: the page's live names and their
 * attributes, the cell's own names, builtins and keywords. Null until
 * Jedi has loaded, so the editor's own completion sources answer alone
 * until then. */
function jediComplete(source, line, col) {
  if (!jediCompleteFn) return null;
  try {
    const found = jediCompleteFn(source, line, col);
    return found ? JSON.parse(found) : null;
  } catch {
    return null;
  }
}

/* The Jedi counterpart to signatureFor. */
function jediSignature(source, line, col) {
  if (!jediSignatureFn) return null;
  try {
    return jediSignatureFn(source, line, col) || null;
  } catch {
    return null;
  }
}

function hoverDoc(name, source, line, col) {
  return docFor(name) || jediDoc(source, line, col);
}

function signatureHelp(name, source, line, col) {
  return signatureFor(name) || jediSignature(source, line, col);
}

function pageNames() {
  if (!tools) return [];
  try {
    return [...tools._page_globals.keys()].filter((name) => !name.startsWith("_"));
  } catch {
    return [];
  }
}

function describeGlobals() {
  if (!tools) return [];
  try {
    const proxy = tools.describe_globals();
    const described = proxy.toJs({ dict_converter: Object.fromEntries });
    proxy.destroy();
    return described;
  } catch {
    return [];
  }
}

/* A full-stack cell's own bridge — no internal try/catch, unlike
 * describeGlobals() above:
 * a bad query is a real error the calling JavaScript wants to see and
 * show, not something to swallow into an empty result. */
function queryRows(sql, params) {
  const proxy = tools._query_rows(sql, params);
  const rows = proxy.toJs({ dict_converter: Object.fromEntries });
  proxy.destroy();
  return rows;
}

async function loadJedi() {
  try {
    await pyodide.loadPackage(["jedi", "parso"]);
    await pyodide.runPythonAsync(JEDI_HELPER_SOURCE);
    jediHoverFn = pyodide.globals.get("_dewlab_hover_doc");
    jediSignatureFn = pyodide.globals.get("_dewlab_signature");
    jediCompleteFn = pyodide.globals.get("_dewlab_complete");
    post({ type: "jedi-ready" });
  } catch (err) {
    console.warn("dewlab worker: Jedi failed to load; pre-run tooltips stay live-only", err);
  }
}

/* Whether this page has a SQLite `db` (SEED_SQL_DB_SOURCE): always on the
 * Notebook, and on a tutorial page only when it has a sql cell. */
let seedSqlDb = false;

async function boot(msg) {
  post({ type: "status", text: "Starting Python…" });
  const { loadPyodide } = await import(/* @vite-ignore */ msg.pyodideBase + "pyodide.mjs");
  pyodide = await loadPyodide({ indexURL: msg.pyodideBase });

  post({ type: "status", text: `Loading ${msg.packages.join(", ")}…` });
  await pyodide.loadPackage(msg.packages);
  // Separately, and forgivingly: a Pyodide without this package must still
  // boot. See NETWORK_PATCH_SOURCE for what it buys.
  try {
    await pyodide.loadPackage(["pyodide-http"]);
    await pyodide.runPythonAsync(NETWORK_PATCH_SOURCE);
  } catch {
    /* no browser-backed urllib; dewlab_tools.py's hints cover it */
  }

  post({ type: "status", text: "Preparing the notebook tools…" });
  /* Absolute addresses, one for each of TOOLS_FILES: a relative fetch from
   * in here would resolve against this script, not the page. */
  writeTools(pyodide, await fetchTools((name) => msg.toolsUrls[name]));
  tools = pyodide.pyimport("tutorial_tools");
  inspectModule = pyodide.pyimport("inspect");
  builtinsModule = pyodide.pyimport("builtins");
  // The page's datasets, for a page that cannot fetch them; null for every
  // page served from a site (pyodide-engine.js's configure()).
  tools.configure(msg.dataBase, msg.dataIndex ?? null, msg.dataFiles ?? null);

  seedSqlDb = !!msg.seedDb;
  await pyodide.runPythonAsync(RESEED_GLOBALS_SOURCE);
  if (seedSqlDb) await pyodide.runPythonAsync(SEED_SQL_DB_SOURCE);

  post({ type: "status", text: "" });

  /* Deliberately not awaited: a slower or blocked Jedi download must never
   * delay the moment a student can click Run. */
  loadJedi();
}

/* The page shows this in its status line: "Loading scipy…" while a cell's
 * imports download (loadImportedPackages() in pyodide-setup.js). */
function showStatus(text) {
  post({ type: "status", text });
}

async function runCell(cellId, code, expect, label) {
  await loadImportedPackages(pyodide, code, showStatus);
  const emit = (kind, cssClass, text, markup) => {
    post({ type: "output", cellId, kind, cssClass, text, markup });
  };
  const report = await tools.run_cell_report(cellId, emit, code, expect ?? null, label ?? null);
  return JSON.parse(report);
}

/* The comparison view (#312): tutorial_tools.compare() evaluates the
 * inputs against copies of the page namespace, so nothing the reader has
 * is changed by asking. `typed` is the cell's ```typed lines as JSON, for
 * input() to read. A JSON string back, like run_cell_report(). */
async function compare(solution, inputs, tests, typed) {
  await loadImportedPackages(pyodide, [solution, tests], showStatus);
  return JSON.parse(await tools.compare(solution ?? null, inputs, tests ?? null, typed ?? null));
}

/* input() waits here for the page to answer (assets/input-wait.js). Given to
 * tutorial_tools as its live reader once the page has sent the buffer; a
 * page that is not cross-origin isolated never sends one, and input() then
 * says it cannot wait. */
function readLine(inputBuffer, prompt, cellId) {
  return waitForLine(
    inputBuffer,
    () => post({ type: "input-request", cellId, prompt }),
    () => pyodide.checkInterrupt(),
  );
}

async function resetPageState() {
  tools.reset_page_state();
  await pyodide.runPythonAsync(RESEED_GLOBALS_SOURCE);
  if (seedSqlDb) await pyodide.runPythonAsync(SEED_SQL_DB_SOURCE);
}

let mountedFs = null; // whatever mount object the active backend gave back, for fsSync() to use

async function fsMountNative(mountpoint, handle) {
  pyodide.FS.mkdirTree(mountpoint);
  mountedFs = await pyodide.mountNativeFS(mountpoint, handle);
}

async function fsMountIdbfs(mountpoint) {
  pyodide.FS.mkdirTree(mountpoint);
  pyodide.FS.mount(pyodide.FS.filesystems.IDBFS, {}, mountpoint);
  /* populate=true pulls whatever this origin already saved into the
   * in-memory FS; the mount is otherwise empty. */
  await new Promise((resolve, reject) => {
    pyodide.FS.syncfs(true, (err) => (err ? reject(err) : resolve()));
  });
  mountedFs = {
    syncfs: () =>
      new Promise((resolve, reject) => {
        /* populate=false: write the in-memory FS out to IndexedDB. */
        pyodide.FS.syncfs(false, (err) => (err ? reject(err) : resolve()));
      }),
  };
}

async function fsSync() {
  if (mountedFs) await mountedFs.syncfs();
}

function fsUnmount(path) {
  pyodide.FS.unmount(path);
  mountedFs = null;
}

function fsList(path) {
  const names = pyodide.FS.readdir(path).filter((n) => n !== "." && n !== "..");
  return names.map((name) => {
    const stat = pyodide.FS.stat(`${path.replace(/\/$/, "")}/${name}`);
    return { name, isDir: pyodide.FS.isDir(stat.mode), size: stat.size };
  });
}

function fsRead(path, encoding) {
  return pyodide.FS.readFile(path, encoding ? { encoding } : undefined);
}

/* Writes (or overwrites) one file with `data` — a string or raw bytes. */
function fsWrite(path, data) {
  pyodide.FS.writeFile(path, data);
}

function fsDelete(path) {
  const stat = pyodide.FS.stat(path);
  if (pyodide.FS.isDir(stat.mode)) pyodide.FS.rmdir(path);
  else pyodide.FS.unlink(path);
}

/* Creates a directory, including any missing parent directories along
 * the way. */
function fsMkdir(path) {
  pyodide.FS.mkdirTree(path);
}

self.onmessage = async (ev) => {
  const msg = ev.data;
  const respond = (result) => post({ type: "response", id: msg.id, result });
  const fail = (err) => post({ type: "response", id: msg.id, error: String(err && err.message ? err.message : err) });

  try {
    if (msg.type === "boot") {
      await boot(msg);
      respond("ok");
    } else if (msg.type === "set-interrupt-buffer") {
      pyodide.setInterruptBuffer(new Int32Array(msg.buffer));
    } else if (msg.type === "set-input-buffer") {
      tools._set_live_reader((prompt, cellId) => readLine(msg.buffer, prompt, cellId));
    } else if (msg.type === "run-cell") {
      respond(await runCell(msg.cellId, msg.code, msg.expect, msg.label));
    } else if (msg.type === "compare") {
      respond(await compare(msg.solution, msg.inputs, msg.tests, msg.typed));
    } else if (msg.type === "reset-page-state") {
      await resetPageState();
      respond("ok");
    } else if (msg.type === "load-toolkit") {
      /* A tutorial page's toolkit (earlier pages' functions), as the JSON
       * string tutorial_tools._load_toolkit() takes and gives back. */
      respond(tools._load_toolkit(msg.entries));
    } else if (msg.type === "hover-doc") {
      respond(hoverDoc(msg.name, msg.source, msg.line, msg.col));
    } else if (msg.type === "signature-help") {
      respond(signatureHelp(msg.name, msg.source, msg.line, msg.col));
    } else if (msg.type === "page-names") {
      respond(pageNames());
    } else if (msg.type === "jedi-complete") {
      respond(jediComplete(msg.source, msg.line, msg.col));
    } else if (msg.type === "describe-globals") {
      respond(describeGlobals());
    } else if (msg.type === "query-rows") {
      respond(queryRows(msg.sql, msg.params));
    } else if (msg.type === "widget-changed") {
      /* The page watches the control, because nothing in here can: a Worker
       * has no DOM. One message per change, landing in the same dict
       * `.value` reads, so the next run sees what the reader left. */
      tools._set_widget_value(msg.cellId, msg.widgetId, msg.value);
      respond("ok");
    } else if (msg.type === "fs-mount-native") {
      await fsMountNative(msg.mountpoint, msg.handle);
      respond("ok");
    } else if (msg.type === "fs-mount-idbfs") {
      await fsMountIdbfs(msg.mountpoint);
      respond("ok");
    } else if (msg.type === "fs-sync") {
      await fsSync();
      respond("ok");
    } else if (msg.type === "fs-unmount") {
      fsUnmount(msg.mountpoint);
      respond("ok");
    } else if (msg.type === "fs-list") {
      respond(fsList(msg.path));
    } else if (msg.type === "fs-read") {
      respond(fsRead(msg.path, msg.encoding));
    } else if (msg.type === "fs-write") {
      fsWrite(msg.path, msg.data);
      respond("ok");
    } else if (msg.type === "fs-delete") {
      fsDelete(msg.path);
      respond("ok");
    } else if (msg.type === "fs-mkdir") {
      fsMkdir(msg.path);
      respond("ok");
    } else if (msg.type === "add-import-path") {
      pyodide.runPython(importPathSource(msg.path));
      respond("ok");
    } else if (msg.type === "set-working-directory") {
      pyodide.runPython(workingDirectorySource(msg.path));
      respond("ok");
    } else if (msg.type === "imported-module-times") {
      respond(pyodide.runPython(importedModuleTimesSource(msg.path)));
    } else if (msg.type === "reload-modules") {
      respond(pyodide.runPython(reloadModulesSource(msg.names)));
    }
  } catch (err) {
    fail(err);
  }
};
