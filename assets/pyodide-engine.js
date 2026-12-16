/* The connection to Python for every page that runs it: the Notebook
 * (compose/dewmini.js) and a tutorial page (tutorial-runtime.js). It draws
 * nothing and stores nothing; it answers "start Python", "run this code"
 * and "what does this name mean" for the page that calls configure(),
 * which hands over its own output elements and status display so nothing
 * here assumes a page.
 *
 * Two engines behind one interface. Python runs in a Web Worker
 * (pyodide-worker.js) so a runaway loop cannot freeze the page and Stop can
 * interrupt it. Where a Worker cannot be made, as on a page opened from
 * disk, the functions ending in MT run the same Pyodide on this thread,
 * with no real Stop. A downloaded tutorial page asks for that second
 * engine outright (configure()'s `mainThread`): it is one classic script
 * (vendor-src/build-vendor.mjs), and a Worker needs a file beside it. */

import { importPathSource, importedModuleTimesSource, reloadModulesSource, workingDirectorySource } from "./module-watch.js";
import { widgetValues, reconcileSliders, clearSliders, followSlider } from "./cell-widgets.js";
import {
  createInputBuffer, answerLine, endLine, stillWaiting, askInOutput, askInDialog,
} from "./input-wait.js";
import {
  pyodideBase, NETWORK_PATCH_SOURCE, JEDI_HELPER_SOURCE, RESEED_GLOBALS_SOURCE, SEED_SQL_DB_SOURCE,
  loadImportedPackages,
} from "./pyodide-setup.js";

const DEFAULT_PACKAGES = ["numpy", "pandas", "matplotlib", "sqlite3"];

/* Where a file beside this one is: the Worker, and tutorial_tools.py. A
 * page can say otherwise (configure()'s `assetUrl`): a tutorial page asks
 * for each with its build's version on the end, so a new build is never
 * served an old copy from a cache. */
let assetUrlFor = null; // (name) => an absolute URL, or null for the default

function assetUrl(relativePath) {
  if (assetUrlFor) return assetUrlFor(relativePath);
  return new URL(relativePath, import.meta.url).href;
}

let getOutputEl = null; // (cellId) => that cell's output <div>, or null
let onStatus = null; // (text, kind?) => show a status message on the page
let packages = DEFAULT_PACKAGES; // which Pyodide packages to load at boot
// The base URL tutorial_tools.py's own load_csv() resolves a dataset name
// against — empty by default (right for a page at the site root),
// overridable per page since dewmini lives one directory deeper
// (compose/) and needs "../data/" to reach the same repo-root data/
// folder the tutorial pages already share.
let dataBase = "";
// A downloaded page cannot fetch data/index.json or a dataset from disk,
// so builder/downloads.py puts the ones it declares in the page: the
// index's entries for them, and their snapshots. tutorial_tools.configure()
// takes both as JSON; null everywhere else.
let dataIndex = null;
let dataFiles = null;
// tutorial_tools.py's source, for a page that cannot fetch it either.
// Null means fetch it from beside this file.
let toolsSource = null;
// Whether the page has a SQLite `db` (SEED_SQL_DB_SOURCE): the Notebook
// always does, and a tutorial page only when it has a sql cell.
let seedDb = true;
// Whether to skip the Worker and run Python on this thread from the start.
let forceMainThread = false;
// How a slider runs its cell again: the page's own Run, so its button,
// status line and saving all behave as if the reader had pressed it.
let rerunCell = null; // (cellId) => Promise
let isBusy = () => false; // is any cell running?

export function configure(options) {
  getOutputEl = options.getOutputEl;
  if (options.rerunCell) rerunCell = options.rerunCell;
  if (options.isBusy) isBusy = options.isBusy;
  onStatus = options.onStatus || (() => {});
  if (options.packages && options.packages.length) packages = options.packages;
  if (typeof options.dataBase === "string") dataBase = options.dataBase;
  if (options.dataIndex) dataIndex = JSON.stringify(options.dataIndex);
  if (options.dataFiles) dataFiles = JSON.stringify(options.dataFiles);
  if (typeof options.toolsSource === "string") toolsSource = options.toolsSource;
  if (typeof options.seedDb === "boolean") seedDb = options.seedDb;
  if (options.mainThread) forceMainThread = true;
  if (options.assetUrl) assetUrlFor = options.assetUrl;
}

function setStatus(text, kind) {
  onStatus(text, kind);
}

