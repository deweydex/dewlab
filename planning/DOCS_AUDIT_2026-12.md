# Documentation audit, December 2026

A working document: delete it once its proposals are done or declined. It records an audit of dewlab's sixteen documentation files (not tutorials) against [`docs/WRITING_DOCUMENTATION.md`](../docs/WRITING_DOCUMENTATION.md), what the accompanying pull request changed, and the structural changes that need a decision first.

## Method

Eleven paragraphs were drawn at random, with a fixed seed, from the documentation and tutorials and revised by a writing coach, then compared blind. Every document was mapped by section and word count and classified into the four kinds of documentation (tutorial, how-to guide, reference, explanation) from its opening and headings. Topics were traced across documents to find where one rule lives in more than one place.

## Findings

**Sentences are mostly sound.** Two of the eleven sampled paragraphs needed no change, and the others needed small repairs: a bare "this" or "it" with an unclear referent, an announcing sentence such as "Notice two things about it", a warning placed last. The larger problems sit above the sentence.

**Reference written as prose.** Five of the eight sampled documentation paragraphs were parallel rules an author looks up, written as running paragraphs: cell ids, blocks, prediction checking, term marking, and the rubric. This pull request converts them, and the author's pull-request checklist, into lists and tables.

**The author's reading path is long.** A first-time tutorial author is routed through `YOUR_FIRST_TUTORIAL.md` (1,090 words), `WRITING_TUTORIALS.md` (13,430), `HOW_DEWLAB_THINKS.md` (2,550), the style guide (3,220) and `CHECK_YOUR_WORK.md` (1,630): about 22,000 words. `HOW_DEWLAB_THINKS.md` says as much in its opening, that the guidance can read like a body of law.

**Kinds are mixed inside pages.** `WRITING_TUTORIALS.md` is reference, but carries explanation (why hints end in a question, why folds matter) and how-to material (the pull-request steps). `DEWMINI.md`, `MARKING_COPIES.md`, `FOR_STUDENTS.md` and `ARCHITECTURE.md` each mix two kinds.

**The same ground is covered twice or more:**

| Topic | Where it appears |
|---|---|
| What to do before a pull request | `CONTRIBUTING.md` (code), `WRITING_TUTORIALS.md`, `CHECK_YOUR_WORK.md`, step 6 of `YOUR_FIRST_TUTORIAL.md` |
| The tests | `CONTRIBUTING.md` (running them, CI), `ARCHITECTURE.md` section 6, `tests-explained.md` |
| What a cell can call | `WRITING_TUTORIALS.md` (1,080 words), `DEWMINI.md` (640 words) |
| Editing a page in the browser | `EDITING_A_PAGE.md`, `WRITING_TUTORIALS.md`, `ARCHITECTURE.md` section 3 |
| Who the reader is and how pages teach | `HOW_DEWLAB_THINKS.md` and the style guide, section by section: the reader at ten at night and *Who reads this*; *Help that waits* and *When a reader is stuck*; *Code on the page* and *Code*; *What the machine holds you to* and *Before a page ships* |
| Saved work, reset, mistakes, phones | `FOR_STUDENTS.md` and `FAQ.md` |
| Words used on the page | `YOUR_FIRST_TUTORIAL.md` and `CHECK_YOUR_WORK.md`, each with its own glossary |

**Openings.** `CONTRIBUTING.md` opened with thanks, `ARCHITECTURE.md` with a metaphor, and `tests-explained.md` with a contrast. This pull request rewrites all three to say what the page is for.

## Changed in this pull request

- Reference passages in `WRITING_TUTORIALS.md` and `MARKING_COPIES.md` converted to lists and tables, with no change to the facts.
- The three openings above rewritten.
- `docs/WRITING_DOCUMENTATION.md` added, and a route to it in `CLAUDE.md`. `README.md` is untouched because pull request #487 is editing it.

## Proposals that need a decision

1. **Split `WRITING_TUTORIALS.md` by kind.** Keep it as reference: fences, fields, blocks, rules, each as lists and tables. Move its reasons into one explanation document and its pull-request steps into `CHECK_YOUR_WORK.md`, linking to both. This would shorten an author's path more than any sentence editing.
2. **Settle the two explanation documents.** `HOW_DEWLAB_THINKS.md` and the style guide describe themselves as the long and short versions of the same reasons. Either merge them, or make the style guide the checklist alone and link each item to its reason in `HOW_DEWLAB_THINKS.md`.
3. **Give each repeated topic one home**, as proposed below, and replace the other copies with a link:

| Topic | Proposed home |
|---|---|
| An author's steps before a pull request | `CHECK_YOUR_WORK.md` |
| A code contributor's steps before a pull request | `CONTRIBUTING.md` |
| What each test suite checks | `tests-explained.md` |
| How to run the tests | `CONTRIBUTING.md` |
| What a cell can call | `WRITING_TUTORIALS.md`, with `DEWMINI.md` linking to it |
| Questions students ask | `FAQ.md`, with `FOR_STUDENTS.md` describing the page itself |

4. **One glossary for authors**, linked from both `YOUR_FIRST_TUTORIAL.md` and `CHECK_YOUR_WORK.md`.
