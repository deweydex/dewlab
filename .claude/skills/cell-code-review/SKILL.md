---
name: cell-code-review
description: "Review a dewlab tutorial's Python code — every exec cell and every illustrative (untagged) code fence — for pedagogical code quality against PEDAGOGICAL_STYLE_GUIDE.md#code: helpful variable names and comments, judged in context (the surrounding prose, earlier cells, deliberate \"discover first\" names, stub cells). Use when asked to review or improve naming or comments in tutorial cells, or after writing new tutorial code."
---

# Reviewing a Tutorial's Cell Code

This applies `PEDAGOGICAL_STYLE_GUIDE.md#code` to one tutorial. Read that section first for the educational questions. This skill offers a review process, not automatic substitutions. (What a tutorial teaches is the glossary skill's question, not this one's.)

**Never change what a cell does.** A rename is only a rename: same imports, structure, output and values. If a clearer name would need restructuring, note it and move on.

## Read Before Touching Anything

Read the whole tutorial, `tutorials/<id>/<id>.md`, and every cell in document order: `exec` cells (an `id:` line, any other header lines, then code, as `parse_cell()` in `builder/main.py` reads them) and untagged illustrative fences, which have no `id:`. Practice and context pages (`practice_for:`, `practice_across:`, `context_for:`) get the same review.

Cells share one namespace in document order. A name used in more than one cell is renamed across the whole tutorial or not at all.

## Leave Alone, and Say Why in the Report

- **Names that match the prose**, such as `a`, `b`, `c` under a paragraph deriving the quadratic formula with those letters. (`t` under a paragraph about elapsed time is a different case.) `i`, `j` and `x`, `y` need no defence.
- **Discover-first names.** A generic name (`state`, `result`, `total`) is correct if the prose soon introduces the specific term, because renaming would spoil the reveal. Read to the end of the section before deciding; it is usually clear within a paragraph or two.
- **Stub cells** (`# Your code here.`), which have nothing to name.
- **Pseudocode fences** that would not parse as Python.

## Consider Changing

- A single-letter or abbreviated name that makes the code harder to follow may benefit from a descriptive replacement, applied consistently across cells.
- A comment explaining what a line does may be valuable for a novice. Remove it only if it adds nothing for the intended reader, or explain why the line is there if that would help more.
- Where an important step is not explained, consider a comment or an explanation in the prose. Judge the amount of explanation by what the learner needs.

## Edit and Verify

Edit the `.md` inside the fence. Leave every header line exactly as it was; an id is the key students' saved work lives under (`docs/WRITING_TUTORIALS.md#cell-ids`). Then:

1. Check each edited cell still compiles: `compile(code, 'cell', 'exec')`.
2. Run `python3 check.py tutorials/<id> --no-pr`. A broken `id:` line, a broken fence or a solution that raises is a Problem. An error in a cell is not reported, because some cells fail on purpose.
3. Where you can run the cells without the page-namespace bridge, confirm the output matches the original. A silent change, such as a new name shadowing an existing one, is the mistake this review exists to prevent.

## Report

Per tutorial, say what changed and why, naming the cells ("renamed `n` to `count` in `first-run` and `second-run`, which both use it for one running total"). Say what you left alone and why, so a second pass does not re-decide it. Flag anything you suspect would change behaviour, or whose right name depends on something outside the tutorial.
