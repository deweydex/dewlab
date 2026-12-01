---
title: "Walks and darts: what chance can compute"
year: "2026-2027"
version: 2026.12.01.1
---

# Walks and darts: what chance can compute

In the previous tutorial, random choices allowed us to construct a
city without specifying each building. We can also use those choices
to model a process or estimate a quantity that might be difficult
to calculate directly. Here we will investigate a wandering path,
then use a collection of random points to estimate $\pi$.

![A white 101 by 101 grid with a dark, ragged cloud of squares in the middle, where a walker has crossed its own path many times.](a-random-walk.png)

## A random walk

Imagine a walker on a square grid who chooses one of four
directions at random before each move. Unlike the independent
points we scattered earlier, the position reached by one move
determines where the next move begins.

Our function `random_walk(canvas, steps, seed)` should begin at
the middle of a non-empty canvas. In each iteration, we paint
the current position, then choose a direction and move. A move
that would cross the boundary leaves the walker at the edge,
which means that exactly one layer of ink is added in each
iteration.

How could we use the dimensions of the canvas to calculate
the starting position and constrain the proposed moves?

```python exec
id: random-walk-1
toolkit: yes
expect: (lambda c: (random_walk(c, 50, 1), sum(map(sum, c)) == 50 and c[5][5] >= 1)[1])(make_canvas(11, 11))
import random
def random_walk(canvas, steps, seed):
    """Start in the middle of the canvas. For each step, paint where you are, then move one square up, down, left or right at random. Stay on the canvas."""
    # In words: start in the middle. For each step, paint where you are, choose one of four directions
    # at random, and move one square that way.
    # How do you keep the row and the column on the canvas? (Think of min and max.)
    ...
```

```python toolkit-reference
for: random-walk-1
import random
def random_walk(canvas, steps, seed):
    random.seed(seed)
    row = len(canvas) // 2
    column = len(canvas[0]) // 2
    for step in range(steps):
        paint_point(canvas, row, column)
        direction = random.randint(0, 3)
        if direction == 0:
            row = row + 1
        elif direction == 1:
            row = row - 1
        elif direction == 2:
            column = column + 1
        else:
            column = column - 1
        row = min(max(row, 0), len(canvas) - 1)             # stay on the canvas
        column = min(max(column, 0), len(canvas[0]) - 1)
```

```hint
after: 3 errors
After 50 steps the ink on the canvas should add up to 50, because every
step paints one square. Does yours? What happens to the row when the
walker is on the top row and moves up?
```

```solution
import random
def random_walk(canvas, steps, seed):
    random.seed(seed)
    row = len(canvas) // 2
    column = len(canvas[0]) // 2
    for step in range(steps):
        paint_point(canvas, row, column)
        direction = random.randint(0, 3)
        if direction == 0:
            row = row + 1
        elif direction == 1:
            row = row - 1
        elif direction == 2:
            column = column + 1
        else:
            column = column - 1
        row = min(max(row, 0), len(canvas) - 1)             # stay on the canvas
        column = min(max(column, 0), len(canvas[0]) - 1)
---
Each random integer corresponds to one of the four possible
directions. After calculating a new position, the nested `min` and
`max` calls constrain the coordinates to the canvas. A proposed move
beyond an edge leaves the walker on that edge.
```

The following image records the positions visited by a walk of
several thousand steps. We can vary the seed to obtain different
paths, or change the number of steps to explore how the pattern
develops.

![A white 101 by 101 grid with a dark, ragged cloud of squares in the middle, where a walker has crossed its own path many times.](a-random-walk.png)

```python exec
id: random-walk-2
# Your walk
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(101, 101)
random_walk(canvas, 4000, 11)
show_picture(canvas, darkest=6)
---
The walk paints 4000 layers of ink, distributed across the squares
visited. Since the walker can return to a previous position, the
darker areas reveal places where the path has crossed itself repeatedly.
```

Since every visit adds a layer of ink, summing the canvas gives
us the number of recorded visits. Counting the squares with
positive ink instead tells us how many different positions
the walker visited. Would we expect those two quantities to
grow at the same rate?

```python exec
id: random-walk-3
for steps in [100, 1000, 10000]:
    canvas = make_canvas(301, 301)
    random_walk(canvas, steps, 1)
    visited = sum(1 for row in canvas for ink in row if ink > 0)
    print(steps, "steps visited", visited, "different squares")
```

```predict
type: choice

Will 10 000 steps visit about ten times as many squares as 1000 steps?

- Yes, about ten times as many
  - The walker often returns to squares it has already visited.
- Fewer than ten times as many
- About the same number
```

The example uses a larger canvas and a fixed seed, allowing us
to compare different lengths of the same sequence of moves.
We could repeat that experiment with several seeds to investigate
how much the number of visited squares varies between walks.

## Darts at a square

Consider a square with sides of length 1, containing a quarter
circle of radius 1. Its area is 1, and the quarter circle covers
$\pi/4$ of that area. If we choose points uniformly across the
square, the probability of choosing one inside the quarter
circle is therefore $\pi/4$.

