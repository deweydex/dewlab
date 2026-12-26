---
title: "Make it: a simulation of your own"
year: "2026-2027"
version: 2026.12.26.1
worlds:
  living-systems: A forest that grows back after fires, as a grid of cells.
  queues-and-crowds: A café with two tills, and the question of how to queue for them.
  spread: A disease moving across a grid of towns.
  space-and-physics: Specks of dust, knocked about at random.
---

# Make it: a simulation of your own

Choose a world and use its starter to answer one question.
A project can be as small as comparing two settings and
explaining what the comparison shows.

Before changing the code, decide which result you need.
The average wait of served customers, the fraction of a
grid covered by trees and the distance from a starting
point each answer a different question. A **simulation**
runs the rules of a model so we can examine their results.

## A first step

The first cell shows how to organise several runs of a
random experiment. Here `one_run` counts heads in ten coin
flips. Each call starts with its own seed and returns one
number. The outer loop collects one result per seed.

```python exec
id: a-first-step-1
import random


def one_run(seed):
    """One run of the simulation, under a stated seed. Here: heads in ten flips."""
    random.seed(seed)
    return sum(1 for _ in range(10) if random.random() < 0.5)


results = [one_run(seed) for seed in range(100)]
print("average:", sum(results) / len(results))
print("lowest and highest:", min(results), max(results))
```

The printed mean is 5.08 heads. Among these 100 runs the
lowest count is 1 and the highest is 9. Those are the
extremes in this sample. Ten heads remains possible.

In your project, you can start by running the supplied
cell and checking what it reports. If you want to compare
several seeds, the coin example shows one way to collect
a single measurement per run.

## Make it yours

<div class="dl-world" data-world="living-systems">

The forest grid has three possible states for each cell.
A fire burns out in one step. A tree catches fire if a
neighbour is on fire or lightning strikes. An empty cell
can grow a tree. Here a neighbour shares a side with the
cell, so corners do not count.

A **cellular automaton** uses the same local rules across
a grid. The function reads all neighbours from the old
grid and writes the next states into a separate grid.
A tree that catches fire in this update can spread fire
to a neighbour on the following update.

The starter records the fraction of cells with trees
after each update. You could compare two growth rates
using the mean over the last 100 updates. Keep the
lightning setting and the measurement window fixed.
Alternatively, compare the final snapshot with the
history and explain what each lets you see.

```python exec
id: make-it-yours-1--living-systems
import random
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

EMPTY, TREE, FIRE = 0, 1, 2
SIZE = 30            # the grid is SIZE by SIZE cells
GROW = 0.03          # the chance an empty cell grows a tree, each step
LIGHTNING = 0.0005   # the chance lightning sets a tree on fire, each step
random.seed(1)

forest = [[TREE if random.random() < 0.5 else EMPTY for _ in range(SIZE)] for _ in range(SIZE)]


def neighbour_on_fire(forest, row, col):
    """True when a cell above, below, left or right is on fire."""
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r, c = row + dr, col + dc
        if 0 <= r < SIZE and 0 <= c < SIZE and forest[r][c] == FIRE:
            return True
    return False


def step(forest):
    """The next state of every cell, by the three rules."""
    new = [[EMPTY] * SIZE for _ in range(SIZE)]
    for row in range(SIZE):
        for col in range(SIZE):
            cell = forest[row][col]
            if cell == TREE:
                if neighbour_on_fire(forest, row, col) or random.random() < LIGHTNING:
                    new[row][col] = FIRE
                else:
                    new[row][col] = TREE
            elif cell == EMPTY and random.random() < GROW:
                new[row][col] = TREE
    return new


tree_share = []
for _ in range(300):
    forest = step(forest)
    tree_share.append(sum(row.count(TREE) for row in forest) / SIZE ** 2)

fig, axes = plt.subplots(1, 2, figsize=(9, 3.5))
axes[0].imshow(forest, cmap=ListedColormap(["#e8dcc0", "#2e7d32", "#d84315"]), vmin=0, vmax=2)
axes[0].set_title("the forest after 300 steps")
axes[0].set_xticks([])
axes[0].set_yticks([])
axes[1].plot(tree_share)
axes[1].set_xlabel("step")
axes[1].set_ylabel("share of cells with a tree")
```

