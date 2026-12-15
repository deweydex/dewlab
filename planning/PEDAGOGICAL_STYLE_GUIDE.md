# Pedagogical Style Guide

This is an invitation to think about teaching, not a specification for a
tutorial. A page that departs from every suggestion here and helps somebody
learn is a good page. A page that follows every suggestion and leaves its
reader confused has not achieved what we intended.

We welcome different approaches, including approaches we have not tried.
The questions below are a way of discussing our choices as educators.
[How dewlab thinks](../docs/HOW_DEWLAB_THINKS.md) distinguishes these choices
from the technical requirements that protect learners' work.
[Writing tutorials](../docs/WRITING_TUTORIALS.md) explains the available tools.

Cite sections by their anchors, such as `PEDAGOGICAL_STYLE_GUIDE.md#voice`.

<a id="who-reads-this"></a>
## Who Are We Writing For?

Much of dewlab began with adult learners in further education in Ireland.
Our readers bring different experiences: some already write programs, some
are returning to mathematics after years away, and others are learning
through English as an additional language. Some use a phone, a screen reader,
or a computer with a poor connection.

What can we reasonably expect a reader to know? Which knowledge does this
page assume, and where might somebody find it if they have not met it yet?
We can offer a way in without assuming that everybody needs the same amount
of explanation.

Consider someone working independently without a teacher nearby as well as
someone learning in a classroom. A page might be a brief explanation, a
long exploration, a reference or part of a larger project. Its length and
pace should follow its purpose, not a prescribed amount of time.

<a id="how-learning-happens"></a>
<a id="how-learning-happens-here"></a>
## What Are We Helping Someone Understand?

It helps to identify what we hope a reader will be able to explain, notice,
use or create after working with the material. This is different from
finishing a page or successfully running its code.

For instance, a learner might be able to write a loop by copying an example
without understanding why the initial value of a running total belongs
outside the loop. A good explanation or problem gives us an opportunity to
investigate that distinction.

A page need not teach only one idea. Sometimes bringing several ideas
together is the point. Sometimes a short explanation of a single symbol
is what a learner needs.

<a id="discover-then-name"></a>
<a id="predict-then-run"></a>
<a id="mistakes"></a>
## How Can We Explore It Together?

We might begin with a question, a useful problem, an explanation, a picture,
a worked example or a program. What matters is what the opening makes
possible for the learner.

One approach is to give an idea a name after we have encountered it. For
example, we can halve a sorted list repeatedly before introducing the name
*binary search*. In another context, naming and defining the idea first
will make the exploration easier to follow.

A prediction can give us a reason to run a cell: we have something to
compare with its output. Predictions are particularly useful where two
plausible ways of thinking lead to different results. A written prediction,
a conversation, or a moment to think may each serve that purpose. There
is no required number of predictions, and many pages do not need one.

We can make our own mistakes visible. If we place the initial value of a
total inside a loop, what happens? Rather than introducing an imaginary
learner who gets it wrong, we can try the idea ourselves and examine the
result together.

<a id="choice-of-world"></a>
### Meaningful Contexts

Examples can give learners a reason to care about an idea. A simple numerical
example may make a pattern easier to see; a real dataset may give us a
question that we could not otherwise ask. Offering different contexts is
useful when the choice is meaningful, rather than when it adds reading
without adding understanding.

