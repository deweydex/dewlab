# Writing dewlab's documentation

This page is for anyone writing or changing dewlab's documentation: the README, the guides in `docs/`, `CONTRIBUTING.md`, `ARCHITECTURE.md` and the planning documents. It says what to decide before writing, which kind of document to write, what form each kind takes, and how to review a change. Tutorials and practice pages are not covered here; they follow [`WRITING_TUTORIALS.md`](WRITING_TUTORIALS.md) and the [style guide](../planning/PEDAGOGICAL_STYLE_GUIDE.md). [`FOR_STUDENTS.md`](FOR_STUDENTS.md) and [`FAQ.md`](FAQ.md) are read by students, so the style guide's voice applies to them too.

## Before writing

Decide three things:

- **The reader.** A student, a teacher or tutorial author, a code contributor, or a maintainer, and the state they arrive in.
- **The kind of document.** Two questions sort every page: does it inform action or understanding, and is the reader studying or working? The answers give four kinds, described below.
- **The précis.** Two or three sentences saying what the page lets this reader do or understand. If the précis needs two kinds of document, write two pages.

## The four kinds

This division comes from [Diátaxis](https://diataxis.fr). The same split appears in the DITA standard as concept, task and reference, and [The Good Docs Project](https://github.com/thegooddocsproject/templates) publishes a template for each kind.

| Kind | Informs | Serves | The reader asks | Form |
|---|---|---|---|---|
| Tutorial | Action | Study | "Show me, start to finish" | Prose with steps that always work |
| How-to guide | Action | Work | "How do I get this done?" | What you need first, then numbered steps |
| Reference | Understanding | Work | "What exactly is this, and what are its rules?" | Lists and tables that follow the thing described |
| Explanation | Understanding | Study | "Why is it like this?" | Prose |

**Tutorials** say at the start where the reader will end up, give a visible result early, and work every time. They link to explanation rather than containing it. [`YOUR_FIRST_TUTORIAL.md`](YOUR_FIRST_TUTORIAL.md) is one.

**How-to guides** get a competent reader through one task. The title names the task; numbered steps hold one action each and start with the verb; the reasons go elsewhere. [`CHECK_YOUR_WORK.md`](CHECK_YOUR_WORK.md) and [`EDITING_A_PAGE.md`](EDITING_A_PAGE.md) are how-to guides.

**Reference** describes and only describes. It follows the structure of the thing it documents, uses the same pattern for every entry of the same kind, and links to the reasons instead of giving them. A warning that protects someone's work sits above the rules it concerns, set apart, as the cell-id warning does in [`WRITING_TUTORIALS.md`](WRITING_TUTORIALS.md#cell-ids).

**Explanation** discusses: why a rule exists, what was tried, what it trades off. [`HOW_DEWLAB_THINKS.md`](HOW_DEWLAB_THINKS.md) is explanation.

## Choosing the form

The form follows how the reader uses the text. These rules follow the [Google developer documentation style guide](https://developers.google.com/style/lists):

| The content is | Use |
|---|---|
| A reason, an argument, a comparison | Prose |
| Actions in a fixed order | A numbered list, one action per item |
| Parallel items with one fact each | A bulleted list |
| Items with three or more facts each | A table |

Introduce every list and table with a complete sentence that says what it holds, and keep its items grammatically parallel. Never break an argument into bullets: the "because" and the "but" are the argument.

## One home for each fact

Every rule, value and procedure lives on one page, and other pages link to it. Two copies of a rule drift apart, and a reader cannot tell which is current. Before adding a rule, search the other documents for it; if it is already there, link to it. `python3 dev/check_doc_links.py` checks that the links between documents still resolve.

This is the documentation side of the rule in [`CONTRIBUTING.md`](../CONTRIBUTING.md): a change is not finished until the document describing that behaviour describes the new one.

## Openings

The first paragraph says what the page is for, whom it is for, and what the reader will have at the end. It does not open with thanks, a metaphor, history, or a contrast with something else.

- Weak: The other door in, for reading the code rather than writing a tutorial.
- Better: This document maps the code for someone reading or changing it: what the pieces are and how they fit together.

## Headings

A heading says what is under it, so a reader can find a section by scanning headings alone. Sections of the same kind use the same pattern of headings across documents. Renaming a heading changes its anchor, so run the link check after renaming one.

## Reviewing a change

Work through these in order, and stop at the first that fails:

1. Can the page's purpose be stated in two sentences for one named reader?
2. Does every section belong to the page's kind? Material of another kind moves to a page of its own kind, with a link.
3. Does any rule here also appear elsewhere? Keep one copy and link to it.
4. Does the first paragraph give the précis?
5. Are parallel rules in lists, items with several facts in tables, ordered actions in numbered steps, and reasons in prose?
6. Can a reader find what they need from the headings alone?
7. Are the sentences plain: actions in verbs, a named subject in place of a bare "this" or "it", one point said once?
