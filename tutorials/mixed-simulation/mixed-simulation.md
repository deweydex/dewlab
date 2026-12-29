---
title: "Mixed problems: simulation"
practice_across:
  - leaving-it-to-chance
  - counting-darts
  - a-model-that-corrects-itself
  - when-a-queue-never-clears
  - stepping-forward-in-time
  - a-simulation-of-your-own
year: "2026-2027"
version: 2026.12.29.1
worlds:
  living-systems: Could two surveys of the same reef give very different counts?
  queues-and-crowds: Does a longer study of café arrivals give a closer estimate?
  spread: How far could a rumour travel in six days?
  space-and-physics: Can a speck of dust travel 100 units and finish where it started?
---

# Mixed problems: simulation

Can a queue empty even when more work arrives than the server
can handle on average? Problems 1 and 6 let us test the idea.

You could also start with the mystery of a falling object that
stays still for a whole second in problem 5, or compare repeated
runs in your world. Run the first cell once to load `math` and
`random` for the page.

```python exec
id: mixed-simulation-tools
import math
import random
```

## 1.

Our queue starts empty. In each step there are two independent
chances of an arrival, each with probability 0.4. After the arrivals,
the server can take one item from the queue if any are waiting.

We measure **utilisation** by dividing the expected arrivals per
step by the number the server can handle in a step. What do you
get for a capacity of one item? How about two?

<details class="dl-hint"><summary>Thinking in batches of 100 steps</summary>

Over 100 steps there are 200 chances of an arrival. How many
arrivals would you expect? How many could each server handle?

</details>

<details class="dl-answer"><summary>Capacity and busy steps</summary>

We expect $2 \times 0.4 = 0.8$ arrivals per step. With room
for one item, the utilisation is $0.8/1 = 0.8$, or 80%.
With room for two, we get $0.8/2 = 0.4$, or 40%.

Does the second server work in only 40% of steps? Even a single
arrival gives the server work. Since at most two items arrive,
the server clears the queue every step. The chance of no arrivals
is $0.6 \times 0.6 = 0.36$. So the server has work in about 64%
of steps in the long run, while using only 40% of its capacity.

</details>

## 2.

A **seed** gives Python a starting point for generating random
numbers. Both lists of dice rolls start from seed 4. Before the
second list, Python also draws a number between 0 and 1 with
`random.random()` and discards the result.

```python exec
id: mixed-simulation-one-extra
random.seed(4)
first = [random.randint(1, 6) for _ in range(5)]
random.seed(4)
random.random()
second = [random.randint(1, 6) for _ in range(5)]
print(first)
print(second)
print(first == second)
```

```predict
type: choice

What will `print(first == second)` show?

- True
  - Both runs reset the seed. Do they make the same calls afterwards?
- False
  - The extra call changes the generator’s state. How do the lists line up?
```

**Did we skip one roll?** You can change both uses of `range(5)`
to `range(7)` and look for the first five rolls of the second
list in the first.

<details class="dl-answer"><summary>Comparing the rolls</summary>

The original lists are `[2, 3, 1, 6, 4]` and `[1, 6, 4, 4, 2]`.
The last line prints `False`.

With seven rolls, the first list begins `[2, 3, 1, 6, 4, 4, 2]`.
The match starts at the **third** roll here. Drawing a decimal
number and rolling a die can use different amounts of the
generator’s sequence. To repeat a run, we need the same seed
and the same sequence of calls.

</details>

## 3.

Imagine throwing darts uniformly across a square one unit wide
and one unit high. The line $x + y = 1$ joins two opposite
corners. What share of the darts would you expect to land on
the side containing $(0,0)$?

Can you write `estimate_triangle(n, seed)` to return the fraction
of darts with $x + y < 1$? Use a positive whole number of darts.
For each dart, draw $x$ first and then $y$ with `random.random()`.

```python exec
id: mixed-simulation-triangle
def estimate_triangle(n, seed):
    """The share of n random points in the unit square with x + y < 1."""
    # Your code here.
```

```hint
Set the seed once before the loop. Each time the sum is below
1, add one to your count. What should you divide by after the
last throw?
```

```inputs
estimate_triangle(100, seed=0)
estimate_triangle(10000, seed=0)
```

```solution
def estimate_triangle(n, seed):
    """The share of n random points in the unit square with x + y < 1."""
    random.seed(seed)
    inside = 0
    for _ in range(n):
        x = random.random()
        y = random.random()
        if x + y < 1:
            inside += 1
    return inside / n
---
The diagonal halves the area, so our target is 0.5. With seed 0,
we get 0.43 for 100 darts and 0.5008 for 10,000.

Could more darts take us **further** from the target? You can add
`print(estimate_triangle(100, 4))` below the function, then try
10,000 with the same seed. The first 100 land evenly on the two
sides. The longer run gives 0.4978. Larger samples usually give
a closer estimate, but a small sample can land exactly on target.
```