Explain any background knowledge the problem needs. Credit real data and
make clear when data is invented. See [choosing a context](../docs/WRITING_TUTORIALS.md#choosing-a-context)
for the tools available to authors.

<a id="no-verdicts"></a>
<a id="closer-look"></a>
<a id="stuck"></a>
<a id="when-a-reader-is-stuck"></a>
## Where Might Difficulties Arise?

Our aim is to help a learner make sense of the work, not to make a judgement
about the learner. We can say that an answer is incorrect, explain why a
method fails, or compare the output of two approaches. The distinction is
between evaluating the work and evaluating the person.

We can anticipate misconceptions without assuming that a reader holds them.
Consider why a plausible idea might lead to an unexpected result, and what
example would help us see the difference. Sometimes this deserves a page
of its own; sometimes a sentence, a diagram or a contrasting example is enough.

Help can take many forms. A question may draw attention to a particular
line; a worked example may make a difficult step visible; a hint may suggest
a direction without completing the problem. A full explanation is sometimes
the most useful starting point.

For example, if a loop keeps returning the last number rather than the sum,
we could ask where the total is initialised, show the value at each iteration,
or compare two versions of the loop. Which of those would help this reader
understand what is happening?

We want learners to have room to struggle productively, and a route to help
when that struggle is no longer useful. There is no prescribed number or
sequence of hints.

<a id="worked-completed-own"></a>
<a id="nothing-taught-once"></a>
<a id="low-floor-high-ceiling"></a>
## What Opportunities Are There for Practice?

Practice should give us something worth thinking about. A series of almost
identical exercises may help us become fluent, but it does not necessarily
help us decide when or why to use a method.

We can move from worked examples to partially completed tasks and then to
independent work, or begin with an interesting problem and develop the
tools needed to solve it. An open problem may invite several approaches.
A small change to a familiar problem may reveal a surprisingly different
idea.

Consider how learners can return to earlier material and make connections
between topics. A mixed problem can ask us to choose a method instead of
being told which method to use. There is no quota of earlier problems,
practice pages or mixed sets.

A task can have an accessible starting point without making the eventual
problem trivial. Consider opportunities to extend a solution, invent a
new example, test a claim, compare methods, or ask a question of our own.
Not every task needs to do all of these things.

<a id="page-shapes"></a>
## Possible Page Shapes

These are useful forms, not required components of every course. The
[templates](../docs/templates/README.md) demonstrate some of them.

| Shape | When it might help |
|---|---|
| Tutorial | Developing an idea through explanation, exploration and examples |
| Practice page | Trying the idea in different problems and settings |
| Mixed set | Choosing and combining methods from earlier learning |
| Making task | Creating something that belongs to the learner |
| Project brief | Connecting ideas in a larger investigation or piece of work |
| Closer look | Exploring a subtle distinction, misconception or interesting question |
| Context page | Exploring applications, history or background |

Use a structure that serves the material. Reflection, challenges, further
reading, worked answers and links to other pages are available where useful.
A project may have a rubric if understanding the expectations helps learners.

<a id="voice"></a>
## Writing With the Learner

<a id="plain-and-alive"></a>
### Plain and Alive

We write as teachers accompanying somebody through an idea. *We* and *let's*
can help make an exploration shared; *you* is useful when speaking about the
reader's own choices or work. These are possibilities, not words that need to
appear in every paragraph.

We can vary sentence openings, use paragraphs for connected thinking and lists
where they make a sequence or comparison clearer. A page should sound like
a person who has something interesting to explain.

<a id="plain-language"></a>
### Plain Language

Use familiar words where they express the meaning accurately. Introduce
technical vocabulary when it is useful and explain it in language the reader
can follow. Short sentences often help, but connected sentences can also
make relationships clearer. Avoid unnecessarily abstract wording and idioms
that depend on local knowledge.

Accessibility is part of the teaching, not a matter of stylistic preference.
Use meaningful headings, describe informative images, and avoid relying
on colour alone. Consider what a reader would learn if they could not see
a diagram or use a mouse.

<a id="say-it-directly"></a>
<a id="two-pairs-from-real-pages"></a>
<a id="before-and-after"></a>
### Examples of Editorial Choices

The alternatives below illustrate how a change can make the idea or the
purpose clearer. They are not automatic replacements.

| Less helpful in this context | Another way to write it |
|---|---|
| The deciding can be tested if it is kept apart from the asking. | You can test the code that decides if it is in its own function. |
| Where does the rule live? Nowhere: every line has to remember it. | The rule is not in one place. Every line has to remember it. |
| Which scores will each version keep? Run the cell to check. | Which scores will each version keep? We can write our guesses before running the cell, then compare them with the results. |
| Write a function that finds all the indexes where a target appears. | Our search stops at the first match. Can we make one that keeps going? What should it return if there are no matches? |

<a id="invitations"></a>
### Tasks Are Invitations

Make the purpose of a task and the next step clear. A question such as
"Can we make this loop count backwards?" can invite investigation. Direct
instructions can be useful when the action is mechanical, when the sequence
matters, or when ambiguity would distract from the learning. We need not
turn every instruction into a question.

<a id="feelings"></a>
<a id="name-a-feeling-rarely-with-a-route"></a>
<a id="say-what-an-idea-does"></a>
<a id="no-reader-claims"></a>
### Respecting the Reader's Experience

An idea that is familiar to us may be new to the reader. Instead of assuming
what is obvious, describe what the idea does and why it matters. Acknowledge
difficulty where useful and offer a way forward rather than a judgement.
Words such as "correct", "wrong" or "natural" can have legitimate meanings in
mathematics, code and other contexts; their meaning in the sentence matters.

The phrase scan in `tests/test_house_style.py` is an advisory prompt for
editorial review, not a test of the quality of a tutorial.

<a id="code"></a>
## Code and Mathematics

Code is part of our explanation. A short cell can make a particular idea
visible, while a longer program can make the relationship between several
parts visible. Choose names and comments that help readers understand the
code. Sometimes a comment explaining what a line does is exactly what a
beginner needs; elsewhere, a comment about why we chose that approach is
more useful.

<a id="show-what-changed"></a>
When comparing versions, highlighting what changed may help a learner focus.
Showing the complete program may be more helpful if they need to understand
how the parts fit together. Avoid hiding important ideas in setup code just
to make an example shorter.

Check that examples, calculations, expected outputs and worked answers are
accurate. A deliberate error or incomplete program can be useful teaching
material when the reader understands its purpose.

<a id="terms"></a>
## Terms

Introduce terms when they become useful, and revisit them where needed.
The [glossary tools](../docs/WRITING_TUTORIALS.md#marking-a-term) help make
definitions available beyond the page where they first appear.

Some words have different meanings in different settings. For example,
a mathematical function and a Python function are related but not identical;
the range of a dataset and Python's `range()` are different ideas. Learners
may encounter both "laws of indices" and "laws of exponents" in other
materials. Explaining these connections is often more useful than enforcing
a single vocabulary.

<a id="checklist"></a>
<a id="before-a-page-ships"></a>
## How Do We Know Whether the Material Is Useful?

Before sharing a page, consider reading it from the perspective of somebody
meeting the material for the first time:

- What are we hoping they will understand, and is that purpose visible?
- Is there a way into the material, including for someone missing background
  knowledge? Are the explanations and tasks clear?
- Where can a learner try an idea, ask a question, or make sense of an
  unexpected result? Is there help when needed?
- Does the material offer worthwhile opportunities to practise or apply what
  we are learning, where appropriate?
- Have we checked the accuracy and accessibility of the material?

These are prompts for discussion, not a checklist that a page must pass.
The best evidence comes from using the material: the questions learners ask,
what they explain, the work they produce, where they get stuck and what they
can do later. Finishing a tutorial, running its cells or following this guide
is not itself evidence that learning has happened.

We welcome feedback and revisions, including suggestions that challenge this
guide. The aim is better teaching, not uniform pages. For technical checks,
see [Writing tutorials](../docs/WRITING_TUTORIALS.md#before-you-open-a-pull-request).
