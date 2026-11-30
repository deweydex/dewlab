---
title: "The Team Project"
year: "2026-2027"
version: 2026.11.30.1
covers:
  what-you-are-being-asked-to-do:
    covers: [PDP-LO12]
  three-releases-not-one-deadline:
    covers: [PDP-LO12]
  working-on-one-thing-at-once:
    covers: [PDP-LO12]
  reviewing-each-others-work:
    covers: [PDP-LO12]
---

# The Team Project

This *brief* describes a project in which a group of three to five people
will design, develop, release and review a program over several weeks.
It gives us a shared starting point for choosing a project, organising
our work and examining what we learn. Your teacher will provide the
class-specific dates, submission requirements and assessment details.

The learning outcome is as much about the development process as the
finished software: we will make decisions together, share working
versions, review evidence and develop the program over time.

## What you are being asked to do

As a group of three to five, you will build a small game or tool in one
of the worlds, and release it three times. Here are some that fit:

- **A text adventure.** Rooms kept in a dictionary, and a `while True`
  loop that asks where to go next.
- **A cipher tool.** Code, decode and crack messages, from a menu.
- **A pixel-art editor.** A picture kept as a list of lists, with commands
  to draw on it, mirror it and print it.
- **A quiz** about dinosaurs, planets, or anything your team knows well:
  questions in a list, answers checked with care, and a score.

Your team could also propose its own interactive game or tool, with a
loop, a way to quit and some data the program keeps. Programming
Foundations and [From cells to a program](tutorial:from-cells-to-a-program)
offer tools for developing these ideas.

**What is the smallest useful version of your idea?** A project that
could be implemented by one person over a weekend is a useful starting
point for a team working over several weeks. The extra time gives us
room to explore alternatives, develop pieces independently, test their
interfaces and respond to feedback.

If the idea involves a login, an external service or an unfamiliar
library, could a first version use local data instead? We can keep the
central problem interesting while making its dependencies manageable.

## Three releases, not one deadline

A *release* is a version of the program that somebody outside the team
can use. Three releases give us three opportunities to see how our
ideas work in practice and use that evidence to guide the next version.

| | What it is | The question it answers |
|---|---|---|
| **Release 1** | A small, usable version with the pieces connected | Does our design work as a whole? |
| **Release 2** | The main features, developed and tested | Does it meet the purpose we agreed on? |
| **Release 3** | A revised, documented release | Can somebody use and understand it independently? |

**Every release:**

- [ ] works, so that somebody outside the team could use it;
- [ ] has a version number and a date;
- [ ] has a line in the change log saying what changed;
- [ ] is kept after the next release comes out;
- [ ] includes a short record of the tests and feedback that informed it.

Consider a first release of a text adventure: two rooms, a connection
between them and a way to quit. The sequence `north`, `east`, `south`,
`quit` exercises both valid and invalid moves. Could we predict which
room the player will be in after each input?

```python exec
id: three-releases-not-one-deadline-1
exits = {
    "hall": {"north": "library"},
    "library": {"south": "hall"},
}

room = "hall"
while True:
    print("You are in the", room + ". Exits:", ", ".join(exits[room]))
    move = input("Where now? ")
    if move == "quit":
        break
    if move in exits[room]:
        room = exits[room][move]
    else:
        print("You cannot go", move)
print("Goodbye.")
```

The example connects the room data, the interaction and the movement
rules into a playable program. Release 2 might add rooms, objects to
collect and a condition for winning. Release 3 could improve the
interface in response to feedback, extend the tests and document the
program for another player. Connecting the pieces early gives the team time to discover incompatible
assumptions while the program is still small.

## Working on one thing at once

Working on the same program means coordinating decisions as well as
code. The team can reduce unnecessary dependencies and make integration
a regular part of its work.

1. **Responsibilities.** How could we divide the program into meaningful
   pieces, giving every member opportunities to design and write code?
   For example, Ciara could develop the rooms, Dev the menu and Maeve
   the scoring rules. Responsibilities can rotate as the project grows.
2. **Interfaces.** If Dev's menu calls Ciara's function, both can agree
   on its name, inputs, return value and any side effects. Could a small
   example or test express that agreement?
3. **Shared decisions.** The interface agreement from
   [From cells to a program](tutorial:from-cells-to-a-program#templates-for-a-team)
   gives us a place to record the contract and revisit it if it changes.
4. **Integration.** Regularly combining and testing small changes helps
   reveal conflicting assumptions. A short update about the work in
   progress also helps others coordinate their own changes.

An interface agreement makes parallel work possible. For example, Dev
could test the menu with a temporary movement function while Ciara
implements the room logic. When the real function is available, both
can run the agreed tests and see whether the pieces fit.

## Reviewing each other's work

Each release gives us an opportunity to review code together. We can
consider readability, correctness and how well the implementation serves
the program's purpose. A question from another reader can reveal an
assumption worth discussing.

Some questions that can guide a review:

1. **Can I tell what this does without asking?** If not, the fix is
   usually a better name or one sentence of docstring, not more code.
2. **What happens if this gets something unexpected?** An empty list, a
   zero, a word where a number was expected. Which of these inputs are
   meaningful for this particular function, and what does its contract
   promise? [Reading an error message](tutorial:reading-an-error-message)
   and [Finding bugs in bigger programs](tutorial:when-it-goes-wrong)
   offer approaches to investigating them.
3. **Have we already written this somewhere else?** Two people often solve
   the same problem separately. That is normal, and worth catching.

A short record of the decisions and their reasons will help us revisit
them later. For example: "We are keeping the two scoring functions
separate because their rules may change independently." The review checklist
on [From cells to a program](tutorial:from-cells-to-a-program#templates-for-a-team)
has these questions ready to copy.

### After the last release

At the end, the versions, tests, reviews and change log give us evidence
of how the work developed. These questions offer a way to reflect on
both the software and the experience of building it together:

- What went differently from what you expected?
- Where did the time go, compared with where you thought it would go?
- With the same brief and a fresh start, what would you do differently?
- What did you learn from another member of the team, and what did you
  contribute to their learning?
- Which change between releases illustrates something the team learned?
- Did everyone have opportunities to write and review code? How might
  you organise another project differently?

## A last thing

Technical problems and coordination problems often overlap. A function
that is difficult to implement might also be blocking another member's
work. How can we make it easy to ask for help early, offer help and
explain a difficulty without taking over somebody else's contribution?

The team charter can establish a routine for sharing progress and
questions. If a member encounters a problem, we could investigate it
together, agree a smaller next step or temporarily adjust the plan.
Learning to develop software collaboratively is part of the project,
not separate from the technical work.

## Where to read more

Fowler, M. (2006). *Continuous Integration*.
<https://martinfowler.com/articles/continuousIntegration.html>. This
article describes the professional version of "release early, release
small". Teams merge and test everyone's work together all the time,
rather than once at the end.

Tantacrul (2025). *How We Designed Audacity 4.*
<https://www.youtube.com/watch?v=QYM3TWf_G38>. This video shows how a
team changed a program millions of people already use, a little at a
time, and then released a new version. It is about fifty-three minutes
long.