const openStreams = new Map(); // cellId -> {el, cssClass}

export function applyOutputEvent(cellId, kind, cssClass, text, markup) {
  const el = getOutputEl ? getOutputEl(cellId) : null;
  if (!el) return;
  if (kind === "stream") {
    let open = openStreams.get(cellId);
    if (!open || open.cssClass !== cssClass || !el.contains(open.el)) {
      const pre = document.createElement("pre");
      pre.className = cssClass;
      el.appendChild(pre);
      open = { el: pre, cssClass };
      openStreams.set(cellId, open);
    }
    /* textContent, never innerHTML: printed output is data, not markup. */
    open.el.textContent += text;
  } else if (kind === "append") {
    openStreams.delete(cellId);
    const template = document.createElement("template");
    template.innerHTML = markup;
    const added = [...template.content.querySelectorAll(".dl-widget")];
    el.appendChild(template.content);
    added.forEach((widget) => wireWorkerWidget(cellId, widget));
  } else if (kind === "clear") {
    openStreams.delete(cellId);
    el.replaceChildren();
  }
}

export function clearOutput(cellId) {
  openStreams.delete(cellId);
  const el = getOutputEl ? getOutputEl(cellId) : null;
  if (el) el.replaceChildren();
}

/* A widget rendered by Worker-run Python has no way to report itself back:
 * `_MessageSink.append_html()` returns None, so the Python side holds no
 * element reference and can attach no listener. The page holds the element
 * instead, and posts one message per change into the same dict `.value`
 * reads, so another cell that reads it sees what the reader left there. On
 * the main thread Python holds the element and listens itself
 * (tutorial_tools.py's _DomSink), and nothing here is called. */
function wireWorkerWidget(cellId, widget) {
  const control = widget.querySelector("input, select");
  /* A slider is wired by reconcileSliders() (cell-widgets.js) instead,
   * once it has moved to its cell's strip; this copy is about to go. */
  if (!control || control.type === "range") return;
  /* The DOM id is `dl-w-<cellId>-<widgetId>`, and the cell id is known here,
   * so the widget id is whatever follows that prefix — ids of both kinds are
   * lowercase and hyphenated, and a widget id may hold hyphens of its own. */
  const prefix = `dl-w-${cellId}-`;
  if (!control.id.startsWith(prefix)) return;
  const widgetId = control.id.slice(prefix.length);
  control.addEventListener("input", () => {
    // Python may have been restarted since this was drawn.
    if (worker) workerRequest("widget-changed", { cellId, widgetId, value: control.value });
  });
}

let worker = null; // the Worker object itself, once created
let interruptBuffer = null; // shared memory used to signal "stop running" (see requestInterrupt below)
let inputBuffer = null; // shared memory input() waits on for a typed line (assets/input-wait.js)
let inputBox = null; // the box a waiting input() put in a cell's output
let jediReadyWorker = false; // has the worker finished loading Jedi (autocomplete) yet?
let nextRequestId = 1; // counts up so every request gets a unique id
const pendingRequests = new Map(); // id -> {resolve, reject}

function workerRequest(type, payload) {
  const id = nextRequestId++;
  return new Promise((resolve, reject) => {
    pendingRequests.set(id, { resolve, reject });
    worker.postMessage({ type, id, ...payload });
  });
}

/* input() is waiting in the Worker: a box goes where the cell's printed
 * text has got to, and Enter sends the line back. */
function askForLine(cellId, prompt) {
  const el = getOutputEl ? getOutputEl(cellId) : null;
  if (!el || !inputBuffer || !stillWaiting(inputBuffer)) return;
  const buffer = inputBuffer;
  const asked = askInOutput(el, openStreams.get(cellId), prompt, (line) => {
    inputBox = null;
    answerLine(buffer, line);
  });
  openStreams.set(cellId, asked.stream);
  inputBox = asked.box;
}

function stopWaitingForLine() {
  inputBox?.remove();
  inputBox = null;
  if (inputBuffer) endLine(inputBuffer);
}

