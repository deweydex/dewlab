# Pedagogical Style Guide

The standard for anything a student reads. The reasons behind it are in
[`docs/HOW_DEWLAB_THINKS.md`](../docs/HOW_DEWLAB_THINKS.md), and the mechanics
(fences, folds, cell ids) are in
[`docs/WRITING_TUTORIALS.md`](../docs/WRITING_TUTORIALS.md).

Cite a part by its anchor, as `PEDAGOGICAL_STYLE_GUIDE.md#voice`, never by a
number.

<a id="who-reads-this"></a>
## Who Reads This

Adults at QQI Level 5 in Dublin, most of them returning to education.

- **Experience** runs from none at all to a degree in something else. Somebody
  already programs and is bored. Somebody has not done mathematics since school
  and expects to be bad at it.
- **Language.** Somebody is reading in their second language.
- **Access.** Some readers have dyslexia, low vision, a screen reader, or only a
  phone. Write short paragraphs under real headings, describe every picture, and
  never let colour carry the meaning alone.
- **Time.** Five to seven hours a week, three or four of them in class. A
  tutorial takes one hour.

**Write for a reader at home, at ten at night, with nobody to ask.** A page that
works there works in class too.

<a id="how-learning-happens"></a>
## How Learning Happens Here

| Principle | What a page does | What it avoids |
|---|---|---|
| <a id="no-verdicts"></a>**No verdicts** | Shows what the reader's code did and, when they ask, what a solution does with the same inputs | Right, wrong, ticks; *not yet*, *fair*, *strong*, *honest*, *sound*, *the tests are the judge*; a verdict raised to be denied (*Is that a foolish move? No.*) |
| <a id="mistakes"></a>**Mistakes are part of the process** | Makes mistakes on purpose, says so, and enjoys what the mistake shows | Treating a wrong prediction as a failure |
| <a id="discover-then-name"></a>**Discover, then name** | Runs or shows something, asks about it, and names the idea afterwards: the reader halves a sorted list until nothing is left to search, and then meets *binary search* | Opening with a definition |
| <a id="predict-then-run"></a>**Predict in writing, then run** | Asks for a written guess, and waits | *What do you think? Run the cell to check.* |
| <a id="worked-completed-own"></a>**Worked, then completed, then your own** | Gives an example to run and change, then one with a gap, then a task with no scaffold. A series follows the same line | Asking for the whole task first |
| <a id="nothing-taught-once"></a>**Nothing is taught once** | Every practice page has two or three problems from earlier pages. Every series and course has a mixed set | Practice on today's idea alone |
| <a id="low-floor-high-ceiling"></a>**Low floor, high ceiling** | Every task has a first step anyone can take, and more to do for a reader who finishes early | A task some readers cannot start |
| <a id="choice-of-world"></a>**The reader chooses the world** | Teaches in one world (planets, the sea floor, pixel art) and offers its tasks in several. Says when data is invented. See [choosing a context](../docs/WRITING_TUTORIALS.md#choosing-a-context) | A bank balance, where a dinosaur's mass would do |
| <a id="closer-look"></a>**A misconception gets a page of its own** | Teaches it on a closer look page, where two ideas make a prediction and one matches what happens | Flagging it on a reader's answer |

<a id="page-shapes"></a>
## Page Shapes

Each shape has a [template](../docs/templates/README.md).

| Shape | Its job | What it has |
|---|---|---|
| **Tutorial** | One idea, in about an hour | An opening that runs or shows something. The line-by-line walk through a cell in a fold, after a prompt to change something. A close with one question, a challenge, the reader's surprises, and links onward |
| **Practice page** | Problems on that idea | Any mix of predict, make, fix, explain, another way and open-ended, plus two or three problems from earlier pages. Solutions may come in two tiers: "with what you've met so far" and "a shorter way you'll meet later". Mathematics by hand gets a "one way through it" fold |
| **Mixed set** | Problems from a whole series or course | No note of which page a problem comes from, because choosing the tool is part of it |
| **Making task** | Something of the reader's own, at the end of a series | A first step, then their own work in their world. No solution |
| **Project brief** | A larger piece of work | A group version, an individual version and reflection questions. No rubric shown to students. How a class runs it is the teacher's decision |
| **Closer look** | One misconception | An experiment, then what each idea counts or does, then where the two differ |

Every page ends with something real to read or watch: the original paper, a
textbook, or a channel such as 3Blue1Brown, Computerphile, Numberphile or
Sebastian Lague.

<a id="voice"></a>
## Voice

<a id="plain-and-alive"></a>
### Plain and Alive

Common words, short sentences, a person writing:

> Here's a loop that adds up a week of spending. Before you run it,
> guess what the last line will print. I'll wait.
>
> Did you say 12?
>
> Now move `spent = 0` inside the loop, just above the addition, and run
> it again. You get 4. That's a strange result, isn't it? Nothing is
> broken. The loop did exactly what it was told: every time round, it
> started counting from nothing.

- *I* is for the writer's own view. Never invent the writer's history.
- *We* is for the learning, and *you* for what is the reader's own: *We explore,
  then we name what we found. Your work is saved on this device.*
- Humour is about a situation, never an idiom.
- A recurring character may make the mistakes, and take the blame for them.
- A title is the term a student would search for, a colon, and what the page
  does with it, in sentence case: *Inheritance: one class built on another*.

<a id="plain-language"></a>
### Plain Language

Write for a reader with about two thousand common English words.

- Give every sentence a verb. (A glossary entry for a function may start with
  its verb: *Displays whatever is inside its parentheses.*)
- Try a shorter version of each sentence. If it says the same, keep it.
- Say what a thing is before what it is not.
- Mark a sequence: *first… then… then*.
- A metaphor may follow a plain statement. It never replaces one.
- One dash in a paragraph, at most, and never with the meaning hidden after it.
- Hedge a claim that is not a yes or a no: *usually comes afterwards*.
- Use the common word: *get*, not *obtain*.

**Phrasal verbs are the main barrier** for a second-language reader, because
each means several things.

| Instead of | Write |
|---|---|
| work out | find |
| carry on | continue |
| turn out | happen |
| set up | prepare |
| give up | stop |
| give back | return |
| go through, reach in | use |
| throw away | delete |
| out of order (in Dublin, *broken*) | in the wrong order |
| left behind, read off, *already behind you*, *says on the tin* | the plain statement |

<a id="say-it-directly"></a>
### Say It Directly

Somebody or something does something, in that order. The weaker lines here come
from real pages.

| Rule | Weaker | Better |
|---|---|---|
| A verb, not a noun made from one | The deciding can be tested if it is kept apart from the asking. | You can test the code that decides, if it is in its own function. |
| A subject and a verb (a heading may be a label) | Two front ends, one set of classes: the classes never knew which one was asking. | We now have two front ends. The classes do not know which one is asking. |
| The thing first | What changes is where the rules live. | A class changes where the rules live. |
| The thing first | Getting stuck is where most of the learning happens. | You learn most when you are stuck. |
| A colon brings in a list or an example, never the main point | Where does the rule live? Nowhere: every line has to remember it. | The rule is not in one place. Every line has to remember it. |
| No reversals or mirror pairs | The first thing the cell does is the last thing it shows. | The cell prints this line first, so it is at the top of the output. |
| End on the fact, not a saying | *"Has a" bends where "is a" breaks.* | (Cut it.) |
| No planning words or private metaphors | *no top*, *floor*, *a door left open*, *that is sequence, our third question* | (Say it plainly, or cut it.) |

The line in an answer fold is always *Here is one answer. Yours may be different
and work too.*

<a id="invitations"></a>
### Tasks Are Invitations

A task is a question, a challenge, or a "let's see what happens when…". The
steps for doing it, once it is posed, may be plain instructions.

| Weaker | Better |
|---|---|
| Write a loop that counts backwards. | Can you make the loop count backwards? |
| Explain what happens when the list is empty. | What happens to the total when the list is empty? |

<a id="feelings"></a>
### Name a Feeling Rarely, With a Route

Say once that a step is hard, with what to do about it: *if this feels like hard
work, open the hint under the cell, or come back after the next section*.

<a id="no-reader-claims"></a>
### Say What an Idea Does

Never say what feels natural, right or obvious to the reader. The options of a
predict block follow the same rule.

| Weaker | Better |
|---|---|
| Adding the exponents feels natural. | This adds the exponents. |
| A bigger number sounds like further along. | This reads the bigger number as a distance along. |
| *obviously*, *of course*, *clearly*, *everyone*, *most people*, *just* before a step | (Cut it.) |

`tests/test_house_style.py` flags the common phrases.

<a id="before-and-after"></a>
### Two Pairs From Real Pages

| Page | Before | After |
|---|---|---|
| `lists-and-sequences` | Which scores will each version keep? Run the cell to check. | Which scores will each version keep? Write your guess in a comment first. Then run the cell. Did the two versions agree with each other, and with you? |
| `finding-things-practice` | Write a function that finds *all* the indexes where a target appears. | Our search stops at the first match. Can you make one that keeps going, and returns every index where the target appears? What should it return when there are none? |

<a id="stuck"></a>
## When a Reader Is Stuck

Help waits for an attempt.

| Help | What it gives | Example |
|---|---|---|
| First hint | A question about what the reader can see and what they expected | *What does the last line of the error name?* |
| Second hint | Steps, ending in something to think about and a related problem | |
| Third hint, if there is one | The shape of the code with a gap in it | |
| Answer | One good answer, in a fold the reader opens. No hint gives it | *Here is one answer. Yours may be different and work too.* |

- "I'm not sure yet" is always a choice in a prediction, and it leads to a hint.
- A "your turn" cell gets staged hints. A worked cell does not.
- Say where help is (a hint, the Reference panel, an earlier page) once, at the
  place it is needed.

<a id="code"></a>
## Code

- **Short cells**, five to fifteen lines. A thirty-line cell usually has two
  ideas in it.
- **Every import has a reason** the reader can be given now.
- **Deliberate failure teaches.** A cell that divides by zero beats a paragraph
  saying it would. Say that it is meant to fail.
- **Names read as words**: `count`, `total` and `midpoint`, not `n`, `s` and
  `m`. Keep `a`, `b`, `c` for a quadratic, `i`, `j` for an index and `x`, `y`
  for a coordinate.
- **Discover, then name, applies to variables.** Call it `state` until the page
  has said *stationary distribution*.
- **Comments say why**, never what the code already says. `# average the two
  coordinates` above `midpoint = (x1 + x2) / 2` adds nothing.
- <a id="show-what-changed"></a>**Show only what changed.** Put code the reader
  has already seen in one setup cell or a shared include. Where a whole class
  must be repeated to add one method, mark the new lines with a comment.
- **Every number is run** before it is published. No test reads prose, so nothing
  else catches a wrong number in an answer.

A "your turn" stub follows none of these.

<a id="terms"></a>
## Terms

Define every technical term once, where it first appears, in words the reader
already has. ([Marking a term](../docs/WRITING_TUTORIALS.md#marking-a-term) is
how.) These are settled:

| Use | Not | Because |
|---|---|---|
| **power**, **exponent**: $x^2$, $2^n$ | *index*, *indices* for exponents | *Index* is kept for a position in a list, `list[i]`, and for a summation bound. The syllabus says *laws of indices*; recognise it, and say power. |
| **mathematical function** $f(x) = x^2$, apart from **Python function** `def f(x):` | mixing the two silently | One is a mapping. The other is a subroutine that may have side effects, and may not be a mapping at all. |
| **spread** for data; **`range()`** for the Python function | "range" on its own | The two are unrelated, and both appear on one page. |
| **set** $\{1, 2, 3\}$ | *list*, when order does not matter | A set has no repeats and no order. |

<a id="checklist"></a>
## Before a Page Ships

- [ ] The page opens by running or showing something, and asks about it.
      ([discover, then name](#discover-then-name))
- [ ] There is a moment to predict, and the page waits.
      ([predict](#predict-then-run))
- [ ] No line says right, wrong, correct or not yet. ([no verdicts](#no-verdicts))
- [ ] Every task is a question, a challenge or an invitation.
      ([invitations](#invitations))
- [ ] Every sentence is plain, with no phrasal verbs.
      ([plain language](#plain-language))
- [ ] Every sentence has somebody doing something, and no paragraph ends on a
      saying. ([say it directly](#say-it-directly))
- [ ] A feeling is named rarely, and with a route. ([feelings](#feelings))
- [ ] No line says what feels natural or obvious.
      ([no reader claims](#no-reader-claims))
- [ ] Every task has a first step anyone can take, and more above it.
      ([low floor](#low-floor-high-ceiling))
- [ ] The practice page has problems from earlier pages.
      ([nothing taught once](#nothing-taught-once))
- [ ] The world is one a reader would choose, and invented data is called
      invented. ([worlds](#choice-of-world))
- [ ] Every term is defined where it first appears. ([terms](#terms))
- [ ] Every number is run, and every cell is short. ([code](#code))
- [ ] There is something real to read or watch. ([page shapes](#page-shapes))

The mechanical checks are in
[`docs/WRITING_TUTORIALS.md`](../docs/WRITING_TUTORIALS.md#before-you-open-a-pull-request).
