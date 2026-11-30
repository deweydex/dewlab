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

Imagine opening your program three months from now. You remember what
you wanted to make, but you have forgotten how the code works. What
would you want to find in the file?

In [A program of your own](tutorial:a-program-of-your-own), we worked
towards a first release. Now we have something we can return to: the
program itself, perhaps an early plan, a few tests and the decisions we
made along the way. We can use these to consider both what we have
learned and what we might do differently in another project.

That is part of what we mean by *reflection*. There is room for your
observations in **Your notes**, in the **Notes** panel, which saves them
in this browser. The questions on this page are useful whenever you have
a piece of work you want to revisit.

## Part 1: reading your own code

We can begin with an example of the program in use. What goes in, what
happens to it and what comes out? Having the code and an earlier plan
beside one another gives us a chance to see where our original ideas
changed during development.

- Which decision helped you make progress? Perhaps a function you
  split in two, a smaller problem you solved first, or a particular
  way of representing the data.
- Was there a point where you needed to reconsider your approach?
  What prompted that change?
- What would you like to understand better, even now that you have
  a working program?

A useful way to investigate the code itself is to follow one input
through it. Consider the names of the variables, the arguments passed
to a function and the values it returns. Where would a reader find the
information they need to understand that journey? There may be a name
you would change, a comment worth adding or an explanation that already
does exactly what you need.

Our tests tell another part of the story. What behaviour have they
actually checked? A particular case we tested, or one we overlooked,
might give us a new question about the program. For instance, a function
that works for a particular list might rely on that list having at least
one element. Is that an assumption we intend to make?

The aim of this reading is to have something concrete to discuss with
a partner: one decision worth explaining and one part of the program
you would like to explore further.

## Part 2: reading someone else's code

A *code review* is a conversation about a piece of code, informed by
reading it closely. With a partner, we can exchange our programs and
a short description of what each is intended to do. We may discover
an entirely different way of approaching a problem similar to our own.

For the first few minutes, each person has the opportunity to explore
the other program independently. There are several ways into it.

**Follow an example.** How does the program begin, and how does the data
move between its functions? We can choose a small input and trace what
we expect to happen, then run the program to see what it actually does.

**Look at the decisions.** Perhaps your partner has used a dictionary
where you would have used a list, or written a loop differently.
What does that choice make possible? What would change if the program
needed to support a new kind of input?

**Notice where an explanation would be useful.** A question grounded
in a particular line gives us something to talk about. For example:
"I expected `score` to hold a number, but it contains a list. What do
the elements of the list represent?" We can also point to a name or
docstring that helped us understand the program and explain why.

Once we have both explored the code, we can compare our observations.
One possibility is to design a test together for an input neither of
us has considered. If the result differs from our prediction, we can
investigate the reason, including whether our prediction reflected the
purpose of the program in the first place.

A review need not end in a change to the code. Sometimes the conversation
reveals a reason for keeping a particular design; sometimes it opens up
a new possibility. In either case, a short note of the decision and its
reason gives us something to return to in a later release.

## Part 3: looking ahead

In [The Team Project](tutorial:the-team-project), three to five people
will develop a program together over several weeks, sharing three
working releases. We will encounter code written by other members of
the team as part of our own work. The interface agreements introduced
in [From cells to a program](tutorial:from-cells-to-a-program) and the
conversations we have just practised can help us understand how those
pieces fit together.

What would you like to learn through the team project? There may be a
technical idea that interests you, a way of organising your work you
would like to try, or something from your partner's program that you
want to investigate. A question recorded now can become a starting
point for reflection when the project ends.

## Where to read more

Google. *How to Do a Code Review*.
<https://google.github.io/eng-practices/review/reviewer/>. These guides
consider what to examine in a review and how to discuss changes with
the person who wrote the code.

Tantacrul (2018). *Music Software & Bad Interface Design: Avid's
Sibelius.* <https://www.youtube.com/watch?v=dKx1wnXClcI>. Martin Keary,
who designs music software, reviews a well-known program in detail.
The review offers an example of using particular interactions to
explain the consequences of design choices. It is about twenty-two
minutes long.
