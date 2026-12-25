---
title: "Monte Carlo simulation: estimating π with random darts — Practice"
practice_for: counting-darts
year: "2026-2027"
version: 2026.12.25.1
worlds:
  living-systems: Turtle hatchlings racing to the sea.
  queues-and-crowds: The riders on a theme-park ride, and their birthdays.
  spread: A disease passed on at a meeting.
  space-and-physics: Meteors in the same minute of a shower.
---

# Monte Carlo simulation: estimating π with random darts — Practice

Start with a shape whose area we can calculate, then use
random samples to estimate an area or a chance. You can compare
the two answers and decide what the difference tells you.

The functions reset the seed before drawing. The comparison
rows use a particular order of draws, so keep that order
when you want to reproduce the worked results.

## Tools

```python exec
id: tools-1
import random
import math


def inside_circle(x, y):
    return x * x + y * y <= 1


def estimate_pi(n, seed=0):
    """Throw n darts at the unit square; return 4 x the fraction inside."""
    random.seed(seed)
    hits = 0
    for _ in range(n):
        x = random.random()
        y = random.random()
        if inside_circle(x, y):
            hits += 1
    return 4 * hits / n


print(estimate_pi(100))
```

## The same idea, rearranged

**1.** The tutorial multiplied by 4, because the quarter-circle sits inside
a square of area 1. Now suppose you throw darts at the square from
$(-1, -1)$ to $(1, 1)$, and count the darts inside the *whole* unit
circle. What would you multiply by?

<details class="dl-answer"><summary>answer</summary>

The larger square has area $2 \times 2 = 4$. Each dart has
a chance of $\pi/4$ of landing inside the full circle. So
we multiply the observed fraction by 4 to estimate the full
circle's area.

In the tutorial, multiplying by 4 turned the quarter-circle
estimate into the area of a full unit circle. Here the 4
comes from the area of the square we're sampling.

</details>

**2.** Can you write `area_under_square(n, seed)`? It estimates the
area under the curve $y = x^2$, between 0 and 1, by throwing `n` darts
at the unit square and counting the ones below the curve. The exact
answer is $1/3$.

```python exec
id: the-same-idea-rearranged-1
def area_under_square(n, seed):
    """The share of n darts in the unit square that land below y = x^2."""
    # Your code here.
```

```hint
A dart at `(x, y)` is below the curve when `y <= x * x`. Take `x` first
and then `y`, each from `random.random()`, as the tutorial did.
```

```inputs
area_under_square(1000, 4)
area_under_square(20000, 4)
area_under_square(200000, 4)
```

```solution
def area_under_square(n, seed):
    """The share of n darts in the unit square that land below y = x^2."""
    random.seed(seed)
    hits = 0
    for _ in range(n):
        x, y = random.random(), random.random()
        if y <= x * x:
            hits += 1
    return hits / n
---
The estimates for 1,000, 20,000 and 200,000 darts are 0.335,
0.33685 and 0.334715. Compare each with $1/3$. In this run,
1,000 got closer than 20,000. The square-root rule describes
how the spread changes across many runs.

Using random samples to estimate an area like this is called
**Monte Carlo integration**. We know the exact result here,
which gives us something to check. The same loop can estimate
another area by changing the hit test.
```

**3.** Change one line of your function to estimate the area of the
quarter-ellipse where $x^2 + (y/0.5)^2 \le 1$, inside the unit square.
The exact answer is $\pi \times 1 \times 0.5 / 4 \approx 0.3927$.

```python exec
id: the-same-idea-rearranged-2
def quarter_ellipse(n, seed):
    """The share of n darts in the unit square inside the quarter-ellipse."""
    # Your code here.
```

```hint
Only the test changes: `x * x + (y / 0.5) ** 2 <= 1`.
```

```inputs
quarter_ellipse(20000, 5)
round(quarter_ellipse(20000, 5) - math.pi * 0.5 / 4, 4)
```

```solution
def quarter_ellipse(n, seed):
    """The share of n darts in the unit square inside the quarter-ellipse."""
    random.seed(seed)
    hits = 0
    for _ in range(n):
        x, y = random.random(), random.random()
        if x * x + (y / 0.5) ** 2 <= 1:
            hits += 1
    return hits / n
---
The estimate 0.3917 is about 0.001 below the exact area.
The second comparison row reports a **signed difference**,
so the negative number tells us which side of the target the
estimate is on. Take the absolute value to compare distances
from the target.
```

