---
title: "Simulating a queue: how busy is too busy? — Practice"
practice_for: when-a-queue-never-clears
year: "2026-2027"
version: 2026.12.26.1
worlds:
  living-systems: A cleaning station on a coral reef, where fish wait their turn with the cleaner wrasse.
  queues-and-crowds: The check-in desks at a spaceport, on the morning rush.
  spread: A clinic during an outbreak, where patients wait to see a doctor.
  space-and-physics: A meteor camera, whose pictures wait for the computers to check them.
---

# Simulating a queue: how busy is too busy? — Practice

Start with a load calculation, then use the simulation
to see how waits depend on the pattern of arrivals. In
your world, you'll compare staffing choices against a
target for the mean wait.

## Tools

Run this cell first. It holds the tutorial's two functions, with one
more setting: `chances`, the number of checks for an arrival in each
step. The tutorial always used 2.

```python exec
id: tools-1
import random


def arrivals_this_step(arrival_prob, chances=2):
    """How many arrive this step: one check for each chance."""
    return sum(1 for _ in range(chances) if random.random() < arrival_prob)


def simulate_waits(steps, arrival_prob, service_capacity, chances=2):
    """The wait of every item served, in steps, in the order they were served."""
    queue = []
    waits = []
    for step in range(steps):
        for _ in range(arrivals_this_step(arrival_prob, chances)):
            queue.append(step)
        for _ in range(min(len(queue), service_capacity)):
            waits.append(step - queue.pop(0))
    return waits


print("ready")
```

## Busy and waiting

**1.** Can you write `utilisation(arrival_prob, service_capacity,
chances=2)`? It returns the average arrivals per step, divided by the
service capacity.

```python exec
id: busy-and-waiting-1
def utilisation(arrival_prob, service_capacity, chances=2):
    """The share of the server's capacity that the arrivals use, on average."""
    # Your code here.
```

```hint
Each chance adds `arrival_prob` to the average number of arrivals, so
the average is `chances * arrival_prob`.
```

```inputs
utilisation(0.4, 1)
utilisation(0.47, 2)
round(utilisation(0.3, 1, chances=8), 2)
```

```solution
def utilisation(arrival_prob, service_capacity, chances=2):
    """The share of the server's capacity that the arrivals use, on average."""
    return chances * arrival_prob / service_capacity
---
The ratios are 0.8, 0.47 and 2.4. The first two loads
leave some capacity to catch up with bursts. At 2.4,
the expected arrivals per step exceed what the server
can handle. The ratio measures the work offered to
the server, so a value above 1 describes excess demand.
```

**2.** Requests arrive at a web server at random, 45 a second on
average. The server can deal with 50 a second. During a sudden busy
period, the average rises to 55 a second. What is the utilisation
before, and during? What happens to the wait in each?

<details class="dl-answer"><summary>answer</summary>

Before the busy period, the load is $45/50 = 0.9$.
There is some spare capacity on average. The mean wait
also depends on how requests arrive.

During the busy period, the load is $55/50 = 1.1$.
In the long run the backlog tends to grow while that rate
continues. Some individual waits can still be shorter than
earlier ones. The lesson's simulator allows an unlimited
queue. A real system with a fixed waiting area could
start rejecting requests when that space fills.

</details>

**3.** The tutorial gave the average wait for its model as
$\dfrac{u}{4(1 - u)}$ steps. This cell runs a server that is 75% busy.

```python exec
id: busy-and-waiting-2
random.seed(1)
waits = simulate_waits(20000, arrival_prob=0.375, service_capacity=1)
print(round(sum(waits) / len(waits), 2))
```

```predict
type: number
tolerance: 0.15

Use the formula to estimate the long-run mean. What number do you expect this run to print, to two decimal places?
```

<details class="dl-answer"><summary>why</summary>

The formula gives $0.75/(4 \times 0.25) = 0.75$ steps.
The cell prints `0.77`. The two numbers are close in this
example. The first describes the model in the long run.
The second describes the served items in one run.

</details>

## The same average, different arrivals