We do not need to know $\pi$ to decide whether a point lies
inside the circle. From Pythagoras, a point $(x,y)$ lies within
a distance of 1 from the origin when $x^2+y^2\leq 1$.

Could we use that condition to estimate the area from a large
number of randomly chosen points? Our function
`estimate_pi(darts, seed)` should accept a positive integer
number of darts and return four times the fraction that land
inside the quarter circle.

```python exec
id: estimate-pi-1
toolkit: yes
expect: 3.0 < estimate_pi(10000, 1) < 3.3 and estimate_pi(100, 5) == estimate_pi(100, 5)
import random
def estimate_pi(darts, seed):
    """Throw darts at the unit square and return four times the fraction that land inside the quarter circle of radius 1."""
    # Returns: one number. What type is it?
    # In words: throw darts at the unit square, count those with x * x + y * y <= 1,
    # and return four times the fraction that landed inside.
    # Which random function gives a decimal from 0 to 1?
    ...
```

```python toolkit-reference
for: estimate-pi-1
import random
def estimate_pi(darts, seed):
    random.seed(seed)
    inside = 0
    for dart in range(darts):
        x = random.random()
        y = random.random()
        if x * x + y * y <= 1:                 # inside the quarter circle of radius 1
            inside = inside + 1
    return 4 * inside / darts                   # the quarter circle covers pi / 4 of the square
```

```hint
after: 3 errors
With 10 000 darts the answer should be near 3.14. If it is near 0.78,
what did you forget to multiply by?
```

```solution
import random
def estimate_pi(darts, seed):
    random.seed(seed)
    inside = 0
    for dart in range(darts):
        x = random.random()
        y = random.random()
        if x * x + y * y <= 1:                 # inside the quarter circle of radius 1
            inside = inside + 1
    return 4 * inside / darts                   # the quarter circle covers pi / 4 of the square
---
The quarter circle occupies $\pi/4$ of the unit square. For uniformly
sampled points, the fraction inside estimates that area, and multiplying
by four gives an estimate of $\pi$. The estimate varies with the sample;
repeating the calculation with the same seed reproduces the same sample.
```

We might expect a larger sample to give a more accurate estimate,
although there is no guarantee that every increase in sample
size will improve the result. The next cell uses the same seed
for several sample sizes, so we can investigate how the estimate
develops as we include more points.

```python exec
id: estimate-pi-2
for darts in [100, 1000, 10000, 100000]:
    print(darts, estimate_pi(darts, 1))
```

```predict
type: number
tolerance: 0.05

What is the last number the cell prints, for 100 000 darts?
```

We can also represent the experiment as a picture. On a
hundred-by-hundred canvas, each randomly selected position
receives one layer of ink, with an additional layer if it
belongs to the quarter circle. The resulting image should
reveal the shape whose area we are estimating.

![A white 100 by 100 grid with grey and black squares scattered over it. The black squares fill a quarter of a circle in the bottom left corner.](darts.png)

```python exec
id: estimate-pi-3
# Your darts
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(100, 100)
random.seed(3)
inside = 0
for dart in range(1500):
    x = random.randint(0, 99)
    y = random.randint(0, 99)
    paint_xy(canvas, x, y)
    if x * x + y * y <= 99 * 99:
        paint_xy(canvas, x, y)                  # a dart inside the circle gets a second layer
        inside = inside + 1
print(4 * inside / 1500)
show_picture(canvas, darkest=2)
---
A dart inside the quarter circle contributes two layers of ink,
whereas one outside contributes one. Multiple darts can also land on
the same square, so the colour is not an exact record of membership.
This discrete grid illustrates the continuous sampling calculation,
although rounding the possible positions changes the probability slightly.
```

How much variation would we see in estimates that use the same
number of darts but different seeds? We can compare the next
five results with one another, and with the value of $\pi$
provided by Python's `math` module.

```python exec
id: estimate-pi-4
for seed in range(5):
    print(seed, estimate_pi(1000, seed))        # the same number of darts, five different seeds
```

## Looking back

We have used random sampling to estimate an area, an approach
known as a *Monte Carlo method*. The typical sampling error
decreases in proportion to $1/\sqrt{n}$, where $n$ is the
number of independent samples. Reducing that error by a factor
of ten therefore requires roughly a hundred times as many
samples, although the accuracy of any particular estimate
remains uncertain.

Our challenge is to estimate the area of a shape whose formula
might not be familiar to us, such as a disc with a square hole.
We would need to describe a region from which to sample points
and develop a rule that identifies which points belong to the
shape. Could we display the sampled points alongside the
calculated estimate?

```python challenge
# A hard shape, and darts. Your toolkit has random, paint_xy and estimate_pi.
import random
```

## Where to read more

Wikipedia. *Monte Carlo method.*
<https://en.wikipedia.org/wiki/Monte_Carlo_method>. An introduction
to the use of random sampling in numerical calculations.
