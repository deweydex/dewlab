# Marking Copies of Student Work

`dev/strip_submission.py` takes a student's notebook (`.ipynb`) or `# %%` Python
file, removes everything the teacher wrote, and makes a PDF to mark on. Use it
for an external examiner, or for moderation.

## Making the Copies

1. Install what the script needs, once.

   ```bash
   pip install nbconvert nbformat pyyaml ipython
   apt-get install pandoc texlive-xetex texlive-fonts-recommended \
       texlive-plain-generic texlive-latex-extra
   ```

2. Make a rubric from the blank notebook that the students started with.

   ```bash
   python3 dev/strip_submission.py init-rubric template.ipynb > rubric.yaml
   ```

3. Open *rubric.yaml* and fill in the marks. It lists the notebook's `##`
   headings with `marks: null`. You can add `criteria` under a heading; their
   marks must add up to the marks for that heading.

4. Make the copies.

   ```bash
   python3 dev/strip_submission.py strip template.ipynb submissions/* \
       --rubric rubric.yaml --out marking/
   ```

5. Read what the script prints under `check:`, and look at those cells.

| File in `marking/` | What it is |
|---|---|
| `<name>.stripped.ipynb`, or `.py` | The student's own cells |
| `<name>.marking.pdf` | The same, with a points table and a wide margin to write in. `--no-pdf` leaves it out. |
| *strip_report.csv* | What was kept, dropped and flagged, for every student |

## What the Script Keeps

- **The script only removes a cell that matches a cell of the blank notebook**,
  apart from spaces at the ends of lines. Everything else is kept, with its
  results, so a student's work is never dropped.
- A cell that is nearly the same as the teacher's is kept and listed under
  `check:`. So is an edited cell that was marked "do not change".
- Only the headings in the rubric are kept, each with its marks. With no rubric,
  the first two levels of heading are kept, and there is no points table.
- **The student's name and number stay in the copy.**
- The PDF shows Chinese, Japanese and Korean characters and emoji as blanks. The
  script lists them under `check:`.
