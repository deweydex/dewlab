# The Documents

| You want to… | Read | Kind |
|---|---|---|
| Use a tutorial | [`FOR_STUDENTS.md`](FOR_STUDENTS.md), [`FAQ.md`](FAQ.md) | Reference |
| Use the Notebook or the Workspace | [`DEWMINI.md`](DEWMINI.md) | Reference |
| Report a mistake | [`REPORTING_A_PROBLEM.md`](REPORTING_A_PROBLEM.md) | Steps |
| Change a page in your browser | [`EDITING_A_PAGE.md`](EDITING_A_PAGE.md) | Steps |
| Write your first tutorial | [`YOUR_FIRST_TUTORIAL.md`](YOUR_FIRST_TUTORIAL.md) | Steps |
| Check your work and send it | [`CHECK_YOUR_WORK.md`](CHECK_YOUR_WORK.md) | Steps |
| Look up a cell, a block or a field | [`WRITING_TUTORIALS.md`](WRITING_TUTORIALS.md) | Reference |
| Start a page from a template | [`templates/`](templates/README.md) | Reference |
| Add a course, a dataset or a site page | [`COURSES_AND_DATA.md`](COURSES_AND_DATA.md) | Reference |
| Add a drawn picture | [`PICTURES.md`](PICTURES.md) | Steps |
| Know what a good page does | [Style guide](../planning/PEDAGOGICAL_STYLE_GUIDE.md) | Reference |
| Know why, and which rules bend | [`HOW_DEWLAB_THINKS.md`](HOW_DEWLAB_THINKS.md) | Reasons |
| Prepare students' work for marking | [`MARKING_COPIES.md`](MARKING_COPIES.md) | Steps |
| Change the code | [`CONTRIBUTING.md`](../CONTRIBUTING.md), [`ARCHITECTURE.md`](../ARCHITECTURE.md) | Reference |
| See what is planned | [`planning/TODO.md`](../planning/TODO.md) | List |

## How to Write One

Each document is one kind.

| Kind | The reader wants | What it looks like |
|---|---|---|
| Reference | To look something up | An entry for each thing, all in the same shape |
| Steps | To get something done | Numbered actions, each with its command and what appears |
| Reasons | To know why | Short prose, in `HOW_DEWLAB_THINKS.md` or in a comment beside the code |

A reference entry has four parts:

1. One line saying what the thing is for.
2. A small example that works.
3. A table of its fields, with their defaults.
4. A short list of rules.

| Rule | Example |
|---|---|
| State a rule once, and link to it elsewhere | Cell ids are in `WRITING_TUTORIALS.md#cell-ids` |
| Put the rule first, then the reason in half a line | "Never rename a cell id: a student's saved work is stored under it." |
| Use a table when three or more things are described in the same way | Buttons, fields, commands |
| Leave out history, plans and issue numbers | Git has the history, and `planning/TODO.md` has the plans |
| Leave out what the build already explains when it stops | `check.py` names the file and the fix |
| Use Title Case For Headings in documents, and sentence case on the site | *Before a Page Ships* |

When you change how something works, change its document in the same pull
request.
