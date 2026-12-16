# Writing Tutorials

How to write each part of a page. For a first page, start with
[`YOUR_FIRST_TUTORIAL.md`](YOUR_FIRST_TUTORIAL.md). For questions about teaching and writing,
see the [style guide](../planning/PEDAGOGICAL_STYLE_GUIDE.md).

| To… | See |
|---|---|
| Name, date or release a page | [The Page File](#the-page-file) |
| Add a practice page, a mixed set or a context page | [Page Kinds](#page-kinds) |
| Add code a reader can run, or only read | [Cells](#cells) |
| Attach a guess, a hint, an answer or cases to try | [Blocks](#blocks) |
| Ask a question without code | [Questions](#questions) |
| Offer a choice of setting, or of project | [Worlds and Projects](#worlds-and-projects) |
| Show HTML, CSS and JavaScript | [Web Editors](#web-editors) |
| Use the same code on several pages | [Sharing Code](#sharing-code) |
| Add a link, a picture, maths or a fold, or mark a term | [Prose](#prose) |
| Show a table, a plot, a slider or a sound | [What a Cell Can Call](#what-a-cell-can-call) |
| Put a page on a course, or add a dataset | [`COURSES_AND_DATA.md`](COURSES_AND_DATA.md) |
| Change a sentence in your browser | [`EDITING_A_PAGE.md`](EDITING_A_PAGE.md) |

When a page would not build, `python3 check.py tutorials/<id>` or
`python3 build.py` names the file and the fix, so most of those rules are left
out here.

## The Page File

A tutorial is a folder, `tutorials/<id>/`. Only the first file is required.

```text
tutorials/working-with-tables/
    working-with-tables.md              the tutorial
    working-with-tables-practice.md     its page of problems
    working-with-tables.glossary.yaml   the terms it introduces
    a-sorted-table.png                  a picture it shows
    v2026.08.24.1.md                    a past release
```

The folder's name is the tutorial's **id**: small letters, digits and hyphens,
and no other tutorial's. Every page in the folder starts with the id.

> **Never rename a folder once a class has used the page.** The id is the page's
> address, and every reader's saved work is stored under it.

### Frontmatter

```yaml
---
title: "Working With a Table"
year: "2026-2027"
version: 2026.08.24.1
---
```

| Field | Default | Meaning |
|---|---|---|
| `version` | required | The date of this release, and which one it is that day |
| `title` | the id, as words | The page's name, at the top and in the browser tab |
| `year` | none | The school year, for your records |
| `status` | `live` | See the next table |
| `worlds` | none | The settings a reader can choose: [Worlds](#worlds) |
| `projects` | none | The projects a reader can choose: [Projects](#choose-your-project) |
| `datasets` | none | The files in `data/` the page loads: [Datasets](#datasets) |
| `packages` | `[numpy, pandas, matplotlib]` | What loads as the page starts, in place of the default. Other libraries load when a cell imports them: [What a Cell Can Call](#what-your-cells-can-call) |
| `covers` | none | The [learning outcomes](#learning-outcomes) each section teaches |
| `practice_for`, `practice_across`, `context_for` | none | The tutorials this page belongs to: [Page Kinds](#page-kinds) |

| `status` | Built | On its course |
|---|---|---|
| `draft` | No, not even on your computer | No |
| `beta` | Yes, with a notice that it is a draft | No |
| `live` | Yes | Yes |
| `archived` | Yes, with a notice that it is retired | Under the course's Archive |

### Releasing a New Version

| Your change | What to do |
|---|---|
| Words only | Leave `version` as it is |
| What a cell does | Change `version` |
| A rewrite, while students are part way through | Keep the old release, as below |

1. Copy `<id>.md` to `v<old version>.md` in the same folder, unchanged.
2. Change `version` in `<id>.md`, and edit that file.

Readers get the newest `live` release, and can open an older one from a list on
the page. An older release cannot be downloaded.

<a id="curriculum-coverage"></a>
### Learning Outcomes

```yaml
covers:
  the-dot-product-first:
    covers: [PDP-LO4]
    touches: [MIT-6.3]
```

- The key is a section's anchor: its heading in small letters, with hyphens for
  spaces.
- `covers` lists outcomes the section teaches. `touches` lists outcomes it uses.
- The codes are in `planning/curriculum/outcomes.yaml`. An unknown code fails the
  pull request.
- Leave `covers` off practice, mixed and context pages.

<a id="page-templates"></a>
## Page Kinds

Possible uses of each kind of page are in the style guide's
[Page Shapes](../planning/PEDAGOGICAL_STYLE_GUIDE.md#page-shapes), and a page to
copy is in [`templates/`](templates/README.md).

| Kind | File in `tutorials/` | Frontmatter | In the course file |
|---|---|---|---|
| Tutorial, making task, project brief | `<id>/<id>.md` | | Its id, in a series |
| Closer look | `<id>/<id>.md` | | Its id, after the page it serves, on every course with that page |
| Practice page | `<id>/<id>-practice.md` | `practice_for: <id>` | Nothing (it follows its tutorial) |
| A second practice page | `<id>/<id>-practice-2.md` | `practice_for: <id>` | Nothing |
| Mixed set | `<id>/<id>.md` | `practice_across: [<id>, <id>]` | Its id, under `mixed:` |
| Context page | `<id>/<id>.md` | `context_for: <id>`, or a list | Nothing (it follows its tutorials) |

The build links a tutorial to its practice, mixed and context pages, and lists
the reader's surprises, so leave those out of the page.

**Tutorial**

A concluding reflection or [challenge](#challenge) can be useful where it
serves the learning. Neither is required.

**Closer look**

- Link to it from the note on a prediction, or from the sentence where the idea
  arises.
- Add its id to the `closer-looks` group in
  `planning/curriculum/topic-groups.yaml`.

<a id="practice-pages"></a>
**Practice page**

- Its title is the tutorial's, with " — Practice" added. Give a second page a
  title of its own.
- To offer a runnable worked answer and comparisons, use `solution` and
  `inputs` blocks. For mathematics by hand, a `dl-hint` or `dl-answer`
  [fold](#answers-and-hints) can make help or a worked answer available.
- You can identify a problem from an earlier page when that helps the reader.
- Where two solutions are useful, give them titles that explain their differences.
- Shared helper functions can avoid repetition; keep the code visible when
  seeing it again would help a learner.

<a id="context-pages"></a>
**Context page**

- Background a reader can do without: where an idea is used, its history, the
  deeper detail.
Misconceptions and related ideas can be explored wherever they make most sense
for the learner.

## Cells

Code the reader can edit and run. Cells on a page share their variables.

````markdown
```python exec
id: line-up-1
hint: What should happen to the total, once for each width?
def line_up(widths):
    total = 0
    return total

line_up([4879, 12104, 12756, 6792])
```
````

| Line | Default | Meaning |
|---|---|---|
| `id:` | required | The key the reader's work is saved under |
| `hint:` | none | One line of plain text behind the cell's **?** button |
| `name:` | none | A short label on the cell and in its error messages, with no `=` in it |
| `expect:` | none | A Python expression. Once it is true after a run, the cell shows no more [hints](#hint) |
| `tests:` | none | The cell these [tests](#tests-the-reader-writes) are for |
| `toolkit:` | `no` | `yes` loads the cell on [later pages](#toolkit-cells) too |

<a id="cell-ids"></a>

> **Never change an id once a class has used the page**, on a cell, a question or
> a web editor. Every reader loses the work saved under it.

- An id is unique on its page, in small letters, digits and hyphens. The usual
  one is the section's anchor and a number: `line-up-1`.
- In a [world](#worlds), the id ends with two hyphens and the world's key:
  `your-turn-1--planets`.

### SQL Cells

````markdown
```sql exec
id: cheap-products-1
SELECT product_name FROM product_tbl WHERE price < 5;
```
````

- All the SQL cells on a page share one database. A Python cell reaches it as
  `db`.
- A cell shows the result of its last statement: the rows of a `SELECT`, or how
  many rows changed.
- A SQL cell can have `predict` and `hint` blocks, and no others.

Name tables and keys the same way on every page:

| Thing | Rule | Example |
|---|---|---|
| Table | Singular, ending in `_tbl` | `product_tbl` |
| Primary key | The table's name and `_id` | `product_id` |
| Foreign key | The same name as the key it points to, directly under the primary key | `sale_tbl.product_id` |

A table made from a published CSV keeps the CSV's column names.

### Code to Read

Leave out `exec`, and the code is highlighted with no Run button.

````markdown
```python
for width in widths:
    total = total + width
```
````

## Blocks

A block is a fence attached to a cell. Write it after its cell, or start it with
`for: <cell id>`.

| Block | What the reader gets | For each cell |
|---|---|---|
| [`predict`](#predict) | A guess to write before running | One |
| [`hint`](#hint) | Help that appears after a few tries | Any number |
| [`solution`](#solution) | One way to do it, in a closed fold | Any number |
| [`inputs`](#inputs) | Cases to try, beside what a solution gives | One |
| [`typed`](#typed) | The lines `input()` reads when nobody can type | One |
| [tests](#tests-the-reader-writes) | A cell for writing tests of another cell | One |

A [challenge](#challenge) stands on its own.

### `predict`

A guess the reader writes before running the cell. Write it after the cell, and
the page shows it above.

````markdown
```predict
type: choice

Do the four planets reach round the Earth?

- Yes, easily
  - Four whole planets sounds like a lot of planet.
- Nearly, but not quite
  - This compares one planet's width with the Earth's.
- Not even halfway
```
````

| Line | Default | Meaning |
|---|---|---|
| `type:` | `choice` with a list, `text` without | `choice`, `number` or `text` |
| `tolerance:` | `0` | For a `number`, how far away still counts as the same |

- The text before the list is the question.
- An option starts with `-` at the left margin. An indented `-` under it is its
  note, which names the thinking behind that option.
- The reader also says how sure they are. *I'm not sure yet* opens the cell's
  first hint.
- After the run, the page shows the guess beside the output, and the note for
  the option chosen. A number is compared with the last number printed. Anything
  else is compared with the whole output or its last line, ignoring spaces.
Use predictions where comparing an expectation with an outcome helps the
reader understand something. There is no required number.

<a id="hints-that-wait-for-an-attempt"></a>
### `hint`

Help that appears under the cell after a few tries. For possible approaches to help, see
[Where Might Difficulties Arise?](../planning/PEDAGOGICAL_STYLE_GUIDE.md#stuck).

````markdown
```hint
after: 3 identical errors and 2 minutes
title: Some steps
1. Start a total at 0.
2. Add one width each time round.

**Think about:** which lines run once?
```
````

| Line | Default | Meaning |
|---|---|---|
| `after:` | `5 errors` | When the hint appears |
| `title:` | *Let's slow down a moment…* | The words on the fold |

| `after:` | Appears once |
|---|---|
| `5 errors` | Five runs have failed, in total |
| `3 identical errors` | Three runs in a row failed with the same error |
| `2 unchanged runs` | The reader has run the same code twice more |
| `8 runs` | The cell has run eight times |
| `2 empty results` | A SQL query has found no rows, two runs in a row |
| `2 minutes` | Two minutes have passed since the first run |
| `unsure` | The reader chose *I'm not sure yet* |
| `guess differed` | The reader's guess and the output were different |

- Join conditions with `and` or a comma. All of them must be true.
- The text is markdown. Indent code by four spaces.

### `solution`

One way to do the task, in a fold the reader opens.

````markdown
```solution
title: with what you've met so far
def line_up(widths):
    total = 0
    for width in widths:
        total = total + width
    return total
---
The loop adds one width each time round.
```
````

| Line | Default | Meaning |
|---|---|---|
| `title:` | *One way to do it* | The words on the fold |
| `needs:` | none | Files in `setup/`, with commas between, that run first and are not shown |

- Notes in markdown can follow a line holding only `---`.
- The comparison uses the first solution.
- `check.py` runs every cell in order, then each solution with the cell's inputs.
  A cell may fail. A solution may not. Each has twenty seconds.

### `inputs`

Cases to try, in a table under the cell.

````markdown
```inputs
guess: yes
line_up([4879, 12104])
line_up([])          # an empty list
line_up([-3, 3])     # a negative number
```
````

| Line | Default | Meaning |
|---|---|---|
| `guess:` | `no` | `yes` adds a column for what the reader expects |

- Each line is a Python expression: a call to the reader's function, or a name
  their cell makes. The words after `#` appear beside it.
- Include the edge cases: an empty list, zero, a negative number.
- **Compare with a solution** runs the reader's cell, then the solution on a
  copy. Rows that differ are marked "different", never wrong. With no solution,
  the button is **Try these on your code**.
- Use `guess: yes` from *Writing your own functions* onwards.

### `typed`

The lines `input()` reads in a comparison or in `check.py`, where nobody can type.

````markdown
```typed
seven
7
```
````

- Write one line for each `input()`, as a person would type it. A blank line
  between two others is an empty answer.
- Add one when a solution calls `input()`, or when a case does.
- Every case starts again from the first line.

### Tests the Reader Writes

A second cell, where the reader tests the first.

````markdown
```python exec
id: my-tests-1
tests: line-up-1
assert line_up([]) == 0
line_up([1, 2])
```
````

- Each line is an `assert` or an expression.
- The first cell needs an `inputs` block. Its button runs the reader's tests on
  their code and on the solution, then runs your cases.
- Use these from *Building reusable tools* onwards.

### `challenge`

Starter code the reader takes to the Notebook or the Workspace.

````markdown
```python challenge
# A running total that never goes below zero.
changes = [5, -3, -4, 6, -10, 2]
```
````

- `python challenge` opens in a new tab of the Notebook. `html challenge`,
  `css challenge` and `js challenge` open as a new site in the Workspace; fences
  side by side make one site.
- The tab or site is named after the page's id, and replaces nothing.

## Questions

A question the reader answers without code.

````markdown
```question
id: square-corner
type: multiple-choice
answer: 2

Which of these is a square corner?

- 45 degrees
  - Half a square corner, like the diagonal of a square.
- 90 degrees
  - A quarter of a whole turn, like the corner of a page.
```

```question
id: name-the-angle
type: fill-in-the-blank

An angle of 90 degrees is a {right|straight|acute} angle. A whole turn is {360} degrees.
```
````

| Line | Default | Meaning |
|---|---|---|
| `id:` | required | The key the answer is saved under |
| `type:` | required | `multiple-choice` or `fill-in-the-blank` |
| `answer:` | required for `multiple-choice` | Which option is the page's own, counting from 1 |

- Write options and notes as in a [prediction](#predict), with a note for every
  option. The page shuffles them.
- `{360}` is a box to type in. `{right|straight|acute}` is a menu, with the
  page's word first.
- Close the maths before a gap: `$5! = 5 \times$ {24}`.
- The reader is never marked, and can read the answer in the page's source. For
  an exam, use [dewmark](https://github.com/deweydex/dewmark).
- If running a cell would show the answer, use `predict`.

## Worlds and Projects

### Worlds

A choice of setting for the page's tasks. One world chosen well is enough to
start, and a page may offer several.

```yaml
worlds:
  planets: The planets of the solar system, measured by NASA.
  sea-floor: A submersible's dive. The numbers are made up.
```

````markdown
<div class="dl-world" data-world="planets">

How wide are the four giant planets together?

```python exec
id: your-turn-1--planets
giants = [142984, 120536, 51118, 49528]
```

</div>

<div class="dl-world" data-world="sea-floor">

How deep is the submersible after six drops?

```python exec
id: your-turn-1--sea-floor
drops = [540, 610, 580, 600, 590, 620]
```

</div>
````

- The page's own prose teaches in the first world.
- Each `<div>` and `</div>` is on a line of its own, with a blank line inside it.
- Variants side by side are one task. Each has its own cells and blocks, and
  everything outside them shows in every world.
- A task with no variant for the reader's world shows the first world's.
- For a world the reader makes up, write a variant with a neutral prompt and no
  solution.

### Choosing a Context

- Choose something a reader would wonder about: the width of a planet, the mass
  of a dinosaur, the depth of a wreck.
- Use real data and say where it is from, or say that it is made up.
- Explain the science in words the reader has. The point is the mathematics.

<a id="choose-your-project"></a>
### Projects

An optional choice of projects, which can include a project of the reader's own.

```yaml
projects:
  best-line:
    title: The best line through data
    question: How fast has life expectancy in Ireland been rising?
    make: the line that fits the data best
    maths: the slope of an error, set to 0
    data: Ireland's life expectancy, 1990 to 2019
  own:
    title: A project of your own
    question: Where does something you care about change fastest?
    make: a finder for your own numbers
    own: true
```

````markdown
<div class="dl-project" data-project="best-line">

## Project 1: The best line through data

How fast has it been rising?

</div>

<div class="dl-project" data-project="own">

## Project 2: A project of your own

What would you like to find?

</div>
````

| Field | Meaning |
|---|---|
| `title`, `question`, `make` | The words on the project's card. Give all three |
| `maths`, `data` | Two more columns in the table that compares the projects |
| `picture` | A picture for the card, in the tutorial's folder |
| `own: true` | The reader's own project, on a wide card under the others |

- Write one `<div>` for each project, in the same order, each opening with a `##`
  heading.
- Nothing after the projects may depend on a particular one.
- A project of the reader's own has a brief and an empty cell, and no solution.
- A project counts towards the page's progress once the reader runs a cell in it.

## Web Editors

### A Page the Reader Edits

HTML, CSS and JavaScript with a live preview.

````markdown
```html site
id: card-html
site: card
<p class="card">A card</p>
```

```css site
id: card-css
site: card
.card { border: 2px solid; padding: 1rem; }
```
````

| Line | Default | Meaning |
|---|---|---|
| `id:` | required | The key the reader's work is saved under |
| `site:` | required | The editor this part belongs to |

- Use any of `html site`, `css site` and `js site`, next to one another.
- HTML and CSS show in the preview as the reader types. JavaScript waits for
  **Run**.
- A slider changes the preview's width, for a page about layout.
- The preview cannot reach the rest of the page, or its database.

### A Page with a Database

The same editor, reading the database the page's SQL cells use.

````markdown
```html app
id: shop-html
app: shop
<ul></ul>
```

```js app
id: shop-js
app: shop
const rows = await dlQuery("SELECT product_name FROM product_tbl");
root.querySelector("ul").innerHTML =
  rows.map((row) => `<li>${row.product_name}</li>`).join("");
```
````

| Line | Default | Meaning |
|---|---|---|
| `id:` | required | The key the reader's work is saved under |
| `app:` | required | The editor this part belongs to |

- The `js app` part is required. `html app` and `css app` are optional.
- `root` is this editor's own part of the page.
- `dlQuery(sql, params)` runs one query and returns a list of rows. `params`
  fills any `?` in the SQL, so use it for anything a reader typed.

## Sharing Code

### Includes

Text or code that several pages share, kept in `setup/`.

````markdown
```python exec
id: setup
{{include: setup/load_readings.py}}
```

{{include: setup/when-a-cell-does-not-do-what-you-expect.md}}
````

- A `.py` file goes inside a cell or a solution. A `.md` file goes on a line of
  its own.
- An included cell runs again on every page that has it.

### Toolkit Cells

A function the reader writes on one page, ready on every later page of the
course.

````markdown
```python exec
id: toolkit-binary
toolkit: yes
def to_binary(n):
    """Return n in binary, as text."""
    ...
```

```python toolkit-reference
for: toolkit-binary
def to_binary(n):
    return bin(n)[2:]
```
````

- `toolkit-reference` is the finished version, which the page does not show. A
  cell that works as written needs none.
- A later page loads the reader's version of each function, or yours where
  theirs is missing, unfinished or fails. A downloaded page loads yours.
- A practice, mixed or context page also loads its own tutorials' toolkits.
- Put only definitions in the cell. Anything it prints is lost on later pages,
  and its imports are not shared.
- Write a stub as a `def` with a docstring and `...`.
- A later cell that uses the same name hides the function: `total = 0` hides
  `total()`.

## Prose

| To write | Write |
|---|---|
| A link to a tutorial | `[tables](tutorial:working-with-tables)` |
| A link to a section or a cell | `[tables](tutorial:working-with-tables#keeping-only-some-rows)` |
| A link to a file in the tutorial's folder | `[the starter](starter.html)` |
| Maths | `$x^2$`, or `$$x^2$$` on a line of its own |
| A price | `$5`, or `\$5` if it turns into maths |
| Struck-out text | `~~like this~~` |
| A tick box | `- [ ]` or `- [x]`. Ticks are not saved |
| A footnote | `[^1]`, anywhere but inside a fence |

### Images

```markdown
![A table sorted by date](a-sorted-table.png)
```

- Put the file in the tutorial's folder, and use its name alone. A sound or a
  video works the same way, with `src=`.
- Say what the picture shows. Leave the brackets empty for decoration, and give
  an `<img>` tag an `alt`.
- A wide picture shrinks to fit, so keep one with labels under 560 pixels wide.
- An SVG takes the page's colours: [`PICTURES.md`](PICTURES.md).

<a id="answers-and-hints"></a>
### Folds

```html
<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. The first thing to find.
2. What you can do once you have it.

**Think about:** why the first step comes first.

**Try this next:** a problem the same steps solve.

</details>
```

| Class | Use it for | Usual title |
|---|---|---|
| `dl-hint` | Steps, ending with a question and a related problem | stuck? here are some steps |
| `dl-answer` | An answer beside its problem, or a line-by-line walk | answer; What each line does |
| `dl-why` | One choice the page made, and the alternative | Why this way? |

Start `<details>` at the left margin, with a blank line after it and before
`</details>`.

### Marking a Term

| Write | When | What the reader sees |
|---|---|---|
| `*binary search*` | The page that introduces the term, at its first use | Italics, with the definition on hover |
| `***binary search***` | The same, for a term that should stand out | Bold italics, with the definition |
| `*binary search*{.term}` | A later page, at its first use | Plain text, with the definition |

- Mark ideas only. A function's name is code, and a formula is maths.
- Mark a word only where it has that meaning. "Set a seed" is not a set.
- A very common term is marked on the page that introduces it and the next three.
- The definition comes from the page's
  [glossary file](../planning/REFERENCE_PANEL.md#the-glossary-file), which the
  `tutorial-glossary` skill writes. Update it when you add or remove a term.

After `python3 build.py`:

| Command | Lists |
|---|---|
| `python3 dev/term_uses.py <id>` | Terms the page uses and does not mark |
| `python3 dev/term_uses.py --check` | Marks that show nothing |
| `python3 dev/term_uses.py --common` | The very common terms on each course |

### Notes in the Reference Panel

A story or a piece of history, kept out of the page and shown in the panel.

```html
<aside class="dl-note" id="row-note-zero">

**An argument about 0.** In 1982 Edsger Dijkstra asked where counting starts.

</aside>
```

<a id="what-your-cells-can-call"></a>
## What a Cell Can Call

Every cell can use these, and `numpy`, `pandas` and `matplotlib`, without an
import.

A cell can also import any other library Pyodide ships, such as `scipy`,
`sympy`, `statsmodels`, `sklearn` (scikit-learn) or `networkx`: Pyodide's
[list](https://pyodide.org/en/stable/usage/packages-in-pyodide.html) has them
all. The library loads the first time a cell imports it, and the page says
"Loading scipy…" while it does. That first import is a download (scipy is
16 MB, sympy 4.5 MB), so a page that needs one in its first cell can list it
under `packages`, with numpy, pandas and matplotlib, to load it as the page
starts. A library Pyodide does not
ship, such as seaborn or plotly, cannot be imported here. The build runs your
solutions in its own Python and skips any whose imports it lacks, so add a
library a page uses to `requirements-dev.txt` for CI to check them, at the
version Pyodide ships where that installs.

| Function | What it does |
|---|---|
| `show(*values, label=None)` | Shows values in the middle of a cell |
| `show_table(frame, max_rows=20, caption=None)` | Shows a DataFrame as a table |
| `run_query(conn_or_path, sql, params=None, max_rows=20, caption=None)` | Runs SQL on a database or a database file, and shows the result |
| `await load_csv(name)` | Loads a file from `data/`, or a web address, as a DataFrame |
| `await load_text(name)` | Loads a text file the same way |
| `play(samples, rate=8000, label=None)` | Plays a sound: numbers from -1 to 1, up to 60 seconds |
| `text_input(label, value="")` | A text box |
| `dropdown(label, options, value=None)` | A menu |
| `slider(label, low, high, step=None, value=None)` | A slider. Each move runs the cell again |
| `button(label, on_click)` | A button, in a downloaded page only |
| `image_input(label)` | A picture chooser, in a downloaded page only |

- Read a control with `.value`. A control keeps its value when the cell runs
  again.
- On the site, let a reader act with a box, a menu or a slider, and the cell's
  own Run button.
- `input()` waits for the reader to type, as in a terminal.

### Sliders

```python
amp = slider("Amplitude", 0.0, 3.0, value=1.0)
x = np.linspace(0, 4 * np.pi, 300)
plt.plot(x, amp.value * np.sin(x))
plt.ylim(-3.2, 3.2)
```

- Keep the cell quick: a plot and a line or two of arithmetic.
- Fix the axes, as `plt.ylim` does here. Otherwise they rescale with every move.
- The slider sits above the cell's output.
- A run started by a slider does not count towards hints or predictions.

### Plots

- A figure shows without `plt.show()`. Add it to place a figure between two
  prints.
- A `FuncAnimation` plays as a moving picture when it is the cell's last line, or
  is passed to `show()`. Keep it to a few dozen small frames.

### Datasets

Declare every file from `data/` that the page loads:

```yaml
datasets: [life-expectancy]
```

```python
frame = await load_csv("life-expectancy.csv")
```

- A live dataset comes from its source each time. If the source does not answer,
  the page loads the copy saved in `data/`. A line under the cell says which.
- Take the numbers in your prose from the saved copy, and give its date:
  `{{snapshot: life-expectancy}}`.
- In code, choose a fixed year, such as `df.year == 2023`. The latest year
  changes.
- A web address works when its website lets other sites read the file.
- To add a dataset, see [Datasets](COURSES_AND_DATA.md#datasets).

## Before You Open a Pull Request

1. Run `python3 check.py tutorials/<id> --no-pr`, and fix every **Problem**.
2. Run `python3 build.py --serve`, which also checks the page's links. Open the
   page, try the cells and verify the examples, calculations and answers.
3. Read the page from a learner's perspective, using the guide's
   [reflection questions](../planning/PEDAGOGICAL_STYLE_GUIDE.md#checklist).

[`CHECK_YOUR_WORK.md`](CHECK_YOUR_WORK.md) has the rest.
