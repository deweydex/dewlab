# How dewlab Thinks

Why the pages teach the way they do, and how far each rule bends. The rules
themselves are in the
[style guide](../planning/PEDAGOGICAL_STYLE_GUIDE.md), and the mechanics are in
[`WRITING_TUTORIALS.md`](WRITING_TUTORIALS.md).

<a id="what-the-machine-holds-you-to"></a>
## Which Rules Are Enforced

| What happens | Which rules | What to do |
|---|---|---|
| **The pull request is blocked** | The ones below: without them, a reader's page breaks | Fix it. If your page would still work, say so in the pull request |
| **A warning is shown** | The project's own files: the curriculum map, generated pictures, links between documents | Leave it for a maintainer |
| **Nothing** | Nearly all of the style guide: voice, number of hints, length of a cell | Use your judgement, and the [checklist](../planning/PEDAGOGICAL_STYLE_GUIDE.md#checklist) |

What blocks a pull request:

| Rule | Because |
|---|---|
| Every cell a reader can run has an `id:`, and no two on a page share one. A cell in a world variant ends in its world | The cell's id and the tutorial's id are the key a student's saved work lives under. **Renaming either one loses that work** |
| The frontmatter can be read, every fence closes, and a hint or solution names a cell on the page | The page cannot be built |
| Every link, image, dataset and include exists | The reader reaches nothing |
| Every solution runs | A reader would open an answer that fails |
| Every `<img>` tag has an `alt` (`alt=""` for decoration) | A screen reader has nothing to read |
| No page says what feels natural or obvious to the reader | The one rule of voice with a test, `tests/test_house_style.py` |

`python3 check.py tutorials/<id>` checks most of these in about fifteen seconds,
and `python3 build.py` checks the links and the `alt` text.

## Why, and How Far It Bends

Every rule here starts from one reader: an adult at home, at ten at night, often
years out of school, with nobody to ask. If following a rule would leave that
reader more confused or more alone, break it and write down why.

<a id="being-wrong"></a>
### No Verdicts

Many adults returning to education carry a verdict from school, and a site that
marks their answers reopens it. A tick is a verdict, and so is the missing tick
beside it. Code offers something paper cannot: being wrong costs one click, and
an error message is a fact about one line on one run.

**How far it bends:** not far. The style guide's list of quiet verdicts is a set
of examples, so reread your page as somebody who has just got something wrong.

<a id="discover-then-name"></a>
### Discover, Then Name

A name given before the experience is a word to memorise. A name given after it
is a handle for something the reader already has. A guess made in writing has a
similar effect, because it turns the output into an answer to the reader's own
question.

**How far it bends:** a long way. Some ideas need their name early, because the
reader will meet it in an error message first. A page can also open well with a
short story, or a question with no code in it.

### Nothing Is Taught Once

Remembering something a week later teaches more than a second example today.

### Two to Four Predictions

A page that asks for a guess before every cell teaches readers to skip them.

<a id="plain-words"></a>
### Plain Words

Some readers are working in their second language. Phrasal verbs (*work out*,
*carry on*) are their main barrier, and a native speaker cannot see them.

**How far it bends:** these are editing passes. A page that a person enjoyed
writing is worth more than one that passes every check and reads like a form.
Keep the life, and fix the sentence that loses the reader.

<a id="help-that-waits"></a>
### Help That Waits

Help given too early saves a moment of frustration and costs the learning. Help
given after a real attempt teaches the habit of asking a question first. A page
where every cell has a hint teaches readers to ignore hints.

**How far it bends:** the number of hints and their order are yours to judge.

<a id="code-on-the-page"></a>
### Code on the Page

Each preference comes from a page where the opposite made a reader work harder
than the idea deserved. A thirty-line cell that tells one story well is fine.

**What does not bend:** every number is run before it is published.

<a id="worlds"></a>
### Worlds

A reader who chose the context has a question of their own about it, and a
question of your own is where attention comes from.

**How far it bends:** worlds are a lot of work, and one context chosen well is
better than four thin ones. Start with one.

<a id="disagreeing"></a>
## Disagreeing

Most of this could reasonably have been decided differently. If your page is
better for breaking a rule, say so in the pull request or open a GitHub
Discussion. A rule that good pages keep breaking should change.