The tree share at the end of the default run is about 44%.
The mean for the last 100 updates is about 42%. The graph
puts the first update at index 0. For a comparison of growth
rates, use the same time window in both runs. If you want
to study the size of an individual fire, first decide how
you would distinguish it from several fires at once.

</div>

<div class="dl-world" data-world="queues-and-crowds">

At a café with two tills, customers can share one queue
or join a separate queue for one till. This extends the
[queue lesson](tutorial:when-a-queue-never-clears) with four
arrival checks per step. In the separate layout a customer
chooses a queue at random and stays in it.

The starter prints mean waits for customers served by
the end of each run. You could compare the two means or
look at the longest wait in each returned list. Choose
a measure that answers your question about the café.

Both layouts start with the same seed. The separate
layout also draws a random till for each arrival, which
changes the random draws available for later arrivals.
The runs have the same expected arrival rate. To compare
the layouts with identical arrivals, both would need to
replay the same list of arrival counts.

```python exec
id: make-it-yours-1--queues-and-crowds
import random


def arrivals(arrival_prob, chances=4):
    """How many customers arrive this step: one check for each chance."""
    return sum(1 for _ in range(chances) if random.random() < arrival_prob)


def shared_queue(steps, arrival_prob, tills=2):
    """One queue; each till takes the next customer when it is free."""
    queue, waits = [], []
    for step in range(steps):
        for _ in range(arrivals(arrival_prob)):
            queue.append(step)
        for _ in range(min(len(queue), tills)):
            waits.append(step - queue.pop(0))
    return waits


def queue_per_till(steps, arrival_prob, tills=2):
    """A queue for each till; each customer picks one at random."""
    queues = [[] for _ in range(tills)]
    waits = []
    for step in range(steps):
        for _ in range(arrivals(arrival_prob)):
            random.choice(queues).append(step)
        for queue in queues:
            if queue:
                waits.append(step - queue.pop(0))
    return waits


for arrival_prob in [0.4, 0.45]:
    random.seed(1)
    shared = shared_queue(20000, arrival_prob)
    random.seed(1)
    separate = queue_per_till(20000, arrival_prob)
    print(f"{2 * arrival_prob:.0%} busy: shared {sum(shared) / len(shared):.2f} steps, "
          f"a queue each {sum(separate) / len(separate):.2f} steps")
```

At the higher arrival probability, seed 1 gives about
1.04 steps for the shared layout and 3.75 for the separate
layout. Before trying another load, predict which mean will
be larger. Afterwards, check how many waits each list
contains. A different number served or a different
arrival sequence matters when interpreting the result.

</div>

<div class="dl-world" data-world="spread">

This model follows a grid of imaginary towns over a
series of steps. The starter prints how many towns were
ever marked sick and plots how many are marked sick at
each step. It records the plotted count after updating
all the towns for that step.

Choose a measure for your report. The total ever marked
sick counts each town once. The peak counts the most
towns marked sick at the same time. You can compare the
printed total with `max(sick_counts)` and explain why
those numbers answer different questions. This grid is
an illustration with made-up settings.

