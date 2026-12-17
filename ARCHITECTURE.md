# Architecture

Which file does what, for anyone changing the code. To write a tutorial, read
[`docs/WRITING_TUTORIALS.md`](docs/WRITING_TUTORIALS.md). The reason for a piece
of code is in the comment beside it, or in the pull request that added it
(`git blame`).

## The Four Programs

dewlab has no server and no database.

| Program | Where it runs | What it does |
|---|---|---|
| The build: `build.py`, `builder/` | Your machine, and GitHub on every push to `main` | Turns the markdown into a static site in `site/` |
| The page runtime: `assets/tutorial-runtime.js` | The reader's browser, on every page the build writes | Panels, cells and saved work; starts Python (Pyodide) through `assets/pyodide-engine.js` |
| The page editor: `assets/inpage-edit.js` | An author's browser, after **Edit this page** | Sends changes to GitHub as a pull request |
| The Notebook and the Workspace: `compose/` | The reader's browser, on pages of their own | Python, SQL and small websites, with no tutorial attached |

## Rules That Break Things

| Rule | If you miss it | What catches it |
|---|---|---|
| **Never rename a tutorial's id, a cell's id, or a key under [Saved in the Browser](#saved-in-the-browser)** | **Readers lose their saved work** | Nothing |
| [Rebuild `assets/vendor/`](#vendored-files) after changing the runtime, a file it imports, or `vendor-src/` | Downloaded pages run the old code | CI: `standalone-bundle-is-current` |
| Add every file in `assets/` that the Notebook or the Workspace uses to `NOTEBOOK_ASSET_FILES` in `builder/downloads.py` | None of the downloaded Notebook's buttons work | `tests/build/test_downloads.py` |
| Give each new call into Python [both paths](#a-page-in-the-browser) | The feature fails in a downloaded page | The browser tests that run both |
| Give every test file a name no other folder in `tests/` uses | `python3 -m pytest` stops before the first test | Nothing: CI runs the folders apart |
| Name a new Pyodide release in `assets/pyodide-setup.js`, and change the Python version in CI's `glossary-python` job to the one it ships | The glossary check runs a different Python from the pages | `tests/test_pyodide_source.py`, for a release named anywhere else; nothing for CI's Python |
| Keep `assets/dewlab_tools.py` from importing `tutorial_tools`: what only a tutorial page asks for goes in `tutorial_tools.py` | The general tools cannot leave dewlab with the engine | `TestTheTwoModules` in `tests/test_tutorial_tools.py` |
| Move numpy and pandas in `requirements-dev.txt` only with the Pyodide release, to what it ships (`SHIPPED` in `builder/pyodide.py`) | CI checks the solutions against a pandas no student runs | `tests/test_pyodide_source.py` |
| Name a new Python file every page needs in `TOOLS_FILES` in `assets/pyodide-setup.js` | Pages write only the files named there, so `import tutorial_tools` fails | `tests/test_pyodide_source.py` |
| Match the options in `.github/ISSUE_TEMPLATE/report.yml` to `_REPORT_KIND_ERROR` and `_REPORT_KIND_WRONG` in `builder/main.py` | A report opens with no kind chosen | `tests/build/test_site.py` |
| Keep `join_parts()` in `builder/downloads.py` and `assets/downloads.js` the same | Downloads come out broken | `tests/e2e/test_downloads.py` |
| Add a new fence that belongs to a cell to `ATTACHED` in `source_map.py` and `LABELS` in `assets/inpage-cell.js` | The page editor leaves the fence out of its cell | Nothing |

## Where to Start

### A Feature of a Page

Build functions are in `builder/main.py`, browser functions in
`assets/tutorial-runtime.js` and Python functions in `assets/dewlab_tools.py`,
unless another file is named. `assets/tutorial_tools.py` holds the Python only
a tutorial page asks for: `run_cell_report()`, `compare()` and the toolkit. It
is also the module a cell imports, and re-exports everything in
`dewlab_tools.py`, which never imports it.

| Feature | Build | Browser | Python |
|---|---|---|---|
| Cell | `parse_cell()`, `render_cell()` | `buildCells()`, `runCell()` | `run_cell()`, and `tutorial_tools.run_cell_report()` |
| SQL cell | as a cell | as a cell | `_run_sql_cell()` |
| Hint that waits | `parse_hint()`, `render_staged_hint()` | `noteAttempt()`, `triggerHolds()`, `maybeRevealHint()` | `tutorial_tools.run_cell_report()` |
| Solution, inputs, comparison | `parse_solution()`, `parse_inputs()` | `initCompare()`, `compareCell()` | `tutorial_tools.compare()` |
| Prediction | `parse_predict()`, `render_predict()` | `notePrediction()` | |
| Question | `parse_question()`, `render_question()` | `buildQuestions()`, `revealAnswer()` | |
| `input()` | `parse_typed()` | `input-wait.js` | `_Stdin` |
| Text box, menu, slider | | `cell-widgets.js` | `text_input()` and the others in `__all__` |
| Worlds | `world_spans()`, `place_worlds()` | `initWorlds()`, `applyWorld()` | |
| Choose your project | `project_spans()`, `place_projects()` | `projects.js` | |
| Challenge | `render_challenge()` | `initChallenges()`; `openChallengeFromAddress()` in `notebook.js`; `takeChallengeFromAddress()` in `workspace.js` | |
| Site editor | `render_site_editor()` | `buildSiteEditors()`, `site-relay.js` | |
| Full-stack cell | `render_app_cell()` | `buildAppCells()`, `queryRows()` | `_query_rows()` |
| Toolkit | `toolkit_for()` | `loadToolkit()`, `renderToolkitLine()` | `_load_toolkit()` |
| Dataset | `read_dataset()`, `check_datasets()` | | `load_csv()`, `load_text()` |
| Reference panel | `own_glossary()`, `cumulative_glossary()` | `initReference()`, `renderReference()` | |
| Look up a selection | | `initReferenceLookup()` | |
| Definitions on hover | | `term-definitions.js` | |
| My words | | `my-words.js` | |
| Highlights, My Notes | `write_all_notes_page()` | `createHighlight()`, `my-notes.js` | |
| A reader's own cells | | `initCustomCellsSection()` | |
| Completion and help in a cell | | `jediCompletions()`, `hoverDoc()`, `vendor-src/codemirror-entry.js` | |
| Report links | `report_doors_links()`, `report_issue_url()` | `updateCellReportLinks()` | |
| Versions of a tutorial | `versions_of()`, `version_manifest()` | `initVersionsSection()` | |
| Course chosen by the reader | `write_routes()` | `initCourse()`, `drawCourseChrome()` | |

`planning/feedback.yaml` turns the report links off on every page.
`site.yaml` names the repository they open issues in.

### Anything Else

| To change | Start in |
|---|---|
| What a cell can call | `__all__` in `assets/dewlab_tools.py`, then the list in `docs/WRITING_TUTORIALS.md` |
| How output looks: tables, charts, error messages | `assets/dewlab_tools.py`, which has unit tests |
| Styles, settings, panels | `assets/tutorial-style.css`, `assets/shell.html`, `assets/tutorial-runtime.js` |
| How a page sits inside another site, such as Moodle | The framing script at the top of `assets/shell.html`; "Embedded" in `tutorial-style.css` |
| The home page, About and the other site pages | `pages/`; `write_page()` in `builder/main.py` |
| Search | `write_search_index()` in `builder/finding.py`; `assets/search.js`; `assets/search-words.js` for what counts as a match |
| The topic map | [`map/README.md`](map/README.md); `map_data()` in `builder/finding.py`; `assets/map.js` |
| The topic tree, the knowledge map | `tree_data()` and `render_knowledge_map()` in `builder/finding.py`; `assets/tree.js` |
| Courses and old addresses | `courses/`; `write_course_page()` and `write_redirects()` in `builder/main.py` |
| Who publishes the site: the repository behind the report links, the licence link, "Edit this page" and the pair game, and where `/dewmark/` leads | `site.yaml`, read by `site_settings()` in `builder/main.py` and nowhere else |
| What `check.py` reports | `check.py`; `builder/solutions.py` runs the solutions |
| A page's downloads | [Downloads](#downloads) |

## The Build

| File | What it holds |
|---|---|
| `build.py` | The command. `import build` gives you `builder.main` |
| `builder/main.py` | Reading a page, rendering it, courses and navigation, `build()` |
| `builder/finding.py` | The topic tree, the topic map, and the search and reference indexes |
| `builder/downloads.py` | Pages, series, courses and the Notebook to keep |
| `builder/solutions.py`, `builder/solution_runner.py` | Running solutions, for `check.py` |
| `builder/serve.py` | The preview for `build.py --serve` |
| `builder/config.py` | `cfg`: every path, and the build's switches. Tests point it at a temporary folder |
| `source_map.py` | Which part of the markdown each block of a page came from |

Each page goes through these steps:

1. `split_frontmatter()` reads the fields at the top.
2. `extract_blocks()` and `extract_math()` replace each fence and formula with a
   placeholder, so that Markdown leaves them alone.
3. `to_html()` converts the rest.
4. `place_blocks()` and the other `place_` functions put each block back.
5. `courses()` and `place_tutorials()` find where the page sits;
   `versions_of()`, `practice_pairs()`, `mixed_practice()` and `context_pages()`
   find the pages that go with it.
6. `resolve_links()` and `resolve_assets()` turn `tutorial:` links and file
   names into addresses.
7. `write()` fills `assets/shell.html` and adds the [manifest](#the-manifest).

A tutorial lands at `site/tutorials/<id>.html`, and a frozen release at
`site/tutorials/<id>/v<version>.html`.

`python3 build.py` also adds the source map: `data-md="START:END"` on each
block, for the page editor. `--no-source-map` leaves it out, and so does calling
`build()` from code. Where the map would change how a page reads, the page gets
none.

### The Manifest

A block of JSON in each page, `#dewlab-manifest`. `write()` writes it and
`readManifest()` reads it.

| Key | What it holds |
|---|---|
| `id`, `slug`, `version`, `courses` | Which page this is |
| `legacy` | The page's older saved-work key, if it had one |
| `cells` | Each cell's `id`, `code` and `hint`, and any `expect`, `name`, `type`, `solution`, `inputs`, `guess`, `typed`, `tests` or `predict` |
| `siteEditors`, `appCells` | Their panes |
| `packages` | Python packages to load as the page starts. Default: numpy, pandas, matplotlib. Any other a cell imports loads before it runs |
| `needsSqlite`, `math` | Whether to load SQLite, and KaTeX |
| `toolkit` | The toolkit cells of earlier pages, from the first course that has any |
| `glossary`, `notes`, `mathBasics`, `pythonBasics` | The Reference panel. `glossary` follows the first course that lists the page |
| `datasets`, `versions` | The page's datasets and releases |
| `assetBase`, `assetVersions`, `dataBase` | Where its files are |
| `edit` | The repository `site.yaml` names, the markdown file, its git blob, and the page editor's files |
| `standalone`, `toolsSources`, `dataIndex`, `dataFiles` | In a downloaded page only. `toolsSources` is each Python tools file, by name |

## A Page in the Browser

When a page opens, the end of `assets/tutorial-runtime.js` runs, in order:

1. `migrateStorage()` renames saved work kept under an older key.
2. `buildCells()`, `buildQuestions()`, `buildSiteEditors()` and
   `buildAppCells()` put the editors in place.
3. `restoreSaved()` brings back the reader's work.
4. `ensureBooted()` starts Pyodide, if the page has a cell.

**Run** calls `runCell()`, then `executeCell()`, which asks the engine's
`runCellReport()` for `tutorial_tools.run_cell_report()` and saves the result.

Every call into Python goes through `assets/pyodide-engine.js`, the engine the
Notebook uses too. `configurePython()` tells it about the page once, from the
manifest. The engine has two paths:

| | On the site | In a downloaded page |
|---|---|---|
| Python runs in | A Web Worker, `assets/pyodide-worker.js` | The page itself |
| The engine's call is | `workerRequest("…")` | A function whose name ends in `MT` |
| **Stop** | Works | Not available |
| `input()` asks in | A box under the cell | The browser's own dialog |
| The toolkit is | The reader's saved functions, or the reference | The reference |

**Stop** and `input()` need the page to be cross-origin isolated, which
`coi-serviceworker.js` arranges by reloading the first page a reader opens.

### Saved in the Browser

Everything is in `localStorage` unless the table says otherwise.

| Key | What it holds |
|---|---|
| `dewlab:progress:<id>` | A page's cells, outputs, notes and highlights |
| `dewlab:custom-cells:<id>` | Cells the reader added |
| `dewlab:world:<id>`, `dewlab:projects:<id>` | The world, and the projects opened |
| `dewlab:version:<id>`, `dewlab:versions-follow` | Which release to show |
| `dewlab:my-words`, `-marks`, `-sort` | My words |
| `dewlab:course`, `dewlab:toolkit-mode` | The course being followed; whose toolkit to load |
| `dewlab:texture` | Appearance settings, shared with the Notebook and the Workspace |
| `dewlab:editor:token` | An author's GitHub token |
| `notebook:notebooks:v1`, `notebook:notes` | The Notebook's cells and notes |
| `workspace:sites:v1` | The Workspace's sites |
| IndexedDB `notebook-fs`; browser storage folder `notebook`, at `/mnt/notebook` | The Notebook's files |

The other `dewlab:` and `notebook:` keys hold settings.

Until December 2026 the Notebook and the Workspace were called *dewmini* and
*dewmini web*, and kept all of this under those names. `compose/old-names.js`
moves a browser's work to the new names the first time each page opens, and
deletes nothing old until its copy is in place. It goes once every student has
opened both pages since (`planning/TODO.md`). Files saved then keep the old
name inside them, so the Notebook still reads a `.py` that begins
`# dewmini export` and a `.ipynb` whose cells keep their kind under `dewmini`.

### Downloads

The site stores each repeated piece once, because whole copies passed GitHub
Pages' 1 GB limit. The reader's browser joins the pieces.

| In `site/download/` | What it holds | Written by |
|---|---|---|
| `shared/` | The runtime, styles, fonts and Python tools | `split_into_parts()` |
| `parts/<id>.html` | One page, with a marker for each shared piece | `write_standalone()` |
| `<name>.json` | The list of files in a series or a course | `write_archive_manifest()` |
| `notebook/`, `notebook.zip` | The Notebook, with `serve.py` to open it | `write_notebook_bundle()` |

## The Page Editor

1. `begin()` in `assets/inpage-edit.js` asks for a token and fetches the
   markdown the page was built from.
2. `classify()` decides how each block is edited (below).
3. `save()` writes each changed block over its own range of the file and leaves
   the rest alone.
4. The first save opens a draft pull request. Later saves add commits to it.
   Saving is refused if the file on `main` has changed since the page was built.

| Kind | Blocks | Edited in |
|---|---|---|
| `rich` | A heading, paragraph, list or quote that `richSafe()` accepts | Milkdown's Crepe editor, in place |
| `cell` | A `python exec` or `sql exec` cell and the fences attached to it | A code editor, with the id locked |
| `source` | Display maths, HTML, images, ordinary code, and text Crepe would alter | A box of markdown |
| `locked` | Includes, other fences, and parts the build makes | Nothing |

A table's cells and a fold's contents are edited one at a time.

| File | What it does |
|---|---|
| `assets/github-client.js` | Every call to GitHub, to the repository the page's manifest names. The token needs `contents: write` and `pull requests: write` on it, and cannot merge |
| `assets/inpage-markdown.js` | What the rich editor is given, and what comes back |
| `assets/inpage-cell.js`, `assets/inpage-table.js` | Cells; tables |
| `vendor-src/milkdown-entry.js` | Crepe without its stylesheet, so the page's own styles apply |

To show different text in Crepe, destroy the editor and make another, since it
reads its text once.

## The Notebook and the Workspace

| File | What it does |
|---|---|
| `compose/notebook.html`, `notebook.js` | The Notebook: tabs, cells, the Workbench, the Library and Settings |
| `compose/notebook-fs.js` | Its files, in a folder on the computer or in browser storage |
| `assets/pyodide-engine.js` | Its Python and SQL, and a tutorial page's: one engine for both, in a Worker, or on the page where there is no Worker |
| `assets/pyodide-setup.js` | Which Pyodide every page loads, the Python it runs as it starts, the Python files it writes beside the cells (`TOOLS_FILES`), and the loading of what a cell imports before it runs: shared with tutorial pages, the Worker and the Notebook's HTML download |
| `compose/js-cell-engine.js` | Its JavaScript cells, in a sandboxed frame. They cannot be stopped |
| `compose/data-catalogue.json`, `practice-bank.json` | What **Data** and **Practice** offer |
| `compose/workspace.html`, `workspace.js` | The Workspace: several sites, each with HTML, CSS and JavaScript |
| `assets/site-relay.js` | The live preview and console, shared by the Workspace, the Notebook and a tutorial's site editor |

The Notebook's Reference lists every tutorial's terms, from
`write_reference_index()`.

## Vendored Files

`assets/vendor/` is made from `vendor-src/` and committed, so that building the
site needs no Node.

| File | Made from |
|---|---|
| `codemirror.bundle.js` | `codemirror-entry.js`: the code editor |
| `milkdown.bundle.js` | `milkdown-entry.js`: the page editor |
| `katex.bundle.js`, `katex.min.css` | KaTeX: maths |
| `standalone.bundle.js` | `assets/tutorial-runtime.js` and every file it imports, as one script. A page opened from disk cannot load modules |
| `accessible-fonts.css`, `fonts/` | Lexend, OpenDyslexic and KaTeX's fonts |
| `coi-serviceworker.js` | Copied as it is |

To rebuild:

```sh
cd vendor-src
npm ci
npm run build
```

Commit what changes in `assets/vendor/`. To move to a new version of a library,
edit `package.json` and run `npm install` in place of `npm ci`. The rebuild
empties `assets/vendor/`, so fetch `assets/vendor/pyodide/` again if you keep a
copy there.
