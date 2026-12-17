"""compose/old-names.js: work a browser kept under the Notebook's and the
Workspace's first names (dewmini, dewmini web) moves to their new names the
first time each page opens, and nothing old goes until its copy is there.

Each test plants work the way the old pages kept it, on the same origin,
then opens the page and looks for it where the new code reads it. The file
is temporary, like old-names.js: delete both together (planning/TODO.md)."""

from __future__ import annotations

import pytest
from playwright.sync_api import expect

from test_notebook import notebook_url  # noqa: F401 - a fixture
from test_workspace import workspace_url  # noqa: F401 - a fixture


@pytest.fixture
def page(browser):
    """A bare tab in a context of its own: nothing loaded, nothing stored."""
    context = browser.new_context()
    try:
        yield context.new_page()
    finally:
        context.close()


def _fresh(page, url):
    """A plain file on the page's origin, with every kind of storage there
    empty, so that what a test plants next is all there is. Not the page
    itself: the Notebook and the Workspace save as they close, under the
    new names, which would put something there before the move."""
    page.goto(url.rsplit("/", 1)[0] + "/practice-bank.json")
    page.evaluate("""async () => {
        localStorage.clear();
        for (const name of ["dewmini-fs", "notebook-fs", "/mnt/dewmini", "/mnt/notebook"]) {
            await new Promise((done) => {
                const request = indexedDB.deleteDatabase(name);
                request.onsuccess = request.onerror = request.onblocked = () => done();
            });
        }
        const root = await navigator.storage.getDirectory();
        for (const name of ["dewmini", "notebook"]) {
            await root.removeEntry(name, { recursive: true }).catch(() => {});
        }
    }""")


def _run_python(page, code: str) -> str:
    page.locator(".dm-insert-btn", has_text="Python").last.click()
    page.locator(".dm-cell-python .cm-content").last.click()
    page.keyboard.insert_text(code)
    page.locator(".dm-cell-python .dm-icon-run").last.click()
    output = page.locator(".dm-cell-python .dm-cell-output").last
    expect(output).not_to_be_empty(timeout=180_000)
    return output.inner_text()


OLD_NOTEBOOK = """{
    "notebooks": [{"id": "nb-old", "name": "kept", "cells": [
        {"id": "cell-old", "type": "python", "content": "saved_before = 41", "output": "", "error": false}
    ]}],
    "activeId": "nb-old"
}"""


def test_saved_notebooks_notes_and_settings_move_to_their_new_keys(page, notebook_url):  # noqa: F811 - the imported fixture
    _fresh(page, notebook_url)
    page.evaluate("""(saved) => {
        localStorage.setItem("dewmini:notebooks:v1", saved);
        localStorage.setItem("dewmini:notes", "what I was trying");
        localStorage.setItem("dewmini:editor", JSON.stringify({ codeSize: 19 }));
        localStorage.setItem("dewlab:dewmini:sidebar", "kept");
    }""", OLD_NOTEBOOK)
    page.goto(notebook_url)
    page.wait_for_selector(".dm-cell")

    assert "saved_before = 41" in page.locator(".cm-content").first.inner_text()
    stored = page.evaluate("""() => Object.fromEntries(
        Array.from({ length: localStorage.length }, (_, i) => localStorage.key(i))
            .map((key) => [key, localStorage.getItem(key)]))""")
    assert not [key for key in stored if "dewmini" in key], stored
    assert stored["notebook:notes"] == "what I was trying"
    assert stored["dewlab:notebook:sidebar"] == "kept"
    # The page's own <head> script reads the editor settings by the new
    # name, before notebook.js, so the move has to have happened by then.
    size = page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--dm-code-size')")
    assert size.strip() == "19px"


def test_an_old_key_stays_where_the_new_one_already_holds_something_else(page, notebook_url):  # noqa: F811 - the imported fixture
    """Two copies that disagree: the new one is what the Notebook shows,
    and the old one is left where it is rather than lost."""
    _fresh(page, notebook_url)
    page.evaluate("""() => {
        localStorage.setItem("dewmini:notes", "old notes");
        localStorage.setItem("notebook:notes", "new notes");
        localStorage.setItem("dewmini:visited", "1");
        localStorage.setItem("notebook:visited", "1");
    }""")
    page.goto(notebook_url)
    page.wait_for_selector(".dm-toolbar")
    kept = page.evaluate("""() => [localStorage.getItem("dewmini:notes"),
        localStorage.getItem("notebook:notes"), localStorage.getItem("dewmini:visited")]""")
    assert kept == ["old notes", "new notes", None]


def test_the_workspaces_sites_move_to_their_new_key(page, workspace_url):  # noqa: F811 - the imported fixture
    _fresh(page, workspace_url)
    page.evaluate("""() => localStorage.setItem("dewminiweb:sites:v1", JSON.stringify({
        activeId: "site-old",
        sites: [{ id: "site-old", name: "kept site", html: "<h1>Still here</h1>", css: "", js: "" }],
    }))""")
    page.goto(workspace_url)
    page.wait_for_selector(".dl-ws-page")
    saved = page.evaluate("""() => [localStorage.getItem("dewminiweb:sites:v1"),
        JSON.parse(localStorage.getItem("workspace:sites:v1")).sites[0].html]""")
    assert saved == [None, "<h1>Still here</h1>"]


