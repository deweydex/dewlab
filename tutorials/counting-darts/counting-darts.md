---
title: "Monte Carlo simulation: estimating π with random darts"
year: "2026-2027"
version: 2026.12.25.1
covers:
  a-question-you-can-answer-by-throwing-things:
    covers: [CMPS-LO3]
  one-dart-at-a-time:
    covers: [CMPS-LO3]
  watching-it-settle:
    covers: [CMPS-LO3]
  more-darts-better-on-average:
    covers: [CMPS-LO3, CMPS-LO13]
  your-world:
    touches: [CMPS-LO3]
worlds:
  living-systems: An atoll, a ring-shaped coral reef around a lagoon.
  queues-and-crowds: Two friends meeting at the gate of a theme park.
  spread: A wildfire, stopped by a road.
  space-and-physics: The shadow of an asteroid.
---

# Monte Carlo simulation: estimating π with random darts

Could we estimate the area of a reef from a map and a count?
Imagine scattering points evenly at random over a rectangle
that contains the reef. If about a third of the points land on
the reef, we can estimate its area as a third of the rectangle.

We'll test the idea on a quarter-circle, where we can compare
our estimate with a known answer. A **Monte Carlo simulation**
uses random samples to estimate a quantity. Here the samples
are points made with the [random number generator](tutorial:leaving-it-to-chance),
and each point is one dart.

## A question you can answer by throwing things

Picture a square, one unit on each side. Inside it, draw a quarter of a
circle, with its centre at one corner and a radius of 1.

The square's area is $1 \times 1 = 1$. The quarter-circle's area is a
quarter of the area of a full circle of radius 1, which is $\pi/4$.

Choose each coordinate uniformly from 0 to 1, independently
of the other. In this model, a dart's chance of landing in
a region is the region's share of the square. What fraction would you
expect to land inside the quarter-circle?

$$\frac{\text{quarter-circle area}}{\text{square area}} = \frac{\pi/4}{1} = \frac{\pi}{4}$$

So four times the fraction of hits gives an estimate of $\pi$.
The area formula explains why the method works. To run the
estimate, we only need a test for a hit. For $(x,y)$ in our unit
square, $x^2 + y^2 \le 1$ means the squared distance to the
origin is at most 1, by Pythagoras' theorem. We count the
boundary as a hit.

```python exec
id: a-question-you-can-answer-by-throwing-things-1
def inside_circle(x, y):
    """True when the point lies within the quarter-circle of radius 1."""
    return x * x + y * y <= 1

print(inside_circle(0.2, 0.3))   # near the corner the curve encloses
print(inside_circle(0.9, 0.9))   # out past the curve
```

### Your turn

The point $(0.6, 0.8)$ gives us a boundary case to check.
You could work out $0.6^2 + 0.8^2$, predict whether the cell
will print `True`, then try `print(inside_circle(0.6, 0.8))`.

```python exec
id: a-question-you-can-answer-by-throwing-things-2
hint: 0.36 + 0.64. The answer is exactly on the boundary, which is why this particular point is worth asking about.
```

## One dart at a time

Each dart takes two calls to `random.random()`, one for $x$
and one for $y$. Each coordinate can be 0 and stays below 1.

The function counts hits among `n` darts and returns `4 * hits / n`.
Use a positive whole number for `n`. The default seed is 0.
Each call resets the generator, so the same seed and dart count
repeat the calculation in the same Python environment.

```python exec
id: one-dart-at-a-time-1
import random

def estimate_pi(n, seed=0):
    """Throw n darts at the unit square; return 4 x the fraction inside.

    Seeds itself, so every call is repeatable and independent of whatever
    ran before it — the habit from the last tutorial, doing real work here.
    """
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

The cell prints 3.04. That means 76 out of 100 darts hit.
The estimate is about 0.10 away from $\pi$. A different
batch of 100 darts may give a different estimate, even
with the same hit test.

### Your turn

Try 1,000 and 10,000 darts with the same seed. The longer
runs include the earlier darts. How much does the gap from
$\pi$ change when we count the extra darts?

```python exec
id: one-dart-at-a-time-2
hint: Call estimate_pi for each dart count and compare the results with math.pi after importing math.
```

## Watching it settle

What would we see if we checked the estimate after each dart?
A **running estimate** uses all the darts thrown so far.
The cell keeps 5,000 estimates and draws them as a line.
Before running the cell, picture how a single hit might
change the estimate early on and much later.

```python exec
id: watching-it-settle-1
import random
import matplotlib.pyplot as plt

random.seed(0)

hits = 0
running = []
for throw in range(1, 5001):
    x, y = random.random(), random.random()
    if inside_circle(x, y):
        hits += 1
    running.append(4 * hits / throw)