## 4.

Three estimates of $\pi$ appear in a notebook. Each is meant to
come from 100 darts, using four times the fraction that landed
inside a quarter circle.

**3.20, 3.04, 3.14**

One result is impossible with this method and this many darts.
Can you spot the odd one out?

<details class="dl-hint"><summary>One more hit</summary>

How much does the estimate change when 76 hits become 77?

</details>

<details class="dl-answer"><summary>Working backwards from the estimate</summary>

Each hit adds $4/100 = 0.04$. We can get 3.20 from 80 hits and
3.04 from 76. The estimate closest to $\pi$, **3.14**, would
need 78.5 hits.

With 400 darts each hit adds 0.01, so 314 hits would work.
More darts also reduce the typical spread of the estimates.
Across many independent runs, multiplying the number of darts
by four halves the standard deviation, a measure of that spread.

</details>

## 5.

In a vacuum drop tower, a camera and a small ball fall together
from rest. The ball can seem to float beside the falling camera.
But our program has a different surprise. With one-second steps,
the ball seems to hang still even when we measure its height
**above the floor**.

Can you write `fall_time(height, step)` to find the first time
the model puts the ball at or below the floor? Start with a
positive height in metres, a positive step in seconds and zero
velocity. Take upwards as positive.

For each step, update the height using the velocity at the
**start** of the step. Then update the velocity using a constant
acceleration of $-9.8$ metres per second squared and advance
the clock. Return the elapsed time in seconds.

```python exec
id: mixed-simulation-fall
def fall_time(height, step):
    """Seconds until the ball reaches the ground, stepped forward by `step`."""
    # Your code here.
```

```hint
The clock starts at zero. While `height > 0`, the change in
height is `velocity * step`. How far does the very first step
move the ball? What velocity will the next step use?
```

```inputs
round(fall_time(60, 1), 3)
round(fall_time(60, 0.1), 3)
round(fall_time(60, 0.01), 3)
round(math.sqrt(60 / 4.9), 3)
```

```solution
def fall_time(height, step):
    """Seconds until the ball reaches the ground, stepped forward by `step`."""
    velocity = 0
    time = 0
    while height > 0:
        height = height + velocity * step
        velocity = velocity + -9.8 * step
        time = time + step
    return time
---
In the first comparison we take one-second steps from 60 m.
The first step uses zero velocity, so the height stays at 60 m.
After one second the model has changed the velocity to $-9.8$
m/s. After four seconds the ball is still 1.2 m above the floor
in the model. The first check at or below zero comes at 5 seconds.

The comparison gives 3.6 seconds with a step of 0.1 and 3.51
with a step of 0.01. The last row uses the formula
$\sqrt{60/4.9}$, about 3.499 seconds, for the same fall with
continuous acceleration.

Two things delay the result. The loop uses the speed at the
start of each step even as the ball speeds up, and checks for
the floor only at the end of each step.
```

## 6.

Back to the queue in problem 1. Now each of the two independent
chances of an arrival has probability 0.6. The server can take
one item per step after the arrivals. Any unused capacity is
lost at the end of the step.

The cell prints the number of items still waiting after the
last chance for service. You can estimate the result by comparing
the arrivals you expect with the most the server could handle.

```python exec
id: mixed-simulation-past-full
random.seed(2)
waiting = 0
for step in range(1000):
    waiting += sum(1 for _ in range(2) if random.random() < 0.6)
    waiting -= min(waiting, 1)
print(waiting)
```

```predict
type: number
tolerance: 60

Roughly what number will the cell print after 1,000 steps?
```

**Can this queue empty?** With the same seed, change `range(1000)`
to `range(2)`, then `range(3)`. What happened between the two
stopping points?

<details class="dl-answer"><summary>Checking the estimate</summary>

We expect $2 \times 0.6 = 1.2$ arrivals per step. Over 1,000
steps that’s about 1,200 arrivals for 1,000 possible departures.
A first estimate is 200 left waiting. The cell prints **202**.

With seed 2, the queue has one item left after step 2 and none
after step 3. Overload describes the long-run trend. The queue
can still shrink or even empty during a quiet spell.

Did more than 1,200 items arrive, or did some capacity go unused?
To find any steps when the server had nothing to do, restore
`range(1000)` and try adding `if waiting == 0: print(step + 1)`
inside the loop **between** the two lines that change `waiting`.
At that point any new arrivals have joined, and service hasn’t
started yet. The loop counts from zero, so we add one.

