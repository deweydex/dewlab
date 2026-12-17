/* The Notebook and the Workspace were first called dewmini and dewmini web,
 * and until December 2026 kept students' work under those names. This moves
 * it to the new names, once, in each browser that still has it: the saved
 * notebooks, notes, sites and settings (browser storage keys), the files in
 * browser storage, and the folder a reader chose on their own computer.
 *
 * It is temporary. Once every student has opened the Notebook and the
 * Workspace since it went out, delete this file, the <script> tag that loads
 * it in notebook.html and workspace.html, and oldNamesMoved() in
 * notebook-fs.js (planning/TODO.md).
 *
 * One rule throughout: nothing old is deleted until its copy is in place
 * and reads back the same. Where the new name already holds something
 * different, the old copy stays where it is, so a disagreement loses
 * nothing.
 *
 * A classic script, not a module, so that it runs before the inline script
 * in each page's <head> reads the editor settings by their new names. */
(function () {
  "use strict";

  var KEY_PREFIXES = [
    ["dewminiweb:", "workspace:"],
    ["dewmini:", "notebook:"],
    ["dewlab:dewmini:", "dewlab:notebook:"],
  ];

  function moveKey(oldKey, newKey) {
    var value = localStorage.getItem(oldKey);
    if (value === null) return;
    var already = localStorage.getItem(newKey);
    if (already === null) {
      try {
        localStorage.setItem(newKey, value);
      } catch (full) {
        // Two copies of a large notebook can be more than the browser
        // allows. Free the old one's room first, and put it back if the
        // new one still does not fit.
        localStorage.removeItem(oldKey);
        try {
          localStorage.setItem(newKey, value);
        } catch (stillFull) {
          localStorage.setItem(oldKey, value);
          return;
        }
      }
      already = localStorage.getItem(newKey);
    }
    if (already === value) localStorage.removeItem(oldKey);
  }

  try {
    var keys = [];
    for (var i = 0; i < localStorage.length; i++) keys.push(localStorage.key(i));
    keys.forEach(function (key) {
      for (var p = 0; p < KEY_PREFIXES.length; p++) {
        var from = KEY_PREFIXES[p][0];
        if (key.indexOf(from) === 0) {
          try {
            moveKey(key, KEY_PREFIXES[p][1] + key.slice(from.length));
          } catch (err) {
            console.warn("Notebook: could not move " + key + " to its new name", err);
          }
          return;
        }
      }
    });
  } catch (blocked) {
    // Private mode or blocked storage: there is nothing to move.
  }

  /* The files. Three places, one per way the Notebook stores them; most
   * browsers have used only the first. */

  var OLD_MOUNT = "/mnt/dewmini";
  var NEW_MOUNT = "/mnt/notebook";

  // Opens an IndexedDB database only if it exists, resolving null if not.
  function openExisting(name) {
    return new Promise(function (resolve, reject) {
      var created = false;
      var request = indexedDB.open(name);
      request.onupgradeneeded = function (event) {
        if (event.oldVersion === 0) {
          created = true;
          request.transaction.abort();
        }
      };
      request.onsuccess = function () { resolve(request.result); };
      request.onerror = function (event) {
        if (created) {
          event.preventDefault();
          resolve(null);
        } else {
          reject(request.error);
        }
      };
    });
  }

  function openOrCreate(name, version, makeStore) {
    return new Promise(function (resolve, reject) {
      var request = indexedDB.open(name, version);
      request.onupgradeneeded = function () { makeStore(request.result, request.transaction); };
      request.onsuccess = function () { resolve(request.result); };
      request.onerror = function () { reject(request.error); };
    });
  }

  function everything(db, storeName) {
    return new Promise(function (resolve, reject) {
      var store = db.transaction(storeName, "readonly").objectStore(storeName);
      var keys = store.getAllKeys();
      var values = store.getAll();
      values.onsuccess = function () {
        resolve(keys.result.map(function (key, i) { return [key, values.result[i]]; }));
      };
      values.onerror = function () { reject(values.error); };
    });
  }

  // Puts each entry under its new key, unless that key holds something
  // already. Resolves true when every entry is now in place.
  function putMissing(db, storeName, entries) {
    return new Promise(function (resolve, reject) {
      var tx = db.transaction(storeName, "readwrite");
      var store = tx.objectStore(storeName);
      var clashed = false;
      entries.forEach(function (entry) {
        var existing = store.get(entry[0]);
        existing.onsuccess = function () {
          if (existing.result === undefined) store.put(entry[1], entry[0]);
          else clashed = true;
        };
      });
      tx.oncomplete = function () { resolve(!clashed); };
      tx.onerror = function () { reject(tx.error); };
    });
  }

  function deleteDatabase(name) {
    return new Promise(function (resolve) {
      var request = indexedDB.deleteDatabase(name);
      request.onsuccess = request.onerror = request.onblocked = function () { resolve(); };
    });
  }

  async function moveDatabase(oldName, newName, version, storeName, makeStore, renameKey) {
    var old = await openExisting(oldName);
    if (!old) return;
    var entries = old.objectStoreNames.contains(storeName) ? await everything(old, storeName) : [];
    old.close();
    if (entries.length) {
      var fresh = await openOrCreate(newName, version, makeStore);
      var moved = await putMissing(fresh, storeName, entries.map(function (entry) {
        return [renameKey(entry[0]), entry[1]];
      }));
      fresh.close();
      if (!moved) return;
    }
    await deleteDatabase(oldName);
  }

  // The folder a reader chose on their own computer: a database holding
  // the browser's handle to it. Its files stay where they are.
  function moveChosenFolder() {
    return moveDatabase("dewmini-fs", "notebook-fs", 1, "kv", function (db) {
      db.createObjectStore("kv");
    }, function (key) { return key; });
  }

  // Files kept by Pyodide's IndexedDB file system, which names its database
  // after the folder Python mounts it at, and keys each file by its path
  // there. The shape is Emscripten's IDBFS: DB_VERSION 21, store FILE_DATA,
  // an index on timestamp.
  function moveIdbfsFiles() {
    return moveDatabase(OLD_MOUNT, NEW_MOUNT, 21, "FILE_DATA", function (db, tx) {
      var store = db.objectStoreNames.contains("FILE_DATA")
        ? tx.objectStore("FILE_DATA")
        : db.createObjectStore("FILE_DATA");
      if (!store.indexNames.contains("timestamp")) {
        store.createIndex("timestamp", "timestamp", { unique: false });
      }
    }, function (key) {
      return typeof key === "string" && (key === OLD_MOUNT || key.indexOf(OLD_MOUNT + "/") === 0)
        ? NEW_MOUNT + key.slice(OLD_MOUNT.length)
        : key;
    });
  }

  // Copies a folder in the browser's own storage, file by file. A file
  // already there at the same size counts as copied, so a move that stopped
  // partway carries on where it stopped. Resolves true when nothing clashed.
  async function copyFolder(from, to) {
    var clean = true;
    for await (var [name, handle] of from.entries()) {
      if (handle.kind === "directory") {
        clean = (await copyFolder(handle, await to.getDirectoryHandle(name, { create: true }))) && clean;
        continue;
      }
      var file = await handle.getFile();
      var target = null;
      try { target = await to.getFileHandle(name); } catch (absent) { target = null; }
      if (target) {
        if ((await target.getFile()).size !== file.size) clean = false;
        continue;
      }
      target = await to.getFileHandle(name, { create: true });
      var writer = await target.createWritable();
      await writer.write(file);
      await writer.close();
      if ((await target.getFile()).size !== file.size) throw new Error(name + " did not copy whole");
    }
    return clean;
  }

  // Resolves to the name of the folder the Notebook should open: the new
  // one, unless the copy failed, when the old one still holds everything.
  async function moveBrowserFolder() {
    if (!navigator.storage || typeof navigator.storage.getDirectory !== "function") return "notebook";
    var root = await navigator.storage.getDirectory();
    var from;
    try {
      from = await root.getDirectoryHandle("dewmini");
    } catch (absent) {
      return "notebook";
    }
    try {
      var to = await root.getDirectoryHandle("notebook", { create: true });
      if (await copyFolder(from, to)) await root.removeEntry("dewmini", { recursive: true });
      return "notebook";
    } catch (err) {
      console.warn("Notebook: could not move your files to their new folder; using the old one", err);
      return "dewmini";
    }
  }

  var filesMoved = null;

  /* Called by notebook-fs.js before it opens any of the three. Resolves to
   * { browserFolder }, the folder in browser storage to open; whatever
   * fails is left where it was and logged, and never stops the Notebook. */
  globalThis.dewlabMoveOldFiles = function () {
    if (!filesMoved) {
      filesMoved = Promise.all([
        moveBrowserFolder().catch(function (err) {
          console.warn("Notebook: could not move your files to their new folder", err);
          return "dewmini";
        }),
        moveChosenFolder().catch(function (err) {
          console.warn("Notebook: could not move your chosen folder to its new name", err);
        }),
        moveIdbfsFiles().catch(function (err) {
          console.warn("Notebook: could not move your stored files to their new name", err);
        }),
      ]).then(function (results) { return { browserFolder: results[0] }; });
    }
    return filesMoved;
  };
})();