```python exec
id: make-it-yours-1--spread
import random
import matplotlib.pyplot as plt

SIZE = 30        # the grid is SIZE by SIZE towns
CATCH = 0.3      # the chance a sick town passes it to a town beside it, each step
SICK_FOR = 3     # how many steps a town stays sick


def one_outbreak(seed):
    """Sick towns after each step, and how many towns were ever sick."""
    random.seed(seed)
    days_left = {(SIZE // 2, SIZE // 2): SICK_FOR}    # each sick town: steps of illness left
    recovered = set()
    sick_counts = []
    while days_left:
        new_cases = set()
        for row, col in days_left:
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                town = (row + dr, col + dc)
                if (0 <= town[0] < SIZE and 0 <= town[1] < SIZE
                        and town not in days_left and town not in recovered
                        and random.random() < CATCH):
                    new_cases.add(town)
        for town in list(days_left):
            days_left[town] -= 1
            if days_left[town] == 0:
                del days_left[town]
                recovered.add(town)
        for town in sorted(new_cases):    # sorted, so the order is the same on every computer
            days_left[town] = SICK_FOR
        sick_counts.append(len(days_left))
    return sick_counts, len(recovered)


sick_counts, ever_sick = one_outbreak(seed=1)
print(f"{ever_sick} of {SIZE * SIZE} towns were ever sick, over {len(sick_counts)} steps")
plt.plot(sick_counts)
plt.xlabel("step")
plt.ylabel("towns sick at once")
```

In the supplied run, the printed count is 874 towns ever
marked sick out of 900. The plot counts how many are marked
sick together, then falls to zero. You could find the first
update at which the count reaches its maximum and compare
that count with the printed total. The
first plotted point represents the state after one update.

</div>

<div class="dl-world" data-world="space-and-physics">

Each speck starts at the same point and moves one unit
up, down, left or right at random on every step. The starter
plots the mean distance from the start across 200 specks.

One investigation is to compare `average_distance[99]`
and `average_distance[399]`. These entries give the means
after 100 and 400 steps. The dashed line marks the square
root of the number of steps. That is the theoretical
**root mean square distance** for this walk. Square the
distances, average those squares, then take the square
root. The solid line averages the distances themselves.

For a different project, choose a size for an imaginary
box and count how many steps a speck takes to reach a wall.
That changes the measurement from distance at a fixed
time to time at a fixed distance.

```python exec
id: make-it-yours-1--space-and-physics
import math
import random
import matplotlib.pyplot as plt

SPECKS = 200
STEPS = 400
random.seed(1)

average_distance = [0.0] * STEPS
for _ in range(SPECKS):
    x, y = 0, 0
    for step in range(STEPS):
        dx, dy = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
        x, y = x + dx, y + dy
        average_distance[step] += math.sqrt(x * x + y * y) / SPECKS

plt.plot(range(1, STEPS + 1), average_distance, label="average distance")
plt.plot(range(1, STEPS + 1), [math.sqrt(n) for n in range(1, STEPS + 1)],
         linestyle="--", label="square root of the steps")
plt.xlabel("steps")
plt.ylabel("distance from the start")
plt.legend()
```

The sample means are about 9.26 units at 100 steps and
18.42 at 400. The dashed values are 10 and 20. Both means
are close to doubling in this run. Repeat with a different
seed to see how the sample varies. The two curves represent
different ways of summarising distance.

</div>

## One thing it leaves out

Choose one assumption to record alongside your result.
The café lets every till serve one customer per step.
The forest uses a fixed chance of growth for each empty
cell. The dust starter lets specks wander without walls.

Say how the assumption matters for your question. For
example, the café's mean covers customers who reached a
till by the end of the run. A shorter run may leave more
customers out of that mean. Report how many completed waits
contributed to each mean.

## If you want more

Once you have one comparison, choose an extension that
answers a further question.

- Repeat the comparison with several seeds to see how much
  the result varies.
- Use a picture or a table to show a detail the average
  hides, such as a dip in tree cover or a long wait.
- Put the settings you change together at the top so another
  reader can reproduce your two runs.

## Show somebody

You can show your simulation to someone or write a short
note for yourself. Include the question, the two settings
and the measured results. Record the seeds and the number
of steps so the runs can be repeated.

Explain what the difference tells you about the model.
Name one assumption that matters and one check you would
make before applying the result elsewhere.