**4.** With 10 darts, the estimate is $4 \times \text{hits} / 10$, and
`hits` is a whole number from 0 to 10. This cell finds the estimate,
out of all of those, that is closest to π.

```python exec
id: the-same-idea-rearranged-3
closest = min((4 * hits / 10 for hits in range(11)), key=lambda e: abs(e - math.pi))
print(closest)
```

```predict
type: number

What will the cell print?
```

<details class="dl-answer"><summary>why</summary>

It prints 3.2, from 8 hits. Ten darts can only give 0, 0.4, 0.8 and so
on, up to 4. No seed, however lucky, can do better than 3.2. More darts
make the steps between possible answers smaller, and that is one reason
more darts can get closer.

</details>

## How much work is enough

**5.** Suppose 100,000 darts give us a certain spread across
runs. How many darts per run would reduce that spread to
one hundredth of its original size? Use the square-root rule
to get a dart count before you try timing the loop.

<details class="dl-answer"><summary>answer</summary>

The square root of the count needs to grow by a factor of
100. That means $100^2 = 10{,}000$ times as many darts,
or $100{,}000 \times 10{,}000 = 10^9$ darts.

This is a target for the spread of repeated estimates.
The next exercise lets us estimate the cost on the device
we are actually using.

</details>

**6.** Use the space below to time 100,000 darts on your
device. What runtime does that measurement suggest for a
billion darts? Time the small experiment using the hint
or compare with the worked answer.

```python exec
id: how-much-work-is-enough-1
hint: Call time.perf_counter() before and after the loop, and subtract. The prediction is a multiplication, assuming the average time per dart stays about the same.
```

<details class="dl-answer"><summary>answer</summary>

```python
import time

start = time.perf_counter()
hits = 0
for _ in range(100000):
    x, y = random.random(), random.random()
    if inside_circle(x, y):
        hits += 1
elapsed = time.perf_counter() - start

print(f"{elapsed:.3f} s for 100,000")
print(f"predicts {elapsed * 10000 / 60:.0f} minutes for a billion")
```

The cell prints the time measured for 100,000 darts and an
extrapolation for a billion. Multiplying the measured time
by 10,000 assumes the average time per dart stays about
the same. You can repeat the shorter timing to see how
much the measurements vary. The runtime alone gives no
measure of the error in the estimate.

</details>

## Drawing around an overlap {#a-shape-with-no-formula}

**7.** Two unit circles overlap in a lens shape. Their centres
are $(0,0)$ and $(1,0)$. A point belongs to the lens if it
passes both circle tests. Can you estimate the area with
`lens_area(n, seed)`? Sample the rectangle from $x=-1$ to $2$
and $y=-1$ to $1$, drawing $x$ before $y$ with `random.uniform`.
The worked answer gives an exact value to check against.

```python exec
id: a-shape-with-no-formula-1
def lens_area(n, seed):
    """The estimated area where the two circles overlap."""
    # Your code here.
```

```hint
A point is in the lens when it is inside both circles:
`x * x + y * y <= 1 and (x - 1) ** 2 + y * y <= 1`. Take `x` first, with
`random.uniform(-1, 2)`, then `y`. The rectangle's area is 3 × 2.
```

```inputs
lens_area(1000, 6)
lens_area(50000, 6)
```

```solution
def lens_area(n, seed):
    """The estimated area where the two circles overlap."""
    random.seed(seed)
    hits = 0
    for _ in range(n):
        x = random.uniform(-1, 2)
        y = random.uniform(-1, 1)
        if x * x + y * y <= 1 and (x - 1) ** 2 + y * y <= 1:
            hits += 1
    box_area = 3 * 2
    return hits / n * box_area
---
With seed 6, 1,000 darts give 1.230 and 50,000 give 1.22592.
The exact answer uses the area of two circular segments and
is about 1.2284. The counting loop uses just the area of the
box and a test for a point inside both circles.
```

**8.** Think about the rectangle you throw darts at.

- What goes wrong if the rectangle does not fully contain the shape you
  are measuring?
- What goes wrong if the rectangle is enormous compared to the shape?

<details class="dl-answer"><summary>answer</summary>