You should see steps 1 and 5, followed by the final count of 202.
So we can also work backwards to find the arrivals. The 998 items
served plus the 202 still waiting account for all 1,200.

The final number counts items. We’d need their arrival times to
work out how long each has waited so far. None has finished waiting.

</details>

## 7.

A **perceptron** uses a weight for each pixel to tell a plus
(label 1) from a diagonal cross (label 0). The nine entries
describe a three-by-three picture, one row after another.
We add up the weights of the lit pixels and add the **bias**,
a number shared by both pictures. A positive total gives 1.
A zero or negative total gives 0.

Each **epoch** is one pass through both pictures. The program
counts each guess before making any correction for that picture.
Why does the count stay at one out of two?

Try adding `print(weights, bias)` after the loop. A missed plus
should make a plus more likely next time. Which line sends the
correction in the opposite direction?

```python exec
id: mixed-simulation-wrong-way
PLUS = [0, 1, 0, 1, 1, 1, 0, 1, 0]
CROSS = [1, 0, 1, 0, 1, 0, 1, 0, 1]
examples = [(PLUS, 1), (CROSS, 0)]


def predict(weights, bias, pixels):
    total = sum(w * p for w, p in zip(weights, pixels)) + bias
    return 1 if total > 0 else 0


weights = [0.0] * 9
bias = 0.0
for epoch in range(6):
    correct = 0
    for pixels, label in examples:
        guess = predict(weights, bias, pixels)
        error = guess - label
        if error != 0:
            for i in range(9):
                weights[i] += 0.5 * error * pixels[i]
            bias += 0.5 * error
        else:
            correct += 1
    print(epoch + 1, correct, "of 2 right")
```

<details class="dl-answer"><summary>Tracing the first two corrections</summary>

The first plus gets a guess of 0. The line `error = guess - label`
gives −1, so the program lowers the weights of the lit pixels
and lowers the bias. After six passes those weights and the bias
are all −3. The model calls both pictures a cross.

Try `error = label - guess`. The repaired program starts with
**zero** right. The first correction raises the bias and the
weight of the centre pixel, which both pictures share. Now the
cross gets a positive total too.

The correction for the cross takes the bias and the centre
weight back to zero. The arms of the plus keep positive weights and
the corners get negative weights. From the second pass on, both
guesses are right. How would the model classify a picture with
only the centre lit?

</details>

## In your world

How much can the result change if we keep the rules and vary
only the seed? Choose a world and run the first cell on the page
if you haven’t already.

Can you write `summary(one_run, seeds)` to call `one_run(seed)`
once for each seed in a non-empty list or range? Return a tuple
`(average, lowest, highest)`. Use `round(average, 2)` for the
first entry and keep the other two as returned by the simulation.

**Compare with a solution** tries seeds 0 to 99, then 0 to 9.
The larger group includes every run in the smaller group.
Which of the three results could move in either direction when
we go from 10 runs to 100?

<div class="dl-world" data-world="living-systems">

A reef survey records 20 sightings. Each sighting has an
independent 30% chance of being a parrotfish. Could two surveys
suggest very different shares even if the reef hasn’t changed?

```python exec
id: in-your-world-1--living-systems
def one_run(seed):
    """How many of 20 sightings are parrotfish."""
    random.seed(seed)
    return sum(1 for _ in range(20) if random.random() < 0.3)


def summary(one_run, seeds):
    """(average rounded to 2 places, lowest, highest) over one run per seed."""
    # Your code here.
```

```hint
A single call to `one_run` gives a count out of 20. Collect
one count per seed. To find the average count per survey, what
should you divide the total by?
```

```inputs
summary(one_run, range(100))
summary(one_run, range(10))
```

```solution
def summary(one_run, seeds):
    """(average rounded to 2 places, lowest, highest) over one run per seed."""
    results = [one_run(seed) for seed in seeds]
    return (round(sum(results) / len(results), 2), min(results), max(results))
---
The first 10 surveys give `(6.6, 3, 10)`. Over 100 surveys we
get `(6.03, 2, 11)`, close on average to the six parrotfish
sightings we expect per survey.

The two extremes would give estimates of 10% and 55% from the
same reef model. We count sightings. Could we tell whether the
same fish swam past twice?
```

</div>

<div class="dl-world" data-world="queues-and-crowds">

In this café model, each minute has an independent 20% chance
of one arrival. Otherwise nobody arrives. We expect 12 arrivals
an hour. Would you expect the average over 100 hours to be
closer to 12 than the average over the first 10?

