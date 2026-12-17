# Contributing Code

How to set up, test and send a change to dewlab's code.
[`ARCHITECTURE.md`](ARCHITECTURE.md) says which file does what, and
[`docs/README.md`](docs/README.md) lists the guides for writing pages.
A change is accepted under the licence of the part it changes: MPL-2.0 for
the software, CC BY-NC-SA 4.0 for teaching material and MIT-0 for the code in
it ([`LICENSE.md`](LICENSE.md)).

## Set Up

You need Python 3.12 or later.

```sh
git clone https://github.com/deweydex/dewlab
cd dewlab
pip install -r requirements-dev.txt
python3 build.py --serve
```

The site opens at `http://localhost:8000`, for you only, until you press Ctrl-C.

| To | Run |
|---|---|
| See the site | `python3 build.py --serve` (leaves out the downloads) |
| Write the whole site to `site/` | `python3 build.py --clean` |
| Write it faster, without the downloads | `python3 build.py --no-standalone` |
| See every page and note as it is written | `python3 build.py -v` |
| Check one tutorial and run its solutions | `python3 check.py tutorials/<id>` |
| Check every page (two minutes, the first time) | `python3 check.py` |
| Run every solution and check nothing else | `python3 check.py --solutions` |
| Start a tutorial | `python3 new.py <id> "A title"` |
| Run the unit tests | `python3 -m pytest tests --ignore=tests/e2e -n auto` |
| Run the browser tests | `python3 -m pytest tests/e2e` |
| Check the Python for mistakes | `ruff check` |
| Rebuild what is generated | `python3 dev/generated.py --fix` |
| Rebuild the vendored files | [`ARCHITECTURE.md`](ARCHITECTURE.md#vendored-files) |

`site/` is never committed. `check.py` skips a page that ran clean last time and
has not changed; `--no-cache` runs every page, and `--refresh-cache` runs every
page and remembers the result.

<a id="tests"></a>
## Tests

The browser tests need three things, once:

```sh
pip install -r requirements-e2e.txt
python3 -m playwright install chromium
python3 dev/fetch_pyodide.py            # about 30 MB
```

Run the tests for what you changed. A browser file is in `tests/e2e/`.

| You changed | Run |
|---|---|
| A tutorial or a course | `python3 check.py tutorials/<id>` or `courses/<course>.yaml` |
| `builder/`, `source_map.py`, `check.py`, `new.py` | `python3 -m pytest tests/build -n auto` |
| `assets/dewlab_tools.py`, `assets/tutorial_tools.py` | `python3 -m pytest tests/test_tutorial_tools.py` |
| A script in `dev/` | The file in `tests/` named after it |
| Running a cell | `test_phase0_golden_path.py`, `test_cell_*.py`, `test_stop_button.py`, `test_autocomplete.py` |
| One kind of block | The file named after it: `test_predict.py`, `test_worlds.py`, `test_toolkit.py` |
| Saved work, versions, a reader's own cells | `test_saved_progress.py`, `test_versions.py`, `test_custom_cells.py` |
| Highlights, notes, words | `test_highlight_*.py`, `test_my_notes.py`, `test_my_words.py` |
| Panels, styles, page layout | `test_page_smoke.py`, `test_reference_panel.py`, `test_dismissible_panels.py`, `test_panel_resize_drag.py`, `test_contrast.py` |
| The page editor | `test_inpage_editor.py`, `test_inpage_editor_blocks.py` |
| The Notebook or the Workspace | `test_notebook.py`, `test_workspace.py`, `test_notebook_widgets.py`, `test_old_names.py` |
| The topic map, downloads, datasets | `test_map.py`, `test_downloads.py`, `test_loading_data.py` |

[`tests/MANUAL_CHECKLIST.md`](tests/MANUAL_CHECKLIST.md) covers what no test
can.

### Where a New Test Goes

| The test checks | Put it in |
|---|---|
| A script or module that runs without the build | `tests/`, in a file named after it |
| What the build writes | `tests/build/`, with the `repo` fixture from `helpers.py`, and `small_curriculum(repo)` if it needs topics |
| Anything that needs a browser | `tests/e2e/` |
| Something true of every page, such as contrast | The file that already owns it, such as `test_contrast.py` |

- Use the existing file for a feature, if it has one.
- Give a new file a name that no other folder in `tests/` uses. When a feature
  has a build test and a browser test, end the build test's name in `_build`.
- Make the small page the test needs. A test that reads the project's real
  pages is advisory.

### What May Stop a Pull Request

A test, a `fail()` in the build or a Problem in `check.py` may stop a pull
request only if a reader would otherwise find something broken. Say what would
break, in the test's docstring or in the message. An author's choice about their
own page never stops a build; the build does what it can and prints a `note()`.

Mark any other check `@pytest.mark.advisory`. CI reports it as a warning, and
`python3 -m pytest -m advisory` runs it. A check on the planning files goes in
the script that owns them.
[`docs/HOW_DEWLAB_THINKS.md`](docs/HOW_DEWLAB_THINKS.md#what-the-machine-holds-you-to)
lists the rules that are enforced.

## What Runs on GitHub

`dev/ci_scope.py` chooses the jobs from the files a pull request changes. A push
to `main`, or a change to the choosing itself, runs them all.

| Job in `tests.yml` | What it does | Runs when a pull request changes |
|---|---|---|
| `unit` | Unit tests, the build without its downloads, every solution, generated files | Anything but documents |
| `lint` | `ruff check` | Anything but documents |
| `glossary-python` | `dev/glossary_python.py --check`, on Python 3.13 | Anything but documents |
| `browser` | Eight browser test files that run no cell, on three machines | Pages, assets, the build, the Notebook, datasets or browser tests |
| `standalone-bundle-is-current` | Rebuilds `assets/vendor/` and compares | `vendor-src/`, or a script in `assets/` |
| `house-style` | Advisory tests, generated files, links between documents | Anything. Warns, and never fails |

Documents are `docs/`, `.claude/`, the `.md` files at the top, and `planning/`
except `planning/curriculum/` and `planning/feedback.yaml`.

| Other workflow | When | What it does |
|---|---|---|
| `deploy.yml` | A push to `main` | Builds and publishes the site |
| `browser-suite.yml` | Weekly | Runs every browser test, and opens an issue if one fails |
| `video-links.yml` | Weekly | Opens an issue listing videos that have gone |
| `report-patterns.yml` | Weekly | Opens an issue for a page with three reports, or a cell with two, in a fortnight |
| `label-report.yml` | A report arrives | Labels it with its page and kind |

The [`triage-report`](.claude/skills/triage-report/SKILL.md) skill says how to
work a report.

<a id="scripts"></a>
## Scripts in `dev/`

Run one with `python3 dev/<name>`. Each script says more at its top.

| Script | What it does | When you need it |
|---|---|---|
| `generated.py` | Says which generated files are out of date; `--fix` rewrites them | After changing a cell, a `covers:` line or a topic |
| `curriculum_map.py`, `build_topic_game.py`, `build_topic_editor.py`, `pair_results.py` | Write one generated file each | `generated.py` runs them |
| `check_doc_links.py` | Finds links and file names in documents that point at nothing | After editing a document |
| `glossary_python.py` | Checks glossary entries against Python, and writes their signatures | After editing a glossary, with Python 3.13 |
| `term_uses.py` | Lists earlier terms a page could mark; `--check` finds marks with no definition | After building, when marking terms |
| `datasets.py` | Compares each dataset with its source; `--refresh <name>` updates it | Before a term, or when data has changed |
| `daylight.py`, `book_counts.py` | Remake the daylight and book datasets | When those datasets change |
| `from_notebook.py` | Turns Jupyter notebooks into tutorials: `from_notebook.py *.ipynb --year 2026-2027` | When material arrives as notebooks |
| `strip_submission.py` | Makes marking copies of students' work | See [`docs/MARKING_COPIES.md`](docs/MARKING_COPIES.md) |
| `graphics/`, `normalise_svg.py` | Draw and recolour pictures | See [`docs/PICTURES.md`](docs/PICTURES.md) |
| `map_layout.py` | Lays out the topic map | See [`map/README.md`](map/README.md) |
| `apply_topic_edits.py` | Writes the topic editor's export into the curriculum files | See [`topic_editor/README.md`](topic_editor/README.md) |
| `draw_topic_graph.py` | Draws the topic graph as one page: `draw_topic_graph.py out.html` | To see the graph |
| `fetch_pyodide.py` | Downloads Pyodide | For the browser tests, an offline Notebook, or a school that blocks Pyodide's address |
| `check_video_links.py` | Asks YouTube about every linked video | Runs weekly |
| `label_report.py`, `report_patterns.py` | Label and group reports | Run on GitHub |
| `ci_scope.py`, `shard.py` | Choose the CI jobs; split the browser tests | Run on GitHub |

Scripts use Python's standard library where they can, so that GitHub can run
them with nothing to install.

## Comments and Documents

- Change a document in the same pull request as the thing it describes.
- Say what a file is for in a comment at its top.
- Comment a line only when its reason is not clear from the code. One or two
  lines are enough.
- Delete a comment or a sentence that is out of date. If you are not sure, check
  it against the code.
- Anything a student reads follows the
  [style guide](planning/PEDAGOGICAL_STYLE_GUIDE.md).

## Before You Open a Pull Request

1. Run `python3 check.py` on a tutorial or a course you changed.
2. For code, run the unit tests, `ruff check`, and the browser tests for what
   you changed.
3. Look at the site with `python3 build.py --serve`.
4. Read what you wrote as if you had never seen it.
5. In the description, say why, and what you chose against. GitHub keeps the
   project's reasons there.

A plan or an undecided question goes in an issue, a Discussion or
[`planning/TODO.md`](planning/TODO.md).