plt.plot(running, linewidth=0.8)
plt.axhline(3.14159, color="grey", linestyle="--", label="π")
plt.ylim(2.6, 3.6)
plt.xlabel("darts thrown")
plt.ylabel("estimate")
plt.legend()
```

The dashed line marks 3.14159, a reference value close to $\pi$.
The graph starts at index 0, which represents the first dart.
The vertical scale shows values from 2.6 to 3.6, so some
early estimates fall outside the view.

With ten darts, replacing one miss with a hit raises the
estimate by 0.4. With a thousand darts the same change raises
the estimate by 0.004. An extra dart has less influence on a
long run, though the next estimate can move further from $\pi$.

### Your turn

You could try a different seed and compare early and late
parts of the two curves. Printing `running[-1]` gives the
estimate after all 5,000 darts even when the line is hard to read.

```python exec
id: watching-it-settle-2
hint: Compare changes between nearby points at the start and at the end.
```

## More darts, better on average

The next cell prints the estimate and its **absolute error**,
the distance from $\pi$. For example, 3.04 is about 0.10 below
$\pi$ and has an absolute error of about 0.10.

Pick a row you expect to be closest before you run the cell.
Afterwards, use the last column to check your prediction.

```python exec
id: more-is-not-reliably-better-1
import math

for n in [100, 1000, 10000, 100000]:
    estimate = estimate_pi(n)
    print(f"n = {n:>6}   estimate = {estimate:.5f}   off by {abs(estimate - math.pi):.5f}")
```

With seed 0, the absolute error drops from about 0.102 at 100
darts to about 0.00639 at 10,000. At 100,000 darts, the error
is about 0.00685. Adding 90,000 darts made this estimate a
little worse.

Next, let's hold the dart count at 100,000 and change the
seed. Look at how far apart the four estimates are, then
look at how far each is from $\pi$.

```python exec
id: more-is-not-reliably-better-3
for seed in [0, 1, 2, 3]:
    estimate = estimate_pi(100000, seed=seed)
    print(f"seed = {seed}   estimate = {estimate:.5f}")
```

The estimates range from 3.13472 to 3.14844. The four-run
average is 3.14116. That average is closer to $\pi$ than any
one of these four runs.

**Accuracy** describes closeness to the target. **Precision**
describes how tightly results group across repeated runs.
The four estimates are spread out even though their average
is close. To explain why the method is centred on $\pi$, we
can go back to the area. A dart has a hit probability of
$\pi/4$, so the expected hit fraction is $\pi/4$ and the
expected estimate is $\pi$.

For independent darts, a measure of the spread across runs,
the **standard deviation**, scales with $1/\sqrt{n}$. Four times
as many darts halves that spread. A hundred times as many
reduces the spread to a tenth. A particular result may still
be further from $\pi$, as seed 0 showed.

### Your turn

Suppose we want one tenth of the typical spread for 100,000
darts. How many darts does the square-root rule suggest?
You can test the same trade-off at smaller counts in the
lab bench below.

```python exec
id: more-is-not-reliably-better-2
hint: Which dart count has a square root ten times as large as the square root of 100,000?
```

## Your world

We can use the same counting loop for a different shape.
The function passed as `inside` tells us whether a point is
a hit. `estimate_area(inside, width, height, n, seed=0)`
samples a rectangle from 0 up to `width` across and 0 up
to `height` vertically. We can multiply the random coordinate
by the corresponding side length to cover the rectangle.
The estimated area is the hit fraction times the rectangle's area.

Choose a world. Each gives you a different rule for a hit
and a point you can check before estimating the area.

<div class="dl-world" data-world="living-systems">

An atoll is a ring of coral reef around a lagoon. Our model
uses circles centred at $(1,1)$, with radii 1 and 0.5. Darts
in the lagoon count as misses. Use the supplied `inside_reef`
test when you write `estimate_area` for the 2 by 2 square.

```python exec
id: your-world-1--living-systems
def inside_reef(x, y):
    """True when the point is on the ring of reef."""
    return 0.25 <= (x - 1) ** 2 + (y - 1) ** 2 <= 1


def estimate_area(inside, width, height, n, seed=0):
    """The share of n random darts that land inside, times the box's area."""
    # Your code here.
```

```hint
Try the centre of the box in `inside_reef`. Then adapt the loop in `estimate_pi` to use the supplied test and the area of the 2 by 2 square.
```

```inputs
round(estimate_area(inside_reef, 2, 2, 1000), 3)
round(estimate_area(inside_reef, 2, 2, 100000), 3)
inside_reef(2 / 2, 2 / 2)
```

```solution
def inside_reef(x, y):
    """True when the point is on the ring of reef."""
    return 0.25 <= (x - 1) ** 2 + (y - 1) ** 2 <= 1