function ensureWorker() {
  if (worker) return;
  worker = new Worker(assetUrl("pyodide-worker.js"), { type: "module" });
  worker.onmessage = (ev) => {
    const msg = ev.data;
    if (msg.type === "status") {
      setStatus(msg.text);
    } else if (msg.type === "jedi-ready") {
      jediReadyWorker = true;
    } else if (msg.type === "output") {
      applyOutputEvent(msg.cellId, msg.kind, msg.cssClass, msg.text, msg.markup);
    } else if (msg.type === "input-request") {
      askForLine(msg.cellId, msg.prompt);
    } else if (msg.type === "response") {
      const pending = pendingRequests.get(msg.id);
      if (!pending) return;
      pendingRequests.delete(msg.id);
      if ("error" in msg) pending.reject(new Error(msg.error));
      else pending.resolve(msg.result);
    }
  };
}

async function bootWorker() {
  ensureWorker();
  await workerRequest("boot", {
    pyodideBase: pyodideBase(document.baseURI),
    packages,
    toolsSourceUrl: assetUrl("tutorial_tools.py"),
    dataBase,
    dataIndex,
    dataFiles,
    seedDb,
  });

  if (globalThis.crossOriginIsolated && typeof SharedArrayBuffer !== "undefined") {
    interruptBuffer = new SharedArrayBuffer(4);
    worker.postMessage({ type: "set-interrupt-buffer", buffer: interruptBuffer });
    inputBuffer = createInputBuffer();
    worker.postMessage({ type: "set-input-buffer", buffer: inputBuffer });
  }
}

function requestInterrupt() {
  if (!interruptBuffer) return;
  /* 2 is SIGINT in Pyodide's own interrupt-buffer convention. */
  new Int32Array(interruptBuffer)[0] = 2;
  /* After the interrupt is set, so a waiting input() wakes into it. */
  stopWaitingForLine();
}

async function runCellWorker(cellId, code, expect, label) {
  return workerRequest("run-cell", { cellId, code, expect, label });
}

async function resetPageStateWorker() {
  await workerRequest("reset-page-state", {});
}

let pyodideMT = null; // the Pyodide interpreter itself
let toolsMT = null; // the imported tutorial_tools Python module
let inspectModuleMT = null; // Python's own `inspect` module, for hover docs
let builtinsModuleMT = null; // Python's `builtins` module, for looking up e.g. `len`
let jediHoverFnMT = null; // the _dewlab_hover_doc Python function defined below
let jediSignatureFnMT = null; // the _dewlab_signature Python function defined below
let jediCompleteFnMT = null; // the _dewlab_complete Python function

async function loadJediMT() {
  try {
    await pyodideMT.loadPackage(["jedi", "parso"]);
    await pyodideMT.runPythonAsync(JEDI_HELPER_SOURCE);
    jediHoverFnMT = pyodideMT.globals.get("_dewlab_hover_doc");
    jediSignatureFnMT = pyodideMT.globals.get("_dewlab_signature");
    jediCompleteFnMT = pyodideMT.globals.get("_dewlab_complete");
  } catch (err) {
    console.warn("pyodide-engine: Jedi failed to load; pre-run tooltips stay live-only", err);
  }
}

function lookupLiveNameMT(name) {
  if (!toolsMT || !/^[A-Za-z_]\w*$/.test(name)) return undefined;
  try {
    const local = toolsMT._page_globals.get(name);
    if (local !== undefined) return local;
  } catch {
    /* fall through to builtins */
  }
  if (!builtinsModuleMT) return undefined;
  try {
    return builtinsModuleMT[name];
  } catch {
    return undefined;
  }
}

function docForMT(name) {
  if (!toolsMT || !inspectModuleMT) return null;
  const obj = lookupLiveNameMT(name);
  if (obj === undefined || obj === null) return null;
  try {
    return inspectModuleMT.getdoc(obj) || null;
  } catch {
    return null;
  } finally {
    if (obj && typeof obj.destroy === "function") obj.destroy();
  }
}

function signatureForMT(name) {
  if (!toolsMT || !inspectModuleMT) return null;
  const obj = lookupLiveNameMT(name);
  if (obj === undefined || obj === null) return null;
  let sig;
  try {
    sig = inspectModuleMT.signature(obj);
    return name + sig.toString();
  } catch {
    return null;
  } finally {
    if (sig && typeof sig.destroy === "function") sig.destroy();
    if (obj && typeof obj.destroy === "function") obj.destroy();
  }
}

function jediDocMT(source, line, col) {
  if (!jediHoverFnMT) return null;
  try {
    return jediHoverFnMT(source, line, col) || null;
  } catch {
    return null;
  }
}

/* The Jedi counterpart to signatureForMT — same idea, for a function
 * signature instead of a docstring. */