**4.** All four runs have an expected 0.9 arrivals per step
and capacity 1. With more checks, each check has a smaller
chance of an arrival. Before running, predict what the
one-check case will print. Then compare all four means.

```python exec
id: the-same-average-1
for chances in [1, 2, 4, 8]:
    random.seed(1)
    waits = simulate_waits(20000, 0.9 / chances, 1, chances)
    print(f"{chances} chances: average wait {sum(waits) / len(waits):.2f} steps")
```

<details class="dl-answer"><summary>answer</summary>

The means are 0.00, 2.27, 3.23 and 3.88 steps.
One check allows at most one arrival per step, which
the server can always serve straight away. With more
checks, several can arrive in the same step. The four
runs have the same expected load and different ways
for a backlog to form.

</details>

## Your world

**5.** Choose a world and write `servers_needed(arrival_prob,
chances, limit)`. Start with the smallest whole capacity
strictly above the expected arrivals per step. Find the
first capacity whose mean wait for served items is
strictly below `limit` in a 20,000-step run. Use a positive
limit and settings with at least one arrival in that run.

Reset the seed to 1 before each trial so both capacities
face the same arrivals. The result gives a staffing choice
for the tested sample. You could check the choice against
another seed before using it to plan.

<div class="dl-world" data-world="living-systems">

A reef's cleaning station has several cleaner wrasse, each cleaning one
fish a step. Fish arrive with 10 chances a step, each with
`arrival_prob=0.39`. How many wrasse keep the average wait under 1 step?

```python exec
id: your-world-1--living-systems
def servers_needed(arrival_prob, chances, limit):
    """The fewest servers whose average wait, seed 1, 20,000 steps, is under limit."""
    # Your code here.
```

```hint
Count the expected arrivals with `chances * arrival_prob`.
Try capacities above this number in increasing order.
Before each simulation, reset the seed to 1. Compare the
mean of the returned waits with `limit` using `<`.
```

```inputs
servers_needed(0.39, 10, 1)
servers_needed(0.39, 10, 5)
servers_needed(0.3, 2, 1)
```

```solution
def servers_needed(arrival_prob, chances, limit):
    """The fewest servers whose average wait, seed 1, 20,000 steps, is under limit."""
    capacity = 1
    while True:
        if chances * arrival_prob < capacity:
            random.seed(1)
            waits = simulate_waits(20000, arrival_prob, capacity, chances)
            if sum(waits) / len(waits) < limit:
                return capacity
        capacity += 1
---
The expected arrivals per step are 3.9. Four wrasse give
a mean wait of 2.03 steps, which meets the five-step target.
Five wrasse bring the mean to 0.11, below the one-step
target. The last row uses the lesson's light-load setup.
```

</div>

<div class="dl-world" data-world="queues-and-crowds">

The spaceport's departure hall has several check-in desks. Passengers
arrive with 8 chances a step, each with `arrival_prob=0.475`. How many
desks keep the average wait under 1 step?

```python exec
id: your-world-1--queues-and-crowds
def servers_needed(arrival_prob, chances, limit):
    """The fewest servers whose average wait, seed 1, 20,000 steps, is under limit."""
    # Your code here.
```

```hint
Count the expected arrivals with `chances * arrival_prob`.
Try capacities above this number in increasing order.
Before each simulation, reset the seed to 1. Compare the
mean of the returned waits with `limit` using `<`.
```

```inputs
servers_needed(0.475, 8, 1)
servers_needed(0.475, 8, 5)
servers_needed(0.3, 2, 1)
```

```solution
def servers_needed(arrival_prob, chances, limit):
    """The fewest servers whose average wait, seed 1, 20,000 steps, is under limit."""
    capacity = 1
    while True:
        if chances * arrival_prob < capacity:
            random.seed(1)
            waits = simulate_waits(20000, arrival_prob, capacity, chances)
            if sum(waits) / len(waits) < limit:
                return capacity
        capacity += 1
---
The expected arrivals per step are 3.8. Four desks give a
mean wait of 1.12 steps. Five bring the mean down to 0.06.
Four can meet the five-step target even though the same
run needs five to meet the tighter target.
```

</div>

<div class="dl-world" data-world="spread">

