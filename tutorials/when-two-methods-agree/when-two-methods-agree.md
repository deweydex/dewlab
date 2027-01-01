---
title: "Checking: a closer look at two methods that agree"
year: "2026-2027"
version: 2027.01.01.1
---

# Checking: a closer look at two methods that agree

In [The Monty Hall problem](tutorial:three-doors#three-cases-you-can-count),
a simulation said two thirds, and counting the cases said two thirds. When
two different methods give the same answer, we can take it as a check.
Here are two ideas about what that agreement shows. Both are reasonable, and they
cannot both be true.

**Idea A.** Two methods that agree are both right. If one had a mistake,
they would disagree.

**Idea B.** Two methods can agree because they share the same mistake.
Agreement shows that they calculate the same thing. It does not show that
the thing is what we wanted.

## An experiment

Somebody wants the average score of one roll of a die. They find it two
ways. First they count: add up the faces and divide by how many there are.
Then they check with a simulation of 10,000 rolls. Both methods use the
same description of a die.

```python exec
id: an-experiment-1
import random

faces = [0, 1, 2, 3, 4, 5]
counted = sum(faces) / len(faces)

rolls = [random.randint(0, 5) for roll in range(10000)]
simulated = sum(rolls) / len(rolls)

print("counted:  ", counted)
print("simulated:", round(simulated, 2))
```

The two methods agree: 2.5, and about 2.5. Idea A treats that agreement as
evidence that the average roll of a die is 2.5. Idea B points out that both
methods could share a mistake.

The next cell finds the average of the faces of a real die, 1 to 6.

```python exec
id: an-experiment-2
real_faces = [1, 2, 3, 4, 5, 6]
print(sum(real_faces) / len(real_faces))
```

```predict
type: choice

Before you run it: will a real die also average 2.5?

- Yes
  - This is what idea A predicts: two methods agree, so 2.5 is right.
- No
  - This is what idea B allows: both methods could share a mistake.
```

It prints 3.5. A real die has faces 1 to 6, not 0 to 5. Both methods were
built from the same wrong picture of a die, so both gave the same wrong
answer. Idea B matches what happened.

Can you fix both methods, and check that they now agree on 3.5?

<details class="dl-answer"><summary>the two changes</summary>

`faces = [1, 2, 3, 4, 5, 6]`, and `random.randint(1, 6)`. The counted
average is 3.5, and the simulated one is about 3.5. They agree again, and
this time the picture of the die matches a real one.

</details>

## What each idea counts

Each method has two parts: a description of the die, and a way of
calculating from that description. A second method gives a different way
of calculating. It catches a mistake in the arithmetic, a loop that stops
one step early, or a wrong sign. Those mistakes belong to one method, so
the other method does not make them, and the answers differ.

Idea A counts mistakes of that kind. Idea B counts them too, and adds a
second kind: a mistake in the description. The faces of the die, the rules
of a game and the question we ask are all part of the description. Every
method built on it receives the same mistake, so the answers still agree.

In the experiment, both methods used the faces 0 to 5. The slider below
sets how many rolls the simulation makes. The counted average does not
depend on the rolls. The cell also shows the average of a real die, 1 to 6.

```python exec
id: what-each-idea-counts-1
import random

rolls = slider("rolls", 10, 5000, step=10, value=100, id="rolls").value

counted = sum([0, 1, 2, 3, 4, 5]) / 6
simulated = sum([random.randint(0, 5) for roll in range(rolls)]) / rolls

print("counted, faces 0 to 5:  ", counted)
print("simulated, faces 0 to 5:", round(simulated, 2))
print("a real die, faces 1 to 6:", sum([1, 2, 3, 4, 5, 6]) / 6)
```

Move the slider from 10 up to 5,000. What happens to the gap between the
first two lines? Does the third line move?

A second method is most useful when it starts somewhere different. For a
die, that might mean rolling a physical die by hand 60 times, rather than
simulating the same zero-to-five model again.

## Where else it happens

On the Monty Hall page, the careless host made "one in two" true. Here is
a count of the careless host's game, the way the page counted the three
cases.

```python exec
id: where-else-it-happens-1
import itertools

doors = ["door 1", "door 2", "door 3"]
finished = 0
switching_wins = 0
for car, first_pick, opened in itertools.product(doors, repeat=3):
    # The host cannot open your door, and opening the car spoils the game.
    if opened != first_pick and opened != car:
        finished = finished + 1
        if first_pick != car:
            switching_wins = switching_wins + 1
print(switching_wins, "of", finished)
```

It prints `6 of 12`, one in two, and the careless-host simulation on that
page also gave about one in two. The two methods agree. What would you
need to check, to know whether one in two is the answer for the TV show?

## Where to read more

Richard Feynman's lecture *Cargo Cult Science* (Caltech, 1974) is about
fooling yourself, and about the checks that stop it. The text is widely
reprinted, including in *Surely You're Joking, Mr. Feynman!*