function jediSignatureMT(source, line, col) {
  if (!jediSignatureFnMT) return null;
  try {
    return jediSignatureFnMT(source, line, col) || null;
  } catch {
    return null;
  }
}

/* The main-thread counterpart to the worker's jediComplete. */
function jediCompleteMT(source, line, col) {
  if (!jediCompleteFnMT) return null;
  try {
    const found = jediCompleteFnMT(source, line, col);
    return found ? JSON.parse(found) : null;
  } catch {
    return null;
  }
}

async function bootMainThread() {
  setStatus("Starting Python…");

  const base = pyodideBase(document.baseURI);
  const loadPyodideFn = globalThis.loadPyodide || (await import(/* @vite-ignore */ base + "pyodide.mjs")).loadPyodide;
  pyodideMT = await loadPyodideFn({ indexURL: base });

  setStatus(`Loading ${packages.join(", ")}…`);
  await pyodideMT.loadPackage(packages);
  // Separately, and forgivingly: a Pyodide without this package must still
  // boot. See NETWORK_PATCH_SOURCE for what it buys.
  try {
    await pyodideMT.loadPackage(["pyodide-http"]);
    await pyodideMT.runPythonAsync(NETWORK_PATCH_SOURCE);
  } catch {
    /* no browser-backed urllib; tutorial_tools.py's hints cover it */
  }

  setStatus("Preparing the notebook tools…");
  const source = toolsSource ?? await fetch(assetUrl("tutorial_tools.py")).then((r) => {
    if (!r.ok) throw new Error(`tutorial_tools.py: HTTP ${r.status}`);
    return r.text();
  });
  pyodideMT.FS.writeFile("/home/pyodide/tutorial_tools.py", source, { encoding: "utf8" });
  toolsMT = pyodideMT.pyimport("tutorial_tools");
  inspectModuleMT = pyodideMT.pyimport("inspect");
  builtinsModuleMT = pyodideMT.pyimport("builtins");
  toolsMT._set_live_reader(askInDialog);
  toolsMT.configure(dataBase, dataIndex, dataFiles);

  await pyodideMT.runPythonAsync(RESEED_GLOBALS_SOURCE);
  if (seedDb) await pyodideMT.runPythonAsync(SEED_SQL_DB_SOURCE);

  setStatus("");
  loadJediMT(); // deliberately not awaited — must not delay the first Run
}

async function resetPageStateMT() {
  toolsMT.reset_page_state();
  await pyodideMT.runPythonAsync(RESEED_GLOBALS_SOURCE);
  if (seedDb) await pyodideMT.runPythonAsync(SEED_SQL_DB_SOURCE);
}

function pageNamesMT() {
  if (!toolsMT) return [];
  return [...toolsMT._page_globals.keys()].filter((name) => !name.startsWith("_"));
}

function describeGlobalsMT() {
  if (!toolsMT) return [];
  try {
    const proxy = toolsMT.describe_globals();
    const described = proxy.toJs({ dict_converter: Object.fromEntries });
    proxy.destroy();
    return described;
  } catch {
    return [];
  }
}

/* The report run_cell_report() gives (tutorial_tools.py's _report()):
 * `ok`, and what a tutorial page reads to settle a prediction or a staged
 * hint. A JSON string on both paths, so it crosses postMessage unchanged. */
async function runCellMainThread(cellId, code, expect, label) {
  await loadImportedPackages(pyodideMT, code, setStatus);
  const el = getOutputEl ? getOutputEl(cellId) : null;
  return JSON.parse(await toolsMT.run_cell_report(cellId, el, code, expect ?? null, label ?? null));
}

async function compareMainThread(solution, inputs, tests, typed) {
  await loadImportedPackages(pyodideMT, [solution, tests], setStatus);
  return JSON.parse(await toolsMT.compare(solution ?? null, inputs, tests ?? null, typed ?? null));
}

function queryRowsMT(sql, params) {
  const proxy = toolsMT._query_rows(sql, params);
  const rows = proxy.toJs({ dict_converter: Object.fromEntries });
  proxy.destroy();
  return rows;
}

let mountedFsMT = null; // whatever mount object the active backend gave back, so fsSyncMT knows how to sync it

async function fsMountNativeMT(mountpoint, handle) {
  pyodideMT.FS.mkdirTree(mountpoint);
  mountedFsMT = await pyodideMT.mountNativeFS(mountpoint, handle);
}

