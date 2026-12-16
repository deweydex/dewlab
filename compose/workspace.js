
import { createCodeEditor, setEditorTheme } from "../assets/vendor/codemirror.bundle.js";
import { mountSitePreview } from "../assets/site-relay.js";

const KEY = "dewminiweb:sites:v1";

const STARTER = {
  html: "<h1>Hello</h1>\n<p>Change this text, and watch the preview.</p>\n",
  css: "body {\n  font-family: sans-serif;\n  padding: 1rem;\n}\n",
  js: 'console.log("The script ran.");\n',
};

function newSite(name) {
  return {
    id: `s${Date.now().toString(36)}${Math.random().toString(36).slice(2, 6)}`,
    name,
    ...STARTER,
  };
}

function nextName(state) {
  const taken = new Set(state.sites.map((s) => s.name));
  let n = state.sites.length + 1;
  while (taken.has(`Site ${n}`)) n += 1;
  return `Site ${n}`;
}

/* "My first site" becomes "my-first-site" — a filename a reader can drop
 * into a project without renaming. */
function fileBase(name) {
  const base = name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
  return base || "site";
}

function readState() {
  try {
    const raw = localStorage.getItem(KEY);
    if (raw) {
      const parsed = JSON.parse(raw);
      if (parsed && Array.isArray(parsed.sites) && parsed.sites.length) return parsed;
    }
  } catch (e) { /* unreadable or blocked: start fresh */ }
  const first = newSite("Site 1");
  return { active: first.id, sites: [first] };
}

let saveTimer = null;
let pendingSave = null;
function writeState(state) {
  clearTimeout(saveTimer);
  pendingSave = null;
  try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) { /* this visit does not save */ }
}
function saveState(state) {
  clearTimeout(saveTimer);
  pendingSave = state;
  saveTimer = setTimeout(() => writeState(state), 150);
}
window.addEventListener("pagehide", () => { if (pendingSave) writeState(pendingSave); });

const root = document.documentElement;
const darkQuery = window.matchMedia("(prefers-color-scheme: dark)");
function isDark() {
  const chosen = root.getAttribute("data-theme");
  if (chosen) return chosen === "dark";
  return darkQuery.matches;
}

const state = readState();

const listEl = document.querySelector(".dl-ws-list");
const nameEl = document.getElementById("dl-ws-name");
const newButton = document.querySelector(".dl-ws-new");
const deleteButton = document.querySelector(".dl-ws-delete");
const loadButton = document.querySelector(".dl-ws-load");
const fileInput = document.querySelector(".dl-ws-file");
const downloadButton = document.querySelector(".dl-ws-download");
const editorEl = document.getElementById("dl-ws-editor");
const iframe = document.getElementById("dl-ws-frame");
const consoleOut = document.getElementById("dl-ws-console");
const runButton = document.querySelector(".dl-btn-site-run");
const widthInput = document.getElementById("dl-ws-width");
const widthOut = document.getElementById("dl-ws-width-out");

function activeSite() {
  return state.sites.find((s) => s.id === state.active) || state.sites[0];
}

/* Each site opens in fresh editors rather than setValue() into the last
 * site's: setValue() is an undoable edit, so Ctrl+Z after a switch brought
 * the previous site's code back (and saved it into this one), and its change
 * event re-rendered the new site's HTML with the previous site's script. */
const panes = {};
function mountEditors(site) {
  for (const lang of ["html", "css", "js"]) {
    panes[lang]?.destroy();
    const host = editorEl.querySelector(`.dl-site-pane[data-lang="${lang}"] .dl-editor`);
    panes[lang] = createCodeEditor(host, site[lang], {
      dark: isDark(),
      language: lang === "js" ? "javascript" : lang,
      onChange: (text) => {
        activeSite()[lang] = text;
        saveState(state);
        if (lang !== "js") render();
      },
    });
  }
}

function selectPaneLine(lang, n) {
  const { view } = panes[lang];
  const line = view.state.doc.line(Math.max(1, Math.min(n, view.state.doc.lines)));
  view.dispatch({ selection: { anchor: line.from, head: line.to }, scrollIntoView: true });
  view.focus();
}

