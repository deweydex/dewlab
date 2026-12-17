# To Do

Work that has been planned and not done. Delete a line when it is finished, or
when it is no longer wanted.

## Bugs Found in December 2026

- [ ] **`python3 -m pytest` stops before running a test.** `test_map.py` and
      `test_downloads.py` are in both `tests/build/` and `tests/e2e/`. Rename
      one of each pair.
- [ ] **`check.py tutorials/<id> --pr` leaves out the course file**, so a new
      tutorial arrives on no course. It also titles the pull request "Update".
- [ ] **`planning/topic-map/inventory.py` crashes**: line 13 has a path from
      another computer.
- [ ] **`check.py` says "No problems" to a page whose links go nowhere** or whose
      picture has no `alt`. The build then refuses the page.
- [ ] Comments that point at nothing: `dev/report_patterns.py` (lines 11 and
      148), `builder/finding.py` (line 1003), `tests/e2e/test_cell_report.py`
      (line 1).
- [ ] `tutorials/four-questions` tells the reader to press **reset** where it
      means **Clear**.

## Decisions

- [ ] Reset and Clear: on a tutorial page **Clear** deletes the student's code,
      and in the Notebook it clears the output. Should one of them be renamed?
- [ ] Should a tutorial with `status: draft` show in a local build? It does not
      today.
- [ ] Summer 2027: delete `compose/old-names.js`, the `<script>` tag that
      loads it in `compose/notebook.html` and `compose/workspace.html`,
      `oldNamesMoved()` in `compose/notebook-fs.js` and
      `tests/e2e/test_old_names.py`. They move work saved under the
      Notebook's first name (dewmini) to its new one, and by then every
      student will have opened the Notebook since. Keep reading the old
      `.py` header and `.ipynb` key: files on readers' computers last longer.
- [ ] The published `notebook.zip` starts Python from the internet the first
      time, because `deploy.yml` does not fetch Pyodide; the Notebook page and
      `docs/NOTEBOOK_AND_WORKSPACE.md` say so. To make it work with no internet
      at all, fetch Pyodide in `deploy.yml` (about 30 MB more, in the folder and
      again in the zip), then change both sentences back.

- [ ] `WA-LO12` (code generators): mark it out of scope, or write a page. The
      map already leaves it out.
- [ ] Retire the topic tree, the pair game and the topic editor, now that the
      topic map is live? Most of `planning/curriculum/review/` could go with them.
- [ ] The Dewey Track: answer issue #353, and decide when the track leaves beta.
      Its ids can change freely until then.
- [ ] The team project: how can a teacher see one person's part in a group mark?

## Tutorials and Practice

- [ ] *How Wrong Are We?* (Simulation): plot the spread of many dart runs, then
      bootstrap a mean from `life-expectancy.csv`.
- [ ] Integration by substitution, if it is still wanted.
- [ ] The area under a curve by rectangles, in `derivative-rules`.
- [ ] Eigenvalues, Bayes and distributions. Problems are ready in the
      `deweydex/Mathematics` worksheets `07c`, `08a` and `08b`, with answers in
      the PDFs. No tutorial teaches these yet.
- [ ] A page on graphs and trees, before `where-chains-lead`.
- [ ] Optional: PageRank on a larger graph; problems written by students.
- [ ] Glossary files for 18 Painting pages.

## The Zen of Slashes and Surds

- [ ] After a class has used it: are the steps small enough? Does the calm check
      help? Do readers switch notation?
- [ ] Add the *Exponent Rules: Discovery Worksheet* to `everlearning`.
- [ ] Optional: a cell that makes a new practice problem on each run.

## Pictures

| Page | Picture |
|---|---|
| `a-second-table-and-a-join` | One foreign key, with its values |
| `joining-two-real-tables` | Inner and left join as matched rows |
| `a-college-timetable` | Overlapping sessions on a time line |
| `a-model-that-corrects-itself` | The perceptron: nine inputs, weights, bias, threshold |
| `objects-inside-objects` | UML: inheritance beside "has a" |
| `a-page-that-reads-from-a-database` | The path from page to table and back |
| `planning-a-site` | A site map and a rough wireframe |
| `counting-carefully` | Orderings grouped into combinations |
| `repeating-yourself` | Sigma notation beside a loop |
| `logic-and-truth` | De Morgan's laws as shaded regions |
| `how-we-got-here` | From hardware up to a readable language |
| `when-a-queue-never-clears` | Arrivals, queue, server, departures |
| `undoing-it` | The unit square and its area |
| `solving-systems` | Three planes meeting |
| `what-are-the-chances` | A two-way table of aces and hearts |
| `venn-diagrams` | Set symbols beside the regions they name |

- [ ] A cell that draws a student's own ER diagram from their database. It needs
      `FOREIGN KEY` declared from `designing-a-table-before-you-build-it` on.

## Tools

- [ ] Run `dev/normalise_svg.py` over the committed pictures in CI, and test the
      contrast of their text in all four themes; or drop the idea.
- [ ] Move to Pyodide 314, which brings Python 3.14 and pandas 3. Read the
      tutorials that use pandas against pandas 3 before switching. The release
      is named once, in `assets/pyodide-setup.js`. In 314 `sqlite3` is part of
      Python, not a package to load, so the package lists in
      `assets/pyodide-engine.js`, `assets/tutorial-runtime.js` and
      `compose/notebook.js` change. The glossary check's pins and its Python
      version move with it, and so do `SHIPPED` in `builder/pyodide.py` and
      the numpy and pandas pins in `requirements-dev.txt` (pandas 3).