If the rectangle misses part of the shape, our method
estimates only the area that lies inside the rectangle.
The cell can still return a plausible number.

A much larger box makes hits rarer. If the shape fills
one thousandth of the box, we expect about one hit per
thousand darts. A few extra hits can then change the estimate
substantially. A tighter box helps when we can check that it
still contains the whole shape.

</details>

## Your world

**9.** Darts can measure a chance as well as an area: the share of
trials in which something happens.

<div class="dl-world" data-world="living-systems">

In this model, 100 hatchlings each have an independent
2% chance of reaching the sea and growing up. Can you
write `chance_any(k, p, trials, seed)` to estimate the
chance that at least one of `k` hatchlings succeeds?
Each trial represents a group of hatchlings.

```python exec
id: your-world-1--living-systems
def chance_any(k, p, trials, seed):
    """The share of trials in which at least one of k chances, each p, comes true."""
    # Your code here.
```

```hint
In each trial, `any(random.random() < p for _ in range(k))` is `True` when at least one of the `k` checks comes true.
```

```inputs
chance_any(100, 0.02, 10000, 1)
chance_any(1, 0.02, 10000, 1)
chance_any(5, 0.2, 10000, 1)
```

```solution
def chance_any(k, p, trials, seed):
    """The share of trials in which at least one of k chances, each p, comes true."""
    random.seed(seed)
    yes = 0
    for _ in range(trials):
        if any(random.random() < p for _ in range(k)):
            yes += 1
    return yes / trials
---
The simulation gives 0.8701. The model's exact chance is
$1 - 0.98^{100} \approx 0.867$. The power gives the chance
that all 100 fail, and its complement gives the chance of
at least one success. The model assumes independent outcomes.
Hatchlings at the same beach can face the same hazards.
Once a trial has one success, `any` stops drawing for that trial.
Drawing for every hatchling gives the same model probability
but can change the seeded count by using the random numbers
in a different order.
```

</div>

<div class="dl-world" data-world="queues-and-crowds">

Among 23 riders, how often do at least two share a birthday?
For this model, draw days independently and give all 365
days equal chances. Ignore leap day. Write
`chance_shared(people, days, trials, seed)` to return the
fraction of trials with a repeated day.

```python exec
id: your-world-1--queues-and-crowds
def chance_shared(people, days, trials, seed):
    """The share of trials in which two of the people share a day."""
    # Your code here.
```

```hint
`[random.randint(1, days) for _ in range(people)]` gives each person a day. Two share a day when the set of days is smaller than the list.
```

```inputs
chance_shared(23, 365, 10000, 1)
chance_shared(5, 365, 10000, 1)
chance_shared(10, 60, 10000, 1)
```

```solution
def chance_shared(people, days, trials, seed):
    """The share of trials in which two of the people share a day."""
    random.seed(seed)
    shared = 0
    for _ in range(trials):
        days_given = [random.randint(1, days) for _ in range(people)]
        if len(set(days_given)) < people:
            shared += 1
    return shared / trials
---
The 23-rider simulation gives 0.5039, close to the model's
exact chance of about 0.507. With 5 riders the model chance
is about 0.027. The set collapses a day shared by three or
more riders too, so those groups count towards the result.
```

</div>

<div class="dl-world" data-world="spread">

In this contact model there are `k` independent chances
of passing on an illness. Each contact has probability
`p`. Try `chance_any(k, p, trials, seed)` to estimate how
often there is at least one transmission. Start with five
contacts and a probability of 0.2 per contact.

```python exec
id: your-world-1--spread
def chance_any(k, p, trials, seed):
    """The share of trials in which at least one of k chances, each p, comes true."""
    # Your code here.
```

```hint
In each trial, `any(random.random() < p for _ in range(k))` is `True` when at least one of the `k` checks comes true.
```

```inputs
chance_any(5, 0.2, 10000, 1)
chance_any(1, 0.2, 10000, 1)
chance_any(100, 0.02, 10000, 1)
```

```solution
def chance_any(k, p, trials, seed):
    """The share of trials in which at least one of k chances, each p, comes true."""
    random.seed(seed)
    yes = 0
    for _ in range(trials):
        if any(random.random() < p for _ in range(k)):
            yes += 1
    return yes / trials
---
The estimate for five contacts is 0.6782. The exact chance
in this model is $1 - 0.8^5 \approx 0.672$. A second contact
can make the difference only when the first contact did not
lead to transmission. The same idea explains why each
extra contact adds a smaller amount to the probability.
```

