# The Reference Panel

What a page's Reference panel shows, and the glossary files it is built from. To
write a glossary file, use the skill at
`.claude/skills/tutorial-glossary/SKILL.md`.

**The rule everything here serves:** the panel never shows a reader something
they have not been taught yet.

## What Each Page Shows

| Page | Its Reference tab holds |
|---|---|
| A tutorial | Every entry from the tutorials before it in the reader's course, then its own |
| A practice page or mixed set | Everything its tutorials' panels hold. It has no glossary file |
| A context page | Everything its tutorials' panels hold, then its own |

- A tutorial on two courses follows the course the reader has chosen. Before any
  script runs, it follows the first course in `courses/index.yaml`.
- `reflections-and-review` is listed last in its course, so its panel holds the
  whole course.
- The **Math Basics** and **Python Basics** tabs are the same on every page. They
  come from `planning/curriculum/math-basics.yaml` and `python-basics.yaml`.

## The Glossary File

`tutorials/<id>/<id>.glossary.yaml`, one for each tutorial, whatever releases it
has:

```yaml
entries:
  - term: "transformation matrix"
    kind: concept
    definition: >
      A transformation matrix is a grid of numbers that describes one
      reshaping of space.
  - term: "append()"
    kind: function
    definition: "Adds one item to the end of a list."
    example: "scores.append(7)"
    python: list.append
```

| Field | | Meaning |
|---|---|---|
| `term` | required | What a reader would look up |
| `kind` | required | `concept`, `function`, `operator`, `formula` or `keyword` |
| `definition` | required | One to three sentences |
| `example` | optional | A short fragment of code |
| `python` | optional | The Python name, or a list of them. `dev/glossary_python.py` checks that it exists and that the example fits it, and writes the signature into `assets/python-signatures.json` |

A tutorial that introduces nothing has `entries: []`. A missing file is not an
error.

## What the Reader Can Do

| Feature | What happens | Where the code is |
|---|---|---|
| **Look up** | Selecting a term in the page offers a button that opens the panel at that term. Nothing appears unless the glossary has the term | `initReferenceLookup()`, `assets/tutorial-runtime.js` |
| **Introduced in** | An entry from an earlier tutorial links to the section that taught it | `origin_of()`, `builder/main.py` |
| **Signature** | A built-in, standard-library or `tutorial_tools` name shows its real signature | `with_python()`, `builder/main.py` |
| **Definitions on hover** | A marked `concept` shows its definition on hover, tap or focus. Only the author's own marks count: `*term*` at first use, `*term*{.term}` later | `assets/term-definitions.js` |

`dev/term_uses.py` lists the concepts that appear unmarked on each page.
