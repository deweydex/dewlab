---
title: "The Team Project"
year: "2026-2027"
version: 2026.12.16.1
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

What happens when the menu you wrote calls a function someone else
is still working on? Over the next several weeks, we’ll work in teams
of three to five to design, build, release and review a program.
Part of the challenge is agreeing how our pieces will work together
while each of us is still making decisions about our own code.

The dates, submission arrangements and assessment details come from your
teacher. This brief describes the project itself and offers a way of
organising the work so that everyone has a part in designing it.

## What you are being asked to do

Your team will choose an interactive game or tool and share three working
releases. The following ideas are starting points, rather than lists of
features that every project must include.

- **A text adventure.** Imagine a place somebody can explore. A dictionary
  can describe the rooms and their connections. Could a player discover
  information in one room that helps them solve a puzzle in another?
- **A cipher tool.** A program might help two people exchange puzzles.
  What would a person trying to decipher a message need? Perhaps they
  could compare possible decodings, or create a puzzle of their own.
- **A pixel-art editor.** A picture can be represented as a grid, with
  operations for drawing and transforming it. What would let somebody
  create a new picture rather than work only with the examples we supply?
- **A quiz or guessing game.** What could a player discover over several
  rounds? The game might offer clues, vary its questions or remember
  earlier guesses.

Your own proposal is also welcome. The program needs an interaction that
can be repeated, a way to finish, and data that it uses or keeps during
the interaction. [From cells to a program](tutorial:from-cells-to-a-program)
has examples of these pieces working together.

It helps to imagine a particular person using the first version. What
would they be able to accomplish? A small working example, such as a
puzzle with two rooms, gives us something to develop and investigate
early on. If a larger idea needs an external service or unfamiliar
library, a version with local data may allow us to explore its central
problem first.

## Three releases, not one deadline

A *release* is a version that somebody outside the team can use. A
program may change quite considerably between its first and third
releases. Each version gives us an opportunity to examine what we have
built and make decisions about what comes next.

| | What it is | A question for the team |
|---|---|---|
| **Release 1** | A small, usable version with the pieces connected | What have we learned about our initial design? |
| **Release 2** | The main features, developed and tested | How well does the program serve its purpose? |
| **Release 3** | A revised, documented version | Can somebody use and understand it independently? |

**Every release:**

- [ ] can be run and used by somebody outside the team;
- [ ] has a version number and a date;
- [ ] has a line in the change log saying what changed;
- [ ] is kept when the next version comes out;
- [ ] has a record of the tests and feedback that informed it.

Here is a first release of a text adventure. Two rooms and their exits
are enough to have a place a player can move around. What sequence of
rooms would we visit if we entered `north`, `east`, `south` and
`quit`? The program lets us try it.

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

Even a small version gives us interesting questions. Does every exit
lead to a room that exists? What happens when a player uses a direction
that isn't available? Could we create a map with a one-way passage?

In a second release, we might add a puzzle, objects to collect or a goal
for the player. A third might develop the clues in response to feedback,
improve the menu, and give someone else enough information to create
their own map. Our first release can help us discover which of those
directions is worth pursuing.

## Working on one thing at once

Suppose one of us is building the menu for the text adventure
while someone else is writing the code that moves the player.
Can we start testing the menu before the movement code is ready?

An *interface* is the agreement between those two parts of the
program. For example, we could agree on what the menu supplies
and what it gets back.

| What we agree on | Our example |
|---|---|
| Function call | `move_player(room, direction, exits)` |
| Inputs | A room name, a direction and the dictionary of exits |
| Return value | The destination room, or the current room if there is no exit in that direction |
| What stays the same | The function leaves the dictionary of exits unchanged |

With the two rooms above, what should we get back for each call?

- `move_player("hall", "north", exits)`
- `move_player("library", "east", exits)`

For now, the person building the menu could use a temporary function
that always returns the current room. Which of our two examples would
that pass? Once we connect the movement code, we can try both again.
What would we look for on the screen to check that the menu actually
uses the room the function returns?

Each project will have its own interfaces. The templates in
[From cells to a program](tutorial:from-cells-to-a-program#templates-for-a-team)
offer a place to record them, as well as a shared plan and team charter.
Those agreements can change as the team learns more about its design.

There are several decisions to make as the work develops:

1. How can we share the work so that each person has opportunities to
   design, write, test and review code?
2. Which parts need to be developed together, and which can be worked on
   independently?
3. How often can we combine our changes and run the program together?
4. Where can we record a question or a change that affects another
   person's work?

We can revisit these decisions between releases. Rotating
responsibilities may also give members a chance to investigate a part
of the program they have not worked on before.

## Reviewing each other's work

In [Reviewing code and reflecting on your work](tutorial:critique-and-reflection),
we explored a partner's program. Now the code we review is part of a
program that we are developing together. Understanding somebody else's
piece may help us make our own piece work with it.

A review might begin with a particular example: a player chooses an
exit that leads to the library. Can we trace that action through the
menu and movement function? We might then explore an invalid direction
or a room with no exits. The interface agreement gives us something
against which to compare our predictions.

Other questions arise as we read:

- Does the code communicate its purpose through its names and structure?
- Are there assumptions about inputs that the other pieces need to know?
- Have two of us implemented related operations in different ways?
  Could the program share one function, or is there a reason to keep
  them separate?

[Reading an error message](tutorial:reading-an-error-message) and
[Finding bugs in bigger programs](tutorial:when-it-goes-wrong) offer
ways of investigating unexpected behaviour. The review checklist in
[From cells to a program](tutorial:from-cells-to-a-program#templates-for-a-team)
can serve as a starting point for the team's conversations.

A short note can capture a decision and the reason for it. For
example, “We kept the player in the library after an invalid move,
but added a list of exits because our tester thought the game had
stopped.” Would that change help the next person who plays?

### After the last release

By now we have three versions, a change log, tests and perhaps feedback
from somebody who used the program. These give us material for reflecting
on the work.

- Where did our understanding of the problem change? Which release
  shows that change?
- Which technical decision are we particularly interested in, and why?
- What did you learn from another member of the team? What did you
  contribute to their learning?
- How did we organise the work? Did our arrangements give everyone
  opportunities to design and develop software?
- If we were beginning another project together, what would we retain
  or change about our approach?

## A last thing

There will be occasions when a part of the program takes longer than
expected or two pieces rely on different assumptions. A routine for
sharing progress and questions can make those occasions an opportunity
to learn together.

What would help a member of your team ask for help with a difficult
function? Perhaps two people could trace an example, compare alternative
solutions or agree on a smaller version to investigate. The person
working on the function can then continue with the benefit of that
conversation. Learning how to support one another's work is part of
learning to develop software as a team.

## Where to read more

Fowler, M. (2006). *Continuous Integration*.
<https://martinfowler.com/articles/continuousIntegration.html>. This
article describes a way for developers to combine and test their work
regularly, rather than integrating all the pieces at the end of a
project.

Tantacrul (2025). *How We Designed Audacity 4.*
<https://www.youtube.com/watch?v=QYM3TWf_G38>. This video follows the
design of a new version of a widely used program, including the
decisions about existing behaviour and proposed changes. It is about
fifty-three minutes long.