const preview = mountSitePreview(iframe, {
  onReset: () => { consoleOut.textContent = ""; },
  onConsole: (level, text) => {
    const line = document.createElement("div");
    line.className = `dl-site-console-line dl-stdout dl-site-console-${level}`;
    line.textContent = text;
    consoleOut.appendChild(line);
  },
  onError: ({ message, where, hint }) => {
    const line = document.createElement("div");
    line.className = "dl-site-console-line dl-error";
    const text = document.createElement("span");
    text.textContent = where ? `${message} (${where.label}, line ${where.line})` : message;
    line.appendChild(text);
    if (where && panes[where.lang]) {
      const go = document.createElement("button");
      go.type = "button";
      go.className = "dl-site-goto";
      go.textContent = "Go to line";
      go.addEventListener("click", () => selectPaneLine(where.lang, where.line));
      line.appendChild(go);
    }
    consoleOut.appendChild(line);
    if (hint) {
      const hintEl = document.createElement("div");
      hintEl.className = "dl-error-hint";
      hintEl.textContent = hint;
      consoleOut.appendChild(hintEl);
    }
  },
});

function currentCode(lang) {
  return panes[lang].getValue();
}
function render() {
  preview.render(currentCode("html"), currentCode("css"));
}
function run() {
  preview.run(currentCode("html"), currentCode("css"), currentCode("js"));
}

runButton.addEventListener("mousedown", (e) => e.preventDefault());
runButton.addEventListener("click", run);
editorEl.querySelector('.dl-site-pane[data-lang="js"]').addEventListener("keydown", (ev) => {
  if ((ev.ctrlKey || ev.metaKey) && ev.key === "Enter") {
    ev.preventDefault();
    ev.stopPropagation();
    run();
  }
}, true);

widthInput.addEventListener("input", () => {
  iframe.style.width = `${widthInput.value}%`;
  widthOut.textContent = `${widthInput.value}%`;
});

function renderList() {
  // Rebuilding drops the focused button, so a keyboard reader who has just
  // picked a site would otherwise be sent back to the top of the page.
  const hadFocus = listEl.contains(document.activeElement);
  listEl.innerHTML = "";
  state.sites.forEach((s) => {
    const li = document.createElement("li");
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = s.name;
    button.className = s.id === state.active ? "dl-ws-current" : "";
    button.setAttribute("aria-current", s.id === state.active ? "true" : "false");
    button.addEventListener("click", () => openSite(s.id));
    li.appendChild(button);
    listEl.appendChild(li);
  });
  if (hadFocus) listEl.querySelector(".dl-ws-current")?.focus();
}

function openSite(id) {
  // A saved id that no longer matches a site falls back to the first one,
  // and state.active has to follow it: Delete looks the open site up by id.
  state.active = id;
  const s = activeSite();
  state.active = s.id;
  nameEl.value = s.name;
  editorEl.dataset.siteName = fileBase(s.name);
  mountEditors(s);
  run();
  renderList();
  disarmDelete();
  saveState(state);
}

nameEl.addEventListener("input", () => {
  const s = activeSite();
  s.name = nameEl.value.trim() || s.name;
  editorEl.dataset.siteName = fileBase(s.name);
  renderList();
  saveState(state);
});
// An emptied name keeps the old one (above); put it back in the box too, so
// the box never disagrees with the list once the reader moves on.
nameEl.addEventListener("change", () => { nameEl.value = activeSite().name; });

newButton.addEventListener("click", () => {
  const s = newSite(nextName(state));
  state.sites.push(s);
  openSite(s.id);
  nameEl.focus();
  nameEl.select();
});

/* Two clicks to delete, the way the Notebook settled on: the first arms the
 * button and says so, the second within a few seconds does it. */
let armedUntil = 0;
const DELETE_LABEL = "Delete this site";
function disarmDelete() {
  armedUntil = 0;
  deleteButton.textContent = DELETE_LABEL;
  deleteButton.classList.remove("dl-ws-armed");
}
deleteButton.addEventListener("click", () => {
  const now = Date.now();
  if (now > armedUntil) {
    armedUntil = now + 4000;
    deleteButton.textContent = "Click again to delete";
    deleteButton.classList.add("dl-ws-armed");
    setTimeout(() => { if (Date.now() >= armedUntil) disarmDelete(); }, 4100);
    return;
  }
  const index = state.sites.findIndex((s) => s.id === state.active);
  state.sites.splice(index, 1);
  if (!state.sites.length) state.sites.push(newSite("Site 1"));
  disarmDelete();
  openSite(state.sites[Math.max(0, index - 1)].id);
});

/* Load files: each picked file lands in the pane its extension names, so
 * a page from elsewhere can be brought in, changed, and downloaded back. */