async function fsMountIdbfsMT(mountpoint) {
  pyodideMT.FS.mkdirTree(mountpoint);
  pyodideMT.FS.mount(pyodideMT.FS.filesystems.IDBFS, {}, mountpoint);
  await new Promise((resolve, reject) => {
    pyodideMT.FS.syncfs(true, (err) => (err ? reject(err) : resolve()));
  });
  mountedFsMT = {
    syncfs: () =>
      new Promise((resolve, reject) => {
        pyodideMT.FS.syncfs(false, (err) => (err ? reject(err) : resolve()));
      }),
  };
}

async function fsSyncMT() {
  if (mountedFsMT) await mountedFsMT.syncfs();
}

function fsUnmountMT(path) {
  pyodideMT.FS.unmount(path);
  mountedFsMT = null;
}

function fsListMT(path) {
  const names = pyodideMT.FS.readdir(path).filter((n) => n !== "." && n !== "..");
  return names.map((name) => {
    const stat = pyodideMT.FS.stat(`${path.replace(/\/$/, "")}/${name}`);
    return { name, isDir: pyodideMT.FS.isDir(stat.mode), size: stat.size };
  });
}

function fsReadMT(path, encoding) {
  return pyodideMT.FS.readFile(path, encoding ? { encoding } : undefined);
}

/* Writes (or overwrites) one file with `data`, which can be a string or
 * raw bytes. */
function fsWriteMT(path, data) {
  pyodideMT.FS.writeFile(path, data);
}

function fsDeleteMT(path) {
  const stat = pyodideMT.FS.stat(path);
  if (pyodideMT.FS.isDir(stat.mode)) pyodideMT.FS.rmdir(path);
  else pyodideMT.FS.unlink(path);
}

function fsMkdirMT(path) {
  pyodideMT.FS.mkdirTree(path);
}

let mode = null; // "worker" | "main-thread", set once boot() resolves
let bootPromise = null;

async function boot() {
  if (!forceMainThread && typeof Worker !== "undefined") {
    try {
      await bootWorker();
      mode = "worker";
      return;
    } catch (err) {
      console.warn("pyodide-engine: Worker boot failed, falling back to the main thread", err);
    }
  }
  await bootMainThread();
  mode = "main-thread";
}

export function ensureBooted() {
  if (!bootPromise) {
    bootPromise = boot().catch((err) => {
      bootPromise = null; // let a retry (e.g. a later Run click) try again
      throw err;
    });
  }
  return bootPromise;
}

export function restart() {
  if (worker) {
    try {
      worker.terminate();
    } catch {
      // already gone
    }
  }
  worker = null;
  interruptBuffer = null;
  stopWaitingForLine();
  inputBuffer = null;
  jediReadyWorker = false;

  for (const { reject } of pendingRequests.values()) {
    reject(new Error("Python was restarted before this finished."));
  }
  pendingRequests.clear();
  openStreams.clear();

  // A fresh interpreter has imported nothing, so every remembered file
  // time describes a module that no longer exists.
  seenModuleTimes.clear();

  mountedFsMT = null;
  pyodideMT = null;
  toolsMT = null;
  inspectModuleMT = null;
  builtinsModuleMT = null;
  jediHoverFnMT = null;
  jediSignatureFnMT = null;
  jediCompleteFnMT = null;

  mode = null;
  bootPromise = null;
}

export function engineMode() {
  return mode;
}

export function canStop() {
  return mode === "worker" && interruptBuffer !== null;
}

/* Whether Jedi (the completions and hover help that work before a cell
 * has run) has finished loading. */
export function jediReady() {
  return mode === "main-thread" ? jediHoverFnMT !== null : jediReadyWorker;
}

export { requestInterrupt };

/* Each cell's widget state (assets/cell-widgets.js): its slider strip,
 * and whether a slider is waiting to run it. Kept here rather than on the
 * page's cell, because the Notebook redraws a cell's elements and the
 * strip has to outlive that (sliderStripFor()). */
const widgetHolders = new Map(); // cellId -> holder

function holderFor(cellId) {
  if (!widgetHolders.has(cellId)) widgetHolders.set(cellId, {});
  return widgetHolders.get(cellId);
}

/* The strip a cell's sliders live in, for the page to put back above a
 * redrawn output; null when the cell has none. */
export function sliderStripFor(cellId) {
  const strip = widgetHolders.get(cellId)?.sliderStrip;
  return strip && strip.childElementCount ? strip : null;
}