def estimate_area(inside, width, height, n, seed=0):
    """The share of n random darts that land inside, times the box's area."""
    random.seed(seed)
    hits = 0
    for _ in range(n):
        x = random.random() * width
        y = random.random() * height
        if inside(x, y):
            hits += 1
    return width * height * hits / n
---
The estimates are 2.216 and 2.343. The exact area is the
outer circle's area minus the lagoon's, $0.75\pi \approx 2.356$.
The centre returns `False` because that point is in the lagoon.
Try `inside_reef(1.75, 1)` to check a point on the ring.
```

</div>

<div class="dl-world" data-world="queues-and-crowds">

Two friends each arrive at a random time during the same hour.
Our model treats all times as equally likely and draws each
time independently. Either friend will wait up to 10 minutes
for the other. Let $x$ and $y$ be their arrival times as fractions
of the hour. A hit means the times are at most $10/60$ of an
hour apart. Use `they_meet` as the hit test in the 1 by 1 square.

```python exec
id: your-world-1--queues-and-crowds
def they_meet(x, y):
    """True when the two arrival times are within 10 minutes."""
    return abs(x - y) <= 10 / 60


def estimate_area(inside, width, height, n, seed=0):
    """The share of n random darts that land inside, times the box's area."""
    # Your code here.
```

```hint
Scale the two random numbers to the box dimensions, then pass them to `inside`. With `they_meet`, two equal times should count as a hit.
```

```inputs
round(estimate_area(they_meet, 1, 1, 1000), 3)
round(estimate_area(they_meet, 1, 1, 100000), 3)
they_meet(1 / 2, 1 / 2)
```

```solution
def they_meet(x, y):
    """True when the two arrival times are within 10 minutes."""
    return abs(x - y) <= 10 / 60


def estimate_area(inside, width, height, n, seed=0):
    """The share of n random darts that land inside, times the box's area."""
    random.seed(seed)
    hits = 0
    for _ in range(n):
        x = random.random() * width
        y = random.random() * height
        if inside(x, y):
            hits += 1
    return width * height * hits / n
---
The estimated chance is 0.279 with 1,000 trials and 0.307 with
100,000. The exact chance is $1 - (5/6)^2 = 11/36 \approx 0.306$.
The square includes every pair of arrival times. Two triangles,
each with legs of length $5/6$, together give the fraction
where the wait is too long.

Try a five-minute wait with the same seed and trial count.
Each pair of arrival times stays the same. Which pairs can
change from a hit to a miss?
```

</div>

<div class="dl-world" data-world="spread">

In this model, a fire can burn within distance 1 of $(1,1)$.
A road at $x = 1.4$ stops the fire on the right, and the
model counts the road itself as unburned. Use `burns` as
the test to estimate the burned area in the 2 by 2 square.

```python exec
id: your-world-1--spread
def burns(x, y):
    """True when the fire reaches the point."""
    return (x - 1) ** 2 + (y - 1) ** 2 <= 1 and x < 1.4


def estimate_area(inside, width, height, n, seed=0):
    """The share of n random darts that land inside, times the box's area."""
    # Your code here.
```

```hint
Try `(1.3, 1)` and `(1.5, 1)` in `burns`. The test must use both coordinates. Multiply the hit fraction by the area of the 2 by 2 square.
```

```inputs
round(estimate_area(burns, 2, 2, 1000), 3)
round(estimate_area(burns, 2, 2, 100000), 3)
burns(2 / 2, 2 / 2)
```

```solution
def burns(x, y):
    """True when the fire reaches the point."""
    return (x - 1) ** 2 + (y - 1) ** 2 <= 1 and x < 1.4


def estimate_area(inside, width, height, n, seed=0):
    """The share of n random darts that land inside, times the box's area."""
    random.seed(seed)
    hits = 0
    for _ in range(n):
        x = random.random() * width
        y = random.random() * height
        if inside(x, y):
            hits += 1
    return width * height * hits / n
---
The estimates are 2.260 and 2.335. A formula for the area of
a slice of the circle gives about 2.349. The centre returns
`True` because it is on the burned side of the road.

If the road moved to $x = 1$, what fraction of the full
circle would burn? You can change the cutoff in `burns`
and compare the simulation with your prediction.
```

</div>

<div class="dl-world" data-world="space-and-physics">

Seen from a spacecraft, an asteroid casts a shadow we model
as an ellipse. The ellipse is 4 units wide and 2 units tall,
centred at $(2,1)$. Use `in_shadow` to decide which darts in
the 4 by 2 box count towards the shadow.

```python exec
id: your-world-1--space-and-physics
def in_shadow(x, y):
    """True when the point is inside the ellipse."""
    return (x - 2) ** 2 / 4 + (y - 1) ** 2 <= 1