loadButton.addEventListener("click", () => fileInput.click());
fileInput.addEventListener("change", async () => {
  const s = activeSite();
  for (const file of fileInput.files) {
    const ext = file.name.split(".").pop().toLowerCase();
    const lang = ext === "js" ? "js" : ext === "css" ? "css" : ext === "html" ? "html" : null;
    if (lang) {
      const text = await file.text();
      s[lang] = lang === "html" ? bodyOf(text) : text;
    }
  }
  fileInput.value = "";
  for (const lang of ["html", "css", "js"]) panes[lang].setValue(s[lang]);
  run();
  saveState(state);
});

/* One file per pane, named after the site — the same naming
 * triggerDownload() (compose/notebook.js) uses for its own exports. */
function triggerDownload(filename, content) {
  const blob = new Blob([content], { type: "text/plain" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = filename;
  document.body.appendChild(a);
  a.click();
  a.remove();
  URL.revokeObjectURL(url);
}
/* The HTML pane holds only what goes inside <body>; the preview adds the
 * rest (assets/site-relay.js). A downloaded page has to stand on its own,
 * so it gets the same frame, with a <link> and a <script src> pointing at
 * the two files saved beside it (issue #350). Without them the page opened
 * unstyled and nothing ran. */
function pageFile(html, base, title) {
  const esc = (t) => t.replace(/&/g, "&amp;").replace(/</g, "&lt;");
  return `<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${esc(title)}</title>
  <link rel="stylesheet" href="${base}.css">
</head>
<body>
${html.trim()}
<script src="${base}.js"></script>
</body>
</html>
`;
}

/* The reverse of pageFile(), so a downloaded page loads back into the
 * panes as it left them: only what is inside <body>, without the <script>
 * line pageFile() added. A fragment with no <body> comes back unchanged. */
function bodyOf(html) {
  const match = html.match(/<body[^>]*>([\s\S]*)<\/body>/i);
  if (!match) return html;
  return match[1]
    .replace(/\n?<script src="[^"]*\.js"><\/script>\s*$/, "")
    .trim() + "\n";
}

downloadButton.addEventListener("click", () => {
  const s = activeSite();
  const base = fileBase(s.name);
  triggerDownload(`${base}.html`, pageFile(s.html, base, s.name));
  triggerDownload(`${base}.css`, s.css);
  triggerDownload(`${base}.js`, s.js);
});

/* Settings' theme change reaches CodeMirror too, without a reload —
 * dewstack's own workspace.js watches the same attribute the same way. */
function applyTheme() {
  Object.values(panes).forEach((cm) => setEditorTheme(cm, isDark()));
}
new MutationObserver(applyTheme).observe(root, { attributes: true, attributeFilter: ["data-theme"] });
darkQuery.addEventListener("change", applyTheme);

/* A page's challenge (#316) arrives in the address the page's link opened:
 * `#challenge=` and a JSON object, {name, page, html, css, js}. It becomes
 * a new site named after the page, beside the reader's others and never
 * over one; the same starter opened again goes back to the site it made,
 * if that site still holds it unchanged. The address is cleared at once,
 * so a reload does not open it a second time. */
function takeChallengeFromAddress() {
  if (!location.hash.startsWith("#challenge=")) return;
  const raw = location.hash.slice("#challenge=".length);
  history.replaceState(null, "", location.pathname + location.search);
  let starter;
  try {
    starter = JSON.parse(decodeURIComponent(raw));
  } catch {
    return;
  }
  if (!starter || typeof starter.name !== "string") return;
  const parts = { html: starter.html || "", css: starter.css || "", js: starter.js || "" };
  // "a-challenge", or the "a-challenge 2" it became beside a site of that name.
  const madeHere = (label) => label === starter.name
    || (label.startsWith(`${starter.name} `) && /^\d+$/.test(label.slice(starter.name.length + 1)));
  const same = state.sites.find((s) => madeHere(s.name)
    && s.html === parts.html && s.css === parts.css && s.js === parts.js);
  if (same) {
    state.active = same.id;
  } else {
    const taken = new Set(state.sites.map((s) => s.name));
    let name = starter.name;
    for (let n = 2; taken.has(name); n += 1) name = `${starter.name} ${n}`;
    const site = { ...newSite(name), ...parts };
    state.sites.push(site);
    state.active = site.id;
  }
  writeState(state);
}

takeChallengeFromAddress();
renderList();
openSite(state.active);
// A challenge link followed while the Workspace is already open in this tab
// changes only the address, and the page does not reload.
window.addEventListener("hashchange", () => {
  if (!location.hash.startsWith("#challenge=")) return;
  takeChallengeFromAddress();
  renderList();
  openSite(state.active);
});
