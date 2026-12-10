# Courses, Datasets and Site Pages

How to write the files that sit outside `tutorials/`. For a tutorial, see
[`WRITING_TUTORIALS.md`](WRITING_TUTORIALS.md).

| To… | See |
|---|---|
| Add a course, or put a tutorial on one | [Courses](#courses) |
| Add data for pages to load | [Datasets](#datasets) |
| Add a learning outcome or a topic | [Curriculum Files](#curriculum-files) |
| Change the home page or the About page | [Site Pages](#site-pages) |

## Courses

A course is one file, `courses/<id>.yaml`. A series is a heading in the file, with
its tutorials in reading order. (The site's All tutorials page calls a course a
*module*.)

```yaml
title: Computational Methods
code: 5N0554 · QQI Level 5
status: beta
card: |
  Matrices, simulation and algorithms, in Python.
description: |
  This is Computational Methods and Problem Solving (5N0554).
contents:
  - title: Python fundamentals
    tutorials: [first-steps-cm, storing-and-computing, repeating-yourself]
  - title: Matrices
    tutorials: [grid-of-numbers, multiplying-grids]
mixed: [mixed-programming, mixed-matrices]
```

| Field | Meaning |
|---|---|
| `title` | The course's name |
| `code` | Its QQI code and level |
| `status` | The badge on its card: `draft`, `beta` or `live` |
| `card` | Its text on the front page, in one or two sentences |
| `description` | The opening of its own page. A blank line starts a new paragraph |
| `contents` | Its series, each with a `title` and a list of tutorial ids |
| `mixed` | The ids of its mixed sets |

| To… | Do this |
|---|---|
| Add a tutorial | Put its id in a `tutorials:` list, in reading order |
| Share a tutorial between courses | Put its id in both files. The page keeps one address |
| Move or remove a tutorial | Move or delete its id |
| Add a course | Write the file, and add its id to `order:` in `courses/index.yaml` |
| Move a course up the front page | Add its id to `cards:` in `courses/index.yaml` |
| Change a tutorial's address | Add `tutorials/<old id>.html: tutorials/<new id>.html` to `courses/redirects.yaml` |

- Practice and context pages follow their tutorial, so leave them out.
- A page on two courses opens in the one that comes first under `order:`.
- **A changed address loses the work readers saved at the old one**, even with a
  redirect.

Check a course with `python3 check.py courses/<id>.yaml`.

## Datasets

1. Save the file as `data/<name>.csv` or `data/<name>.txt`.
2. Write `data/<name>.yaml`, with the fields below.
3. Declare the name on each page that loads it:
   [Datasets](WRITING_TUTORIALS.md#datasets).

| Field | | Meaning |
|---|---|---|
| `snapshot` | required | The date you saved the file: `2026-09-26` |
| `source` | | Who published it, credited the way they ask |
| `url` | | Where a reader can find it |
| `license` | | The licence, or that the source states none |
| `trimmed` | | What you left out or changed |
| `description` | | What one row is, and each column, with its units |
| `live` | `false` | `true` fetches the file from its source each time. Needs a `recipe` |
| `recipe` | none | How to make the file from its source, as below |
| `address` | `false` | `true` uses the saved copy when a page cannot reach the file's web address |

Fill in every field, because the first six are shown to the reader. Use `live`
only where the source lets other websites read the file, and `address` only where
the recipe changes nothing.

```yaml
recipe:
  source: Our World in Data
  url: https://ourworldindata.org/grapher/life-expectancy.csv
  rename: {entity: country, life_expectancy_0: life_expectancy}
  at_least: {year: 1950}
  columns: [country, year, life_expectancy]
  round: {life_expectancy: 2}
```

| Step, in the order it runs | What it does |
|---|---|
| `skip_through` | Drops every line up to the first that starts with this text |
| `rename` | Renames columns: `{theirs: yours}` |
| `missing` | Treats these values as empty, such as `-999` |
| `drop_empty` | Drops rows with nothing in these columns |
| `at_least`, `at_most` | Keeps rows with values in this range |
| `columns` | Keeps these columns, in this order. Required, with `source` and `url` |
| `round` | Rounds columns to this many places |

| Command | What it does |
|---|---|
| `python3 dev/datasets.py` | Compares every saved copy with its source |
| `python3 dev/datasets.py --refresh <name>` | Saves the source as the new copy, and changes the date |

A refresh changes the numbers on every page that uses the dataset, so run those
pages before you commit it. Three datasets have no file to fetch, and
scripts make them: `dev/daylight.py` and `dev/book_counts.py`.

## Curriculum Files

| File in `planning/curriculum/` | Holds |
|---|---|
| `outcomes.yaml` | The QQI learning outcomes, one entry each |
| `topics.yaml` | The topics in the topic tree, and what each one needs first |
| `topic-groups.yaml` | The groups on the Browse by topic page |
| `descriptors/` | The QQI module descriptors |

- Put a descriptor's own "e.g." examples under a topic's `uses:`, and never in an
  outcome. Coverage is measured against the outcome.
- After changing one of these files, or a `covers:` line, run
  `python3 dev/curriculum_map.py`. The script rewrites
  `planning/CURRICULUM_MAP.md`, which shows the outcomes no tutorial teaches.
- The topic map has files of its own: [`map/README.md`](../map/README.md).

## Site Pages

| File in `pages/` | Page |
|---|---|
| `home.md` | The front page |
| `about.md` | About this project |
| `features.md` | What dewlab can do |
| `studying.md` | Studying here |
| `reading-helpers.md` | Reading helpers |

Each is markdown, with a `title:` between two `---` lines. Students read these
pages, so follow the style guide's
[plain language](../planning/PEDAGOGICAL_STYLE_GUIDE.md#plain-language) rules.
Every page is optional.

| To show | Write |
|---|---|
| The search box | `[[search-box]]`, on a line of its own |
| A card for every course | `[[course-cards]]`, on a line of its own |
| A card that links somewhere | A `card` fence, as below. Cards side by side make a grid |
| A styled section | `<div class="dl-hero">`, `dl-audience` or `dl-attribution`, with a blank line after the opening tag and before the closing one |
| A list of features | `<ul class="dl-feature-list">`, in the same way |

````markdown
```card
url: tree.html
status: beta
meta: Every topic, in order
wide: true
### The topic tree

What to learn first, and what it leads to.
```
````

Only `url:` and the heading are required. `status:` is a badge, `meta:` is small
text under the heading, and `wide: true` fills the row.

To add a page, write the file, add it to `SITE_PAGES` in `builder/main.py`, and
add its name to one of the `write_site_pages()` calls in `build()`.