```python exec
id: in-your-world-1--queues-and-crowds
def one_run(seed):
    """How many customers come in during an hour."""
    random.seed(seed)
    return sum(1 for _ in range(60) if random.random() < 0.2)


def summary(one_run, seeds):
    """(average rounded to 2 places, lowest, highest) over one run per seed."""
    # Your code here.
```

```hint
Each call to `one_run(seed)` already covers 60 minutes. You
could store the hourly totals in a list and use `sum`, `len`,
`min` and `max` on the same list.
```

```inputs
summary(one_run, range(100))
summary(one_run, range(10))
```

```solution
def summary(one_run, seeds):
    """(average rounded to 2 places, lowest, highest) over one run per seed."""
    results = [one_run(seed) for seed in seeds]
    return (round(sum(results) / len(results), 2), min(results), max(results))
---
For 10 hours we get `(11.9, 6, 18)`. For 100 hours we get
`(12.38, 6, 20)`. The average has moved **further** from 12.
You could try `print(summary(one_run, range(1000)))` below
your function to see where the average goes next.

Even if we knew exactly how many people arrived in an hour,
what else would we need to know to estimate the queue length?
```

</div>

<div class="dl-world" data-world="spread">

One person knows a rumour. Each day, everyone who knew the
rumour at the start of the day has a 50% chance of telling
one new person. Each success reaches someone different. New
listeners can pass the rumour on from the following day.

What’s the largest possible number of people who could know
the rumour by the end of day six, including the first person?

```python exec
id: in-your-world-1--spread
def one_run(seed):
    """How many people know the rumour after 6 days."""
    random.seed(seed)
    knowing = 1
    for day in range(6):
        knowing += sum(1 for _ in range(knowing) if random.random() < 0.5)
    return knowing


def summary(one_run, seeds):
    """(average rounded to 2 places, lowest, highest) over one run per seed."""
    # Your code here.
```

```hint
`one_run(seed)` returns the total after six days. For the
summary, collect those totals across seeds. For the largest
possible total, imagine every attempt succeeds every day.
```

```inputs
summary(one_run, range(100))
summary(one_run, range(10))
```

```solution
def summary(one_run, seeds):
    """(average rounded to 2 places, lowest, highest) over one run per seed."""
    results = [one_run(seed) for seed in seeds]
    return (round(sum(results) / len(results), 2), min(results), max(results))
---
The first 10 runs give `(13.1, 1, 22)` and the first 100 give
`(12.0, 1, 31)`. Try `print(one_run(5), one_run(79))` below
the function. In one run nobody else hears the rumour. In the
other, 30 more people hear it.

If everyone passes the rumour on each day, the total doubles
six times to reach 64. The largest result we saw was 31.
On average, half the people who know the rumour pass it on
each day. We multiply the expected total by 1.5 each day,
giving $1.5^6$, about 11.4, after six days.
```

</div>

<div class="dl-world" data-world="space-and-physics">

A speck of dust takes 100 steps on a grid. Each step moves
one unit up, down, left or right, all equally likely. The
speck travels 100 units. Could its final distance from the
starting point be zero? What if we allowed 101 steps?

```python exec
id: in-your-world-1--space-and-physics
def one_run(seed):
    """The distance from the start after 100 random steps."""
    random.seed(seed)
    x, y = 0, 0
    for _ in range(100):
        dx, dy = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
        x, y = x + dx, y + dy
    return round(math.sqrt(x * x + y * y), 2)


def summary(one_run, seeds):
    """(average rounded to 2 places, lowest, highest) over one run per seed."""
    # Your code here.
```

```hint
`one_run` already rounds the straight-line distance to two
decimal places. Keep each result for your summary. For the
extra step, picture the grid as a chessboard. What happens
to the colour of the square under the speck with each move?
```

```inputs
summary(one_run, range(100))
summary(one_run, range(10))
```

```solution
def summary(one_run, seeds):
    """(average rounded to 2 places, lowest, highest) over one run per seed."""
    results = [one_run(seed) for seed in seeds]
    return (round(sum(results) / len(results), 2), min(results), max(results))
---
For 10 runs we get `(9.83, 4.47, 18.11)`. For 100 runs we get
`(9.66, 0.0, 23.19)`. You can find a return to the start with
`print(one_run(79))` below your function.

Each step changes the colour of the square. After 100 steps
the speck is on the starting colour and can be back at the
start. After 101 steps the colour must be different, whatever
seed we choose.
```

</div>

<details class="dl-answer"><summary>What can change when we include more runs?</summary>

Only the average can move either way. The first 10 results
are still in the larger group, so the lowest can only stay
the same or fall. The highest can only stay the same or rise.

What if we compared two separate groups of 10 instead?
You could try `print(summary(one_run, range(10, 20)))` below
your function and compare the result with seeds 0 to 9.

</details>