</div>

<div class="dl-world" data-world="space-and-physics">

In our meteor model, each meteor independently picks one
of 60 equally likely minutes. Use `chance_shared(people,
days, trials, seed)` again. Here `people` counts meteors and
`days` counts minutes. Each trial counts once if any minute
has at least two meteors.

```python exec
id: your-world-1--space-and-physics
def chance_shared(people, days, trials, seed):
    """The share of trials in which two of the people share a day."""
    # Your code here.
```

```hint
`[random.randint(1, days) for _ in range(people)]` gives each meteor a minute. Two share a minute when the set of minutes is smaller than the list.
```

```inputs
chance_shared(10, 60, 10000, 1)
chance_shared(5, 60, 10000, 1)
chance_shared(23, 365, 10000, 1)
```

```solution
def chance_shared(people, days, trials, seed):
    """The share of trials in which two of the people share a day."""
    random.seed(seed)
    shared = 0
    for _ in range(trials):
        days_given = [random.randint(1, days) for _ in range(people)]
        if len(set(days_given)) < people:
            shared += 1
    return shared / trials
---
The simulation gives 0.5526 and the model's exact chance
is about 0.548. The third comparison row uses 23 draws and
365 slots, so the same function also gives the birthday
result. A trial with several shared minutes still counts
as one trial with a repeat.
```

</div>

## Thinking it through

**10.** Someone suggests a tidier method. Instead of throwing darts at
random, lay a regular grid of points over the square, and count the
points inside the curve. There is no randomness, no wobble, and the same
answer every time. Is that better?

<details class="dl-answer"><summary>answer</summary>

A regular grid can work well for a smooth boundary in two
dimensions. Try picturing a grid over the lens. How many
points near the boundary would change sides if the grid
shifted slightly? The spacing and alignment affect the answer.

A grid with 100 choices for each coordinate has $100^2$
points in two dimensions and $100^{10}$ in ten. Sampling
1,000 random points still gives us 1,000 points in ten
dimensions. For independent hit-or-miss draws the spread
scales with $1/\sqrt{n}$, though the size of the spread
depends on the shape and how often the darts hit.

</details>

**11.** Two runs give estimates near 3.19 and 3.11.
One uses seed 1 and one seed 2. What would you compare
before deciding whether the gap is surprising?

<details class="dl-answer"><summary>answer</summary>

Start by checking the number of darts and how we define
a hit. With only a few hundred darts, differences of this
size are plausible. The gap would deserve a closer look
if both runs used millions of darts.

If we want an exact replay, compare the seed, inputs, order
of random calls and Python environment. Calling the supplied
`estimate_pi(n)` twice with the same `n` uses seed 0 twice.
For a comparison across runs we need to pass different seeds.

</details>

## From earlier

**12.** From [Comprehensions, grids and
aliasing](tutorial:comprehensions-and-grids). Can you write
`estimate_pi_short(n, seed=0)` with a single `sum(1 for ... if ...)`,
in place of the loop? It should give exactly the tutorial's numbers.

```python exec
id: from-earlier-1
def estimate_pi_short(n, seed=0):
    """estimate_pi, with a comprehension in place of the loop."""
    # Your code here.
```

```hint
`sum(1 for _ in range(n) if ...)` counts the darts that pass the test.
Draw `x` before `y`, with `random.random() ** 2 + random.random() ** 2
<= 1`, so the numbers come in the same order as in the loop.
```

```inputs
estimate_pi_short(100)
estimate_pi_short(100000)
```

```solution
def estimate_pi_short(n, seed=0):
    """estimate_pi, with a comprehension in place of the loop."""
    random.seed(seed)
    hits = sum(1 for _ in range(n) if random.random() ** 2 + random.random() ** 2 <= 1)
    return 4 * hits / n
---
The estimates are 3.04 and 3.14844, matching the tutorial's
two cases. Each expression draws two coordinates in sequence.
For a circle, swapping $x$ and $y$ leaves the squared distance
the same. For the region below $y = x^2$, swapping the
coordinates can change whether a dart is a hit.

```
