# The Notebook and the Workspace

Two empty pages for your own work. Both are on the home page, and you do not
need to install anything.

| Page | Use it for |
|---|---|
| The [Notebook](https://deweydex.github.io/dewlab/compose/notebook.html) | Python, to try an idea, solve a problem or keep a small project |
| The [Workspace](https://deweydex.github.io/dewlab/compose/workspace.html) | Web pages in HTML, CSS and JavaScript |

---

## Starting a Notebook

Press **Python cell**, write some code, and press **Run**. These buttons are at
the top of the page:

| Button | What it does |
|---|---|
| **New** | Opens another notebook, in its own tab |
| **Cells**, **File** | Show your notebook as cells, or as one Python file |
| **See an example** | Adds four short cells and runs them. **It replaces the cells you have.** It asks you first. |
| **Start with imports** | Adds a cell that imports `numpy`, `pandas` and `matplotlib` |
| **Practice** | Adds a practice problem |
| **Run all** | Clears Python's variables, then runs every cell from the top |
| **Clear output** | Clears every result. Your cells stay. |
| **Clear** | **Deletes every cell.** It asks you first. |

When you have two or more notebooks, a row of tabs appears. Double-click a tab
to change its name. **The × on a tab deletes that notebook**, and asks you
first. All the tabs share one Python, so a variable you make in one notebook is
in the others too.

In **File** view, **Run the file** runs everything from the top, and shows one
result at the end. SQL, JavaScript and web cells are comments in the file, so
Python skips them, and they are cells again when you go back to **Cells**.

**Settings** has more notebooks for you to open, under *Keep a copy*. Four are longer
examples with real data, and four are practice briefs, where you plan, write and
test a small program. Each one opens in a new tab.

---

## Cells

To add a cell, point at the space between two cells, or tap it, and choose a
kind:

| Kind | What it is for |
|---|---|
| **Python** | Code that runs. A cell can use what an earlier cell made. |
| **Text** | Your notes. Click outside the cell to see them formatted, and click on them to change them. |
| **SQL** | SQL for one database, called `db`. You see the result of the last statement. A Python cell can use `db` too. |
| **JS** | JavaScript. `console.log()` shows a value. |
| **Web** | HTML and CSS. **Render** shows the page. You do not see this kind until you choose **on** beside *Web (HTML+CSS)* in **Settings**, under *Cell types*. |

A text cell understands `# a heading`, `**bold**`, `*italic*`, `- a list`,
`` `code` `` and maths such as `$x^2 + 3x$`. **Image** adds a picture, which
stays in the cell and is not sent anywhere.

| Button | What it does |
|---|---|
| **Run** ▶ | Runs the cell. While the cell runs, this button says **Stop**. |
| **Clear** ↺ | Clears the result. Your code stays. (On a tutorial page, **Clear** deletes your changes.) |
| **More** ⋯ | Runs this cell and all above, or this cell and all below |
| **Duplicate** ⧉ | Copies the cell |
| **Delete** × | Deletes the cell. Press it twice. |

To move a cell, drag the label at its top left. The line beside the buttons says
when the cell ran. If it says *edited since*, you changed the code after that,
so run the cell again to see the new result. A red line at the left of a cell
means that the last run gave an error.

| Keys | What they do |
|---|---|
| Shift+Enter | Run this cell, and move to the next one |
| Ctrl+Enter, or Cmd+Enter | Run this cell, and stay here |
| Ctrl+F, or Cmd+F | Find and replace in this cell |
| Tab | Indent, or accept a suggestion |
| Shift+Tab | Move the line back to the left |
| Esc | Close a list of suggestions, or a panel |

---

## What Python Can Do Here

`numpy`, `pandas`, `matplotlib` and `sqlite3` are ready before your first cell
runs, though a cell still imports them (`import numpy as np`). Other libraries,
such as `scipy` and `sympy`, load the first time a cell imports them, which
takes a few seconds. `input()` shows a box for your answer. You can also use the functions that tutorials use:

| Function | What it does |
|---|---|
| `show(*values, label=None)` | Shows a value in the middle of a cell |
| `show_table(frame, max_rows=20, caption=None)` | Shows a pandas DataFrame as a table |
| `await load_csv(name)` | Loads a CSV file, from dewlab's data or from a web address |
| `await load_text(name)` | Loads a text file in the same way |
| `run_query(database, sql)` | Runs an SQL query and shows the result as a table |
| `play(samples, rate=8000, label=None)` | Shows a player for a sound: a list of numbers from -1 to 1, with `rate` of them in each second |
| `text_input(label="", value="")` | A box to type in. Read it with `.value`. |
| `dropdown(label="", options=())` | A menu. Read the choice with `.value`. |
| `slider(label="", low=0, high=10)` | A slider. Read it with `.value`. When you move it, the cell runs again. |
| `button(label="Go", on_click=None)` | A button that calls a function. **Only in an `.html` copy** that you download. |
| `image_input(label="Choose an image")` | A button that opens a picture from your device. **Only in an `.html` copy.** |

---

## Panels

Three buttons at the top open panels. Drag a panel's inner edge to make it
wider.

| Panel | What is in it |
|---|---|
| **Library** | *Reference*: the words and functions from every tutorial. *Data*: real datasets, each with a button that adds a cell to load it. Below them is help. |
| **Workbench** | *Variables*: what your code has made. *Your notes*: a place to write, which all your notebooks share. *Files*: the files your cells use. |
| **Settings** | **Restart Python**, ways to keep a copy, the order of practice problems, how the page looks, and the kinds of cell |

Some of the data comes from other websites, so it needs a connection. If a
website does not allow it, the error says what you can do.

---

## Files

Python in the Notebook can read and write files. This cell makes one:

```python
with open("notes.txt", "w") as file:
    file.write("Hello")
```

Find it in **Workbench**, under *Files*. The list appears after you run a cell.

- **New file…** starts an empty Python file. **Add a file…** copies one from your
  device.
- Click a file to open it. A `.py` file opens as code, an `.ipynb` file opens as
  cells, and an `.html` file opens as a small website.
- **Use a folder on my computer** saves the files in a real folder, so that you
  can see them outside the browser. Chrome and Edge have this button.

You can import your own Python files. If you have a file called *shapes.py* with
a function `area` in it, a cell can say `import shapes` and then
`shapes.area(4)`.

**Python reads a file once.** If you change the file after you import it, Python
still uses the old code. The Notebook tells you when this happens, and
**Re-read them** fixes it. If you wrote `from shapes import area`, run that line
again too.

---

## Practice

**Practice** adds a problem and a function for you to finish. Run the cell, and
compare your result with the example inside the function. **Settings** has a
choice of *in order* or *random* problems.

---

## Keeping Your Work

**Your notebooks are saved in one browser, on one device. You will not see them
on another computer. If you clear your browser's data, you delete them.**

To keep a copy, open **Settings**. Under *Keep a copy*, you can choose a name and
download your notebook:

| Download | What it keeps | What it loses |
|---|---|---|
| **.ipynb** | Your code, your notes and your results. It opens in Jupyter and Colab too. | SQL, JavaScript and web cells show as code that does not run, without their results |
| **.py** | Your code, as one file that other editors can open | Your results. SQL, JavaScript and web cells are comments in it. |
| **.html** | A page that runs your Python and SQL when it opens. It needs the internet the first time. | Nobody can change the code in it. JavaScript and web cells show their code but do not run. |
| **Print / Save as PDF** | Your code and your results, on paper | |

**Load a .ipynb or .py** opens a file in a new tab, so your other work is safe.
A file the Notebook downloaded comes back with each cell the kind it was.
A file from another program may use something that does not work in a browser,
such as `tkinter` or `!pip install`. The Notebook tells you which cell it is in.

**Your browser has a limited amount of space.** If you fill it, the Notebook
keeps your code, and tells you which results it could not keep. If it says that
your work is *no longer being saved*, download your notebook before you close or
reload the page.

---

## A Copy on Your Own Computer

The Notebook page has a link to *notebook.zip*: the Notebook and the Workspace,
in one folder you can keep. They open from your computer, so you can use them
when the dewlab website is not there.

1. Download *notebook.zip* and unzip it.
2. Open a terminal in the unzipped folder. A terminal is the window where you
   type commands: *Terminal* on a Mac, *PowerShell* on Windows.
3. Type `python3 serve.py` and press Enter. On Windows, type `py serve.py`.

The Notebook opens in your browser. Leave the terminal open while you use it,
and press Ctrl+C in the terminal to stop.

The copy needs Python on your computer, because a browser will not open the
Notebook's files straight from a folder. It needs the internet the first time
Python starts. Your work in the copy is saved in your browser, apart from your
work on the website: neither one can see the other.

---

## The Workspace

Each site in the Workspace has three boxes of code, and a preview beside them.
The preview shows your HTML and CSS while you type. Press **Run** to run your
JavaScript. Messages and errors appear in the *Console*, and **Go to line** shows
you the line with the error.

| Button | What it does |
|---|---|
| **New site** | Starts another site |
| **Load files…** | Opens `.html`, `.css` and `.js` files from your device. **They replace the code in this site, and it does not ask first.** |
| **Download these files** | Saves the site as three files that work together |
| **Delete this site** | Deletes the site. Press it twice. |
| **Preview width** | Shows your page on a narrower screen |

**Your sites are saved in one browser, on one device**, like your notebooks.
Download them to keep a copy.