During an outbreak, a clinic has several doctors, each seeing one
patient a step. Patients arrive with 6 chances a step, each with
`arrival_prob=0.49`. How many doctors keep the average wait under 2
steps?

```python exec
id: your-world-1--spread
def servers_needed(arrival_prob, chances, limit):
    """The fewest servers whose average wait, seed 1, 20,000 steps, is under limit."""
    # Your code here.
```

```hint
Count the expected arrivals with `chances * arrival_prob`.
Try capacities above this number in increasing order.
Before each simulation, reset the seed to 1. Compare the
mean of the returned waits with `limit` using `<`.
```

```inputs
servers_needed(0.49, 6, 2)
servers_needed(0.49, 6, 5)
servers_needed(0.3, 2, 1)
```

```solution
def servers_needed(arrival_prob, chances, limit):
    """The fewest servers whose average wait, seed 1, 20,000 steps, is under limit."""
    capacity = 1
    while True:
        if chances * arrival_prob < capacity:
            random.seed(1)
            waits = simulate_waits(20000, arrival_prob, capacity, chances)
            if sum(waits) / len(waits) < limit:
                return capacity
        capacity += 1
---
The model expects 2.94 arrivals per step. Three doctors
give a mean wait of 4.07 steps. Four bring it down to 0.07.
Check which mean meets the two-step target and which
already meets the five-step target.
```

</div>

<div class="dl-world" data-world="space-and-physics">

On the night of a meteor shower, several computers check the camera's
pictures, one picture a step each. Pictures arrive with 5 chances a
step, each with `arrival_prob=0.58`. How many computers keep the average
wait under 1 step?

```python exec
id: your-world-1--space-and-physics
def servers_needed(arrival_prob, chances, limit):
    """The fewest servers whose average wait, seed 1, 20,000 steps, is under limit."""
    # Your code here.
```

```hint
Count the expected arrivals with `chances * arrival_prob`.
Try capacities above this number in increasing order.
Before each simulation, reset the seed to 1. Compare the
mean of the returned waits with `limit` using `<`.
```

```inputs
servers_needed(0.58, 5, 1)
servers_needed(0.58, 5, 5)
servers_needed(0.3, 2, 1)
```

```solution
def servers_needed(arrival_prob, chances, limit):
    """The fewest servers whose average wait, seed 1, 20,000 steps, is under limit."""
    capacity = 1
    while True:
        if chances * arrival_prob < capacity:
            random.seed(1)
            waits = simulate_waits(20000, arrival_prob, capacity, chances)
            if sum(waits) / len(waits) < limit:
                return capacity
        capacity += 1
---
The expected arrivals per step are 2.9. Three computers
give a mean wait of 2.19 steps. Four bring it down to 0.03.
The search finds the smallest capacity for the mean.
You could also check the longest wait at that capacity
if the camera system has a deadline for alerts.
```

</div>


## From earlier

**6.** From [Comprehensions, grids and
aliasing](tutorial:comprehensions-and-grids). `arrivals_this_step`
counts with `sum(1 for ... if ...)`.

```python exec
id: from-earlier-1
print(sum(1 for x in [0.1, 0.5, 0.9] if x < 0.6))
```

```predict
type: number

What will the cell print?
```

<details class="dl-answer"><summary>why</summary>

It prints 2. The comprehension makes a 1 for each value below 0.6:
there are two of them, 0.1 and 0.5. `sum` adds the 1s. In
`arrivals_this_step`, each value is a new `random.random()`, and each
one below `arrival_prob` is an arrival.

</details>

**7.** From [Random numbers: pseudo-random numbers and
seeds](tutorial:leaving-it-to-chance). The tutorial's hockey-stick cell
calls `random.seed(1)` again before every level of utilisation, not
once before the loop. Why might that be a good idea?

<details class="dl-answer"><summary>answer</summary>

Each level starts with the same sequence of random draws.
The threshold changes which draws become arrivals.
This gives a more direct comparison than using a fresh
sequence at every threshold. Each point can also be
reproduced on its own. If you compare two capacities
with the same threshold, the arrivals match exactly
because service makes no random calls.

</details>