export function clearWidgets(cellId) {
  const holder = widgetHolders.get(cellId);
  if (holder) clearSliders(holder);
}

/* One widget's value, into the dict its `.value` reads. */
export async function setWidgetValue(cellId, widgetId, value) {
  if (mode === "main-thread") toolsMT._set_widget_value(cellId, widgetId, value);
  else await workerRequest("widget-changed", { cellId, widgetId, value });
}

/* What the cell's text boxes, menus and sliders hold, handed in before
 * the run clears them, so a run sees what the reader left in its own
 * cell's widgets, in a Worker or on this thread. */
async function seedWidgets(cellId, values) {
  for (const { widgetId, value } of values) await setWidgetValue(cellId, widgetId, value);
}

/* Runs a cell's code and gives back its report: `ok`, and the rest of
 * what tutorial_tools.py's _report() says about the run. Nothing about
 * widgets: a page that keeps its own (tutorial-runtime.js keeps each
 * cell's on the cell) calls this, and handles them around it. `expect` is
 * a tutorial cell's expression to check after the run; `label` is what a
 * traceback calls the cell. */
export async function runCellReport(cellId, code, { expect = null, label = null } = {}) {
  return mode === "main-thread"
    ? runCellMainThread(cellId, code, expect, label)
    : runCellWorker(cellId, code, expect, label);
}

/* runCellReport(), with the cell's widgets handled here: the Notebook's
 * way, which keeps them in widgetHolders above. */
export async function runCell(cellId, code, label) {
  const el = getOutputEl ? getOutputEl(cellId) : null;
  const holder = holderFor(cellId);
  const values = el ? widgetValues(holder, cellId, el) : [];
  clearOutput(cellId);
  await seedWidgets(cellId, values);
  const result = await runCellReport(cellId, code, { label });
  const after = getOutputEl ? getOutputEl(cellId) : null;
  if (after) {
    reconcileSliders(holder, after, () => {
      if (rerunCell) followSlider(holder, isBusy, () => rerunCell(cellId));
    });
  }
  return result;
}

/* The comparison view (#312): what the reader's code gives for each of a
 * tutorial cell's inputs, beside what its solution gives, worked out on
 * copies of the namespace (tutorial_tools.compare()). `inputs` and `typed`
 * are JSON strings. */
export async function compare(solution, inputs, tests, typed) {
  if (mode === "main-thread") return compareMainThread(solution, inputs, tests, typed);
  return workerRequest("compare", { solution, inputs, tests, typed });
}

/* A tutorial page's toolkit, earlier pages' functions, into the
 * namespace: a JSON string in, as tutorial_tools._load_toolkit() takes,
 * and the JSON string it gives back. */
export async function loadToolkit(entries) {
  if (mode === "main-thread") return toolsMT._load_toolkit(entries);
  return workerRequest("load-toolkit", { entries });
}

/* Rows from the page's SQLite `db`, for an app cell's dlQuery. */
export async function queryRows(sql, params) {
  if (mode === "main-thread") return queryRowsMT(sql, params || []);
  return workerRequest("query-rows", { sql, params: params || [] });
}

export async function resetPageState() {
  if (mode === "main-thread") return resetPageStateMT();
  return resetPageStateWorker();
}

async function hoverDoc(name, source, line, col) {
  if (mode === "main-thread") return docForMT(name) || jediDocMT(source, line, col);
  if (!worker) return null;
  return workerRequest("hover-doc", { name, source, line, col });
}

async function signatureHelp(name, source, line, col, argIndex) {
  void argIndex; // CodeMirror bolds the argument itself; not needed here
  if (mode === "main-thread") return signatureForMT(name) || jediSignatureMT(source, line, col);
  if (!worker) return null;
  return workerRequest("signature-help", { name, source, line, col });
}

export { hoverDoc, signatureHelp };

/* Jedi's completions at a cursor, as [[name, type], ...], or null while
 * Jedi is still loading, so the editor's own sources answer alone. */
export async function jediCompletions(source, line, col) {
  if (mode === "main-thread") return jediCompleteMT(source, line, col);
  if (!worker || !jediReadyWorker) return null;
  return workerRequest("jedi-complete", { source, line, col });
}

export async function pageNamesCompletion(context) {
  const word = context.matchBefore(/\w+/);
  if (!word || (word.from === word.to && !context.explicit)) return null;
  const names = mode === "main-thread"
    ? pageNamesMT()
    : worker
      ? await workerRequest("page-names", {})
      : [];
  if (!names.length) return null;
  return { from: word.from, options: names.map((label) => ({ label, type: "variable" })) };
}