def test_files_in_browser_storage_move_to_the_new_folder(page, notebook_url):  # noqa: F811 - the imported fixture
    """Where most readers' files are: a folder in the browser's own storage,
    which Python sees at /mnt/notebook, as it saw the old one at
    /mnt/dewmini."""
    _fresh(page, notebook_url)
    page.evaluate("""async () => {
        const root = await navigator.storage.getDirectory();
        const old = await root.getDirectoryHandle("dewmini", { create: true });
        const sub = await old.getDirectoryHandle("data", { create: true });
        for (const [folder, name, text] of [[old, "tools.py", "def double(n):\\n    return n * 2\\n"],
                                             [sub, "notes.txt", "kept in a folder"]]) {
            const writer = await (await folder.getFileHandle(name, { create: true })).createWritable();
            await writer.write(text);
            await writer.close();
        }
    }""")
    page.goto(notebook_url)
    page.wait_for_selector(".dm-toolbar")

    out = _run_python(page, (
        "import os\n"
        "from tools import double\n"
        "print(os.getcwd(), double(21), open('data/notes.txt').read())"
    ))
    assert "/mnt/notebook 42 kept in a folder" in out
    folders = page.evaluate("""async () => {
        const names = [];
        for await (const [name] of (await navigator.storage.getDirectory()).entries()) names.push(name);
        return names.sort();
    }""")
    assert "dewmini" not in folders and "notebook" in folders, folders


def test_files_kept_in_indexeddb_move_to_the_new_database(page, notebook_url):  # noqa: F811 - the imported fixture
    """A browser where the Notebook cannot use the browser-storage folder
    keeps files in IndexedDB instead, in a database named after the folder
    Python mounts it at. The folder is taken away here so the Notebook
    falls back to that, and the old database is planted in the shape
    Pyodide writes it."""
    _fresh(page, notebook_url)
    page.evaluate("""async () => {
        const db = await new Promise((resolve, reject) => {
            const request = indexedDB.open("/mnt/dewmini", 21);
            request.onupgradeneeded = () => {
                request.result.createObjectStore("FILE_DATA")
                    .createIndex("timestamp", "timestamp", { unique: false });
            };
            request.onsuccess = () => resolve(request.result);
            request.onerror = () => reject(request.error);
        });
        await new Promise((resolve, reject) => {
            const tx = db.transaction("FILE_DATA", "readwrite");
            tx.objectStore("FILE_DATA").put({
                timestamp: new Date(), mode: 33206,
                contents: new TextEncoder().encode("from the old database"),
            }, "/mnt/dewmini/kept.txt");
            tx.oncomplete = resolve;
            tx.onerror = () => reject(tx.error);
        });
        db.close();
    }""")
    page.add_init_script("delete StorageManager.prototype.getDirectory;")
    page.goto(notebook_url)
    page.wait_for_selector(".dm-toolbar")

    out = _run_python(page, "print(open('kept.txt').read())")
    assert "from the old database" in out
    names = page.evaluate("async () => (await indexedDB.databases()).map((db) => db.name).sort()")
    assert "/mnt/dewmini" not in names and "/mnt/notebook" in names, names


def test_the_chosen_folder_is_remembered_under_the_new_name(page, notebook_url):  # noqa: F811 - the imported fixture
    """The database that remembers a folder the reader chose on their own
    computer moves whole. A headless browser cannot choose a folder, so
    the entry planted here is a plain value beside where the handle goes."""
    _fresh(page, notebook_url)
    page.evaluate("""async () => {
        const db = await new Promise((resolve, reject) => {
            const request = indexedDB.open("dewmini-fs", 1);
            request.onupgradeneeded = () => request.result.createObjectStore("kv");
            request.onsuccess = () => resolve(request.result);
            request.onerror = () => reject(request.error);
        });
        await new Promise((resolve) => {
            const tx = db.transaction("kv", "readwrite");
            tx.objectStore("kv").put("remembered", "probe");
            tx.oncomplete = resolve;
        });
        db.close();
    }""")
    page.goto(notebook_url)
    page.wait_for_selector(".dm-toolbar")
    page.evaluate("() => window.dewlabMoveOldFiles()")

    found = page.evaluate("""async () => {
        const names = (await indexedDB.databases()).map((db) => db.name);
        const db = await new Promise((resolve) => {
            const request = indexedDB.open("notebook-fs");
            request.onsuccess = () => resolve(request.result);
        });
        const value = await new Promise((resolve) => {
            const get = db.transaction("kv").objectStore("kv").get("probe");
            get.onsuccess = () => resolve(get.result);
        });
        db.close();
        return { old: names.includes("dewmini-fs"), value };
    }""")
    assert found == {"old": False, "value": "remembered"}
