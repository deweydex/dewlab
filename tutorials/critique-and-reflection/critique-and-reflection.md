---
title: "Reviewing code and reflecting on your work"
year: "2026-2027"
version: 2026.11.30.1
covers:
  part-1-reading-your-own-code:
    covers: [PDP-LO11]
  part-2-reading-someone-elses-code:
    covers: [PDP-LO11]
---

# Reviewing code and reflecting on your work

In [A program of your own](tutorial:a-program-of-your-own), we worked
towards a first release of a program. Before moving on to a team project,
we have an opportunity to consider that work from two perspectives:
our own, and that of somebody encountering the program for the first time.

To *reflect* is to examine our own work and decisions to understand
what we have learned and what we might do differently. Our code, earlier
plans, test results and conversations can provide evidence for that
reflection. **Your notes**, in the **Notes** panel, offers a space for
recording these observations in this browser.

We can revisit these questions after any substantial piece of work.

## Part 1: reading your own code

Having a copy of the program alongside our original plan and tests will
help us connect the following questions to particular parts of the work.

**If you started again, what would you change?** Which decisions helped
you get to a working release? Which might you make differently, given
what you now know? A particular example from the code or plan can help
explain why.

**Where did you encounter a difficulty, and what helped you continue?**
Perhaps you tested a smaller example, asked somebody a question, revisited
an earlier tutorial or tried a different approach. What did that experience
teach you about how to investigate a problem?

**What do your names, docstrings and functions tell a reader?** Imagine a
classmate trying to understand the program without an explanation from
you. Where could they find the purpose of each function, its inputs and
its result? Which part communicates its purpose well, and which might
benefit from a revision?

**What evidence do you have that it works?** Which behaviour have your
tests checked? Is there a case or assumption you would investigate next?

## Part 2: reading someone else's code

Working with a partner gives us a chance to practise *code review*:
examining someone else's code and discussing how it meets its purpose.
We can exchange programs and the description of what each is intended
to do. The aim is to understand the work and offer useful feedback,
rather than to evaluate the person who wrote it.

**How is the program organised?** Where does execution begin? Could you
trace an example input through the functions to the output? How does
this organisation compare with the choices you made in your own work?

**What is one thing they did that is especially clear?** Say what makes
it work well: a name, a function doing one job, a docstring that answered
your question before you asked it.

**Where did you have to read twice?** Describe what you expected, and
what the code did. The point is to help your partner see their code as a
new reader does. "I expected `score` to be a number, and it was a list" is
useful. "This is confusing" does not help them find the line.

**What could we test together?** Is there a case that neither of you
has considered yet? We might predict the result, run the program and
discuss what the result tells us.

Once we have both read the programs, we can exchange our observations.
Questions and suggestions give the author room to explain their choices.
Each of us can then choose a change to investigate, or explain why we
would retain the original approach.

## Part 3: looking ahead

Next comes [The Team Project](tutorial:the-team-project): a program built
in a group of three to five, over several weeks, released three times. The
examples in [From cells to a program](tutorial:from-cells-to-a-program)
provide some starting points for organising the code. The review skills
we have practised here can help the team understand and combine work
written by different members.

**What would you like to learn through the team project?** Perhaps there
is a technical idea you want to explore, or a way of working with others
you want to try. Recording a few specific questions now gives us a
starting point for reflecting on the project when it ends.

## Where to read more

Google. *How to Do a Code Review*.
<https://google.github.io/eng-practices/review/reviewer/>. This is the
professional version of Part 2. It explains what a reviewer looks for, and
how to say it usefully.

Tantacrul (2018). *Music Software & Bad Interface Design: Avid's
Sibelius.* <https://www.youtube.com/watch?v=dKx1wnXClcI>. Martin Keary,
who designs music software, reviews a well-known program in detail. It is
a model for reading someone else's work closely and saying clearly what
does not work, and why. It is about twenty-two minutes long.
