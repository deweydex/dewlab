# Your First Tutorial

From nothing to a page sent for review, in about an hour. You do not need to
know Git, and the code is copied from a template.

To fix a sentence on a page that already exists, see
[`EDITING_A_PAGE.md`](EDITING_A_PAGE.md).

## Words on This Page

| Word | Meaning |
|---|---|
| Terminal | A window where you type commands: PowerShell on Windows, Terminal on a Mac |
| Repository | The project's folder of files, kept on GitHub |
| Branch | A separate copy of the files, where you make one change |
| Pull request | Your proposal to add that change. Somebody reads it first |
| Frontmatter | The lines between two `---` lines at the top of a file |
| Cell | A box of code a reader can run |
| Id | The name of a tutorial's folder, such as `first-steps` |

## Before You Start

1. Install [Python](https://www.python.org/downloads/) 3.12 or later and
   [Git](https://git-scm.com/downloads), and make a free
   [GitHub](https://github.com) account.
2. Copy the project to your computer. If you were invited to work on it:

   ```bash
   git clone https://github.com/deweydex/dewlab
   cd dewlab
   ```

   If you were not, open the
   [project](https://github.com/deweydex/dewlab) and press **Fork** to make your
   own copy. Then, with your own user name:

   ```bash
   git clone https://github.com/YOUR-USER-NAME/dewlab
   cd dewlab
   git remote add upstream https://github.com/deweydex/dewlab
   ```

3. Install what the project needs:

   ```bash
   pip install -r requirements-dev.txt
   ```

## 1. Make the Page

```bash
git switch -c add-my-tutorial
python3 new.py my-tutorial "A title for it"
```

The first line makes a branch. The second makes a folder in `tutorials/`, with a
tutorial and its practice page in it.

Put your own id in place of `my-tutorial`, here and below. Use small letters,
digits and hyphens, as in `fractions-on-a-number-line`. **Choose it once:** the id
is the page's address, and each student's work is saved under it.

## 2. Look at It

```bash
python3 build.py --serve
```

After about half a minute, open `http://localhost:8000/tutorials/my-tutorial.html`
in your browser. Only your own computer can open this address.

To see a change, press Ctrl-C and run the command again.

## 3. Write

Open `tutorials/<id>/<id>.md` in a text editor, where `<id>` is your id. A note
in `<!-- -->` says what each part is for. Read the note, change the part, and
delete the note.

- Open by running something and asking about it.
- Keep to one idea, about an hour of somebody's evening.
- Start every cell with an `id:` line.

The style guide says
[who you are writing for](../planning/PEDAGOGICAL_STYLE_GUIDE.md#who-reads-this),
and has a [checklist](../planning/PEDAGOGICAL_STYLE_GUIDE.md#checklist). To add a
prediction, a hint or an answer, see
[Blocks](WRITING_TUTORIALS.md#blocks).

### For Every Reader

- Say what each picture shows: `![A table sorted by date](a-sorted-table.png)`.
- Use `##` for a section and `###` inside it. A screen reader cannot find a
  heading that is only in bold.
- When a colour means something, say so in words as well.
- Use short paragraphs and common words.

## 4. Put It on a Course

Open the course's file, such as `courses/computational-methods.yaml`, and add
your id to a list. The list is the reading order.

```yaml
contents:
- title: Python fundamentals
  tutorials:
  - first-steps-cm
  - my-tutorial
  - powers-in-python
```

## 5. Check It

```bash
python3 check.py tutorials/my-tutorial courses/computational-methods.yaml
```

After about fifteen seconds, fix every line that starts with **Problem**, and run
the command again. A **Note** is only for you to know.

## 6. Send It

```bash
python3 check.py tutorials/my-tutorial courses/computational-methods.yaml --pr
```

1. The command sends the files you name, so name the course file too. Then it
   opens GitHub, with a pull request written for you.
2. Add a line to the description saying why you made the page this way.
3. Press the green button.

Somebody reads it, and may ask you to change something. Students see nothing
until it is approved.

## If You Are Stuck

- A **Problem** you do not understand: paste it into an
  [issue](https://github.com/deweydex/dewlab/issues/new).
- Trouble sending your page: [`CHECK_YOUR_WORK.md`](CHECK_YOUR_WORK.md).
- A page to copy: [`templates/`](templates/README.md).