export async function describeGlobals() {
  if (mode === "main-thread") return describeGlobalsMT();
  if (!worker) return [];
  return workerRequest("describe-globals", {});
}

/* Mounts a real folder the student picked (via the browser's folder
 * picker) at `mountpoint`. */
export async function mountNative(mountpoint, handle) {
  if (mode === "main-thread") return fsMountNativeMT(mountpoint, handle);
  return workerRequest("fs-mount-native", { mountpoint, handle });
}

/* Mounts the IDBFS last-resort fallback at `mountpoint`. */
export async function mountIdbfs(mountpoint) {
  if (mode === "main-thread") return fsMountIdbfsMT(mountpoint);
  return workerRequest("fs-mount-idbfs", { mountpoint });
}

/* Flushes any pending writes out to real storage (only meaningfully does
 * anything for the IDBFS backend — see fsSyncMT above). */
export async function syncFs() {
  if (mode === "main-thread") return fsSyncMT();
  return workerRequest("fs-sync", {});
}

/* Required before mounting a different backend at the same mountpoint. */
export async function unmount(mountpoint) {
  if (mode === "main-thread") return fsUnmountMT(mountpoint);
  return workerRequest("fs-unmount", { mountpoint });
}

/* Lists a directory's contents for the file-tree UI. */
export async function listDir(path) {
  if (mode === "main-thread") return fsListMT(path);
  return workerRequest("fs-list", { path });
}

export async function readFile(path, encoding) {
  if (mode === "main-thread") return fsReadMT(path, encoding);
  return workerRequest("fs-read", { path, encoding });
}

/* Writes (or overwrites) one file. */
export async function writeFile(path, data) {
  if (mode === "main-thread") return fsWriteMT(path, data);
  return workerRequest("fs-write", { path, data });
}

/* Deletes a file or empty directory. */
export async function deleteFile(path) {
  if (mode === "main-thread") return fsDeleteMT(path);
  return workerRequest("fs-delete", { path });
}

/* Creates a directory (and any missing parent directories). */
export async function mkdir(path) {
  if (mode === "main-thread") return fsMkdirMT(path);
  return workerRequest("fs-mkdir", { path });
}

export async function addImportPath(path) {
  if (mode === "main-thread") {
    pyodideMT.runPython(importPathSource(path));
    return;
  }
  await workerRequest("add-import-path", { path });
}

export async function setWorkingDirectory(path) {
  if (mode === "main-thread") {
    pyodideMT.runPython(workingDirectorySource(path));
    return;
  }
  await workerRequest("set-working-directory", { path });
}

const seenModuleTimes = new Map();

export async function changedImportedModules(path) {
  let current;
  try {
    const raw = mode === "main-thread"
      ? pyodideMT.runPython(importedModuleTimesSource(path))
      : worker ? await workerRequest("imported-module-times", { path }) : "[]";
    current = JSON.parse(raw || "[]");
  } catch (err) {
    // Never worth interrupting a run over: this only ever drives a
    // notice, and a page that cannot ask simply does not show one.
    console.warn("dewlab: could not check imported modules", err);
    return [];
  }

  const changed = [];
  const live = new Set();
  for (const { name, mtime } of current) {
    live.add(name);
    const seen = seenModuleTimes.get(name);
    if (seen !== undefined && mtime !== null && mtime !== seen) changed.push(name);
    if (mtime !== null) seenModuleTimes.set(name, mtime);
  }
  // A module no longer in sys.modules cannot go stale, and keeping its
  // time would make a re-import of the same name look like an edit.
  for (const name of [...seenModuleTimes.keys()]) {
    if (!live.has(name)) seenModuleTimes.delete(name);
  }
  return changed;
}

export async function reloadModules(names) {
  if (!names.length) return { reloaded: [], failed: [] };
  const raw = mode === "main-thread"
    ? pyodideMT.runPython(reloadModulesSource(names))
    : worker ? await workerRequest("reload-modules", { names }) : null;
  const result = raw ? JSON.parse(raw) : { reloaded: [], failed: [] };
  // A reloaded module has been read afresh, so whatever its file says now
  // is what Python holds — forget the old time rather than leave the next
  // check comparing against it.
  for (const name of result.reloaded) seenModuleTimes.delete(name);
  return result;
}
