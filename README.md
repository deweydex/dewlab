# dewlab

dewlab is a website of tutorials in programming, mathematics, databases and web
development. A tutorial is a Markdown file, and the build turns it into a page
where learners read an explanation, change the code beside it, and run it. The
code runs in the learner's own browser, so there is nothing to install, no
account, and no score.

The site is at **[deweydex.github.io/dewlab](https://deweydex.github.io/dewlab)**.

---

## Where to Go Next

| If you want to | Read |
|---|---|
| Learn with dewlab | [Using dewlab](docs/FOR_STUDENTS.md), or the [frequently asked questions](docs/FAQ.md) |
| Use the Notebook or the Workspace | [The Notebook and the Workspace](docs/DEWMINI.md) |
| Report a mistake or a bug | [Reporting a problem](docs/REPORTING_A_PROBLEM.md) |
| Teach a class with dewlab | [`LICENSE.md`](LICENSE.md), which asks you to get in touch first |
| Fix a sentence on a page | [Editing a page in the browser](docs/EDITING_A_PAGE.md) |
| Write your first tutorial | [Your first tutorial](docs/YOUR_FIRST_TUTORIAL.md) |
| Look up a block, a field or a page shape | [Writing tutorials](docs/WRITING_TUTORIALS.md) |
| Change the code | [`CONTRIBUTING.md`](CONTRIBUTING.md), then [`ARCHITECTURE.md`](ARCHITECTURE.md) |
| See every document | [`docs/README.md`](docs/README.md) |
| Run an exam in the browser | [dewmark](https://github.com/deweydex/dewmark), a separate project |

For a question, or a decision you would make differently, open a
[GitHub Discussion](https://github.com/deweydex/dewlab/discussions).

---

## What dewlab Does

- **Cells that run.** Pages hold Python, SQL, HTML, CSS and JavaScript that a
  learner can change and run.
- **Work saved in the browser.** A learner's code and results stay on their own
  device. Nothing is sent anywhere.
- **Practice.** Most tutorials have a page of problems with hints and worked
  answers.
- **Reading that fits the reader.** Fonts, sizes, contrast, definitions, notes
  and a personal word list are on every page.
- **Copies to keep.** Any page can be downloaded, printed or saved as a Jupyter
  notebook.
- **A map of the curriculum.** Tutorials name the learning outcomes they cover,
  and the [curriculum map](planning/CURRICULUM_MAP.md) collects them.

---

## Running It on Your Own Machine

Learners do not need this. You need Python 3.12 or later.

```sh
git clone https://github.com/deweydex/dewlab
cd dewlab
pip install -r requirements-build.txt
python3 build.py --serve
```

Open `http://localhost:8000`, and press Ctrl-C to stop. Download links do not
work in this preview. A plain `python3 build.py` writes the whole site into
`site/`, which is never committed: every push to `main` builds and publishes the
site.

To check a tutorial and run its solutions:

```sh
python3 check.py tutorials/my-tutorial
```

---

## Licence

Reading and learning from dewlab is free. Adapting it asks for credit, and using
it with a class asks you to get in touch first. See [`LICENSE.md`](LICENSE.md).