def estimate_area(inside, width, height, n, seed=0):
    """The share of n random darts that land inside, times the box's area."""
    # Your code here.
```

```hint
Use `random.random() * width` and `random.random() * height` for the coordinates. What area do you multiply the hit fraction by in this world?
```

```inputs
round(estimate_area(in_shadow, 4, 2, 1000), 3)
round(estimate_area(in_shadow, 4, 2, 100000), 3)
in_shadow(4 / 2, 2 / 2)
```

```solution
def in_shadow(x, y):
    """True when the point is inside the ellipse."""
    return (x - 2) ** 2 / 4 + (y - 1) ** 2 <= 1


def estimate_area(inside, width, height, n, seed=0):
    """The share of n random darts that land inside, times the box's area."""
    random.seed(seed)
    hits = 0
    for _ in range(n):
        x = random.random() * width
        y = random.random() * height
        if inside(x, y):
            hits += 1
    return width * height * hits / n
---
The estimates are 6.144 and 6.258. The ellipse has horizontal
and vertical radii of 2 and 1, so its area is $2\pi \approx 6.283$.
The centre counts as a hit. Try one unit to the right of the
centre and then 1.1 units above it. Why does the hit test
treat the horizontal and vertical distances differently?
```

</div>

## Lab bench

The lab bench repeats the estimate for several seeds. It prints
the lowest, highest and average estimate. The histogram groups
similar estimates into bars. Each bar's height shows how many
runs gave an estimate in that interval.

```python exec
id: lab-bench-1
import math
import matplotlib.pyplot as plt

DARTS = 10000      # darts in each run
RUNS = 20          # how many runs
FIRST_SEED = 0     # the runs use seeds FIRST_SEED, FIRST_SEED + 1, and so on

estimates = [estimate_pi(DARTS, seed=FIRST_SEED + run) for run in range(RUNS)]
print(f"lowest:  {min(estimates):.4f}")
print(f"highest: {max(estimates):.4f}")
print(f"average: {sum(estimates) / len(estimates):.4f}")

plt.hist(estimates, bins=10)
plt.axvline(math.pi, color="grey", linestyle="--", label="π")
plt.xlabel("estimate")
plt.ylabel("runs")
plt.legend()
```

You can choose a comparison using this cell.

1. Keep seeds 0 to 19. Compare 1,000 darts per run with
   100,000. Calculate the mean absolute error across the 20
   estimates for each count. Check whether every seed improved.
2. Compare the average of twenty 10,000-dart runs with a single
   200,000-dart run. Both use the same total number of darts.
   In the twenty-run case, does a dart in one batch count any
   more than a dart in another?
3. Try a triangle of known area inside the unit square. Divide
   `estimate_pi`'s output by 4 to recover the hit fraction, then
   multiply by the area of the square.
4. Choose a tolerance, such as 0.01 from $\pi$. How many of
   your 20 runs meet it? Try a new group of seeds before using
   the result to plan a future run.

## Reflection

Every world needs a trial and a rule for a hit. For two
arrivals, a hit means a meeting. For an atoll, a hit means
a point on the reef. The fraction of hits answers a question
about the model.

Suppose we use a map to estimate the area of a real reef.
More darts can reduce the variation between runs. To check
whether the estimate describes the real reef, we'd also want
to know how the map marks its boundaries.

## Where to read more

Metropolis, N. and Ulam, S. (1949). *The Monte Carlo Method.* Journal of the
American Statistical Association, 44(247), 335–341.
<https://doi.org/10.1080/01621459.1949.10483310>. This is the paper that
named the method. The authors wrote it while they were using the method on
problems nobody could solve any other way. It is short, and much easier to
read than its date suggests.

Downey, A. B. (2014). *Think Stats* (2nd ed.). O'Reilly.
<https://greenteapress.com/thinkstats2/>. Chapter 9 uses simulation to answer
statistical questions without formulas. It applies this tutorial's argument
to real data.

Robert, C. P. and Casella, G. (2004). *Monte Carlo Statistical Methods*
(2nd ed.). Springer. This is the standard graduate reference, far beyond
this course's level. We list it because Chapter 1's opening pages make
the same argument as this tutorial. The method is most useful on
problems where no formula is available. It is worth seeing the people
who use it for real work say so.

AlphaPhoenix (2016). *RainPi: Calculate Pi with Raindrops!*
<https://www.youtube.com/watch?v=I-BC_vI4CAE>. Our darts are random
numbers from Python. Brian Haidet used real raindrops instead, falling on
sensors shaped to do the same job. The video is four minutes long.

PurpleMind (2025). *Why Do Random Matchsticks Calculate Pi?*
<https://www.youtube.com/watch?v=8stFid5aI9k>. Drop matchsticks on a floor
of straight lines, count how many cross a line, and pi appears. This video
shows why. It is eight minutes long.
