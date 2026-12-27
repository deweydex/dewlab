---
title: "Straight lines: slope and gradient"
year: "2026-2027"
version: 2026.12.27.1
covers:
  how-steep-is-a-ramp:
    covers: [MIT-4.2]
    touches: [MIT-1.7]
  the-rule-for-a-ramp:
    covers: [MIT-4.2]
    touches: [PDP-LO6, MIT-1.7]
  slope-between-any-two-points:
    covers: [MIT-4.2]
    touches: [PDP-LO8, PDP-LO10]
  a-wall-has-no-slope:
    covers: [MIT-4.2]
    touches: [PDP-LO9]
  a-line-as-a-rule-y-mx-c:
    covers: [MIT-4.1]
    touches: [MIT-3.1, PDP-LO8]
  every-line-at-once-ax-by-c-0:
    covers: [MIT-4.1]
    touches: [MIT-1.7]
  parallel-and-perpendicular:
    covers: [MIT-4.2]
---

# Straight lines: slope and gradient

How could we measure a rock on the Moon if we can barely see the rock
in a photograph? A shadow can give away the height.

Let’s start with a triangle we can see from the side. We’ll use the
same calculation for a ramp and a ray of sunlight, then try a puzzle
about a ramp that gets gentler and fails a test.

> **Reading the diagrams.** We’ll use a flat grid with $x$ across and $y$ up.
> Python can store a point as a *pair*{.term} of numbers in a *tuple*{.term}.
> For example, `(3, 0.3)` puts the top of a ramp 3 metres across
> and 0.3 metres up from the foot.

## Warm-up

The first question is from
[Machines that take a number](tutorial:machines-that-take-a-number#a-machine-with-one-slot),
and the second from
[A row of numbers](tutorial:a-row-of-numbers#counting-from-0).

```question
id: straight-warm-up-1
type: fill-in-the-blank

The TMP36 temperature chip follows the rule $f(x) = 100x - 50$, where
$x$ is its voltage. At 0.75 volts it reads {25} °C.
```

```question
id: straight-warm-up-2
type: multiple-choice
answer: 3

After `point = (3, 7)`, what is `point[1]`?

- 3
  - Counting starts at 0, so `point[0]` is 3.
- (3, 7)
  - `point` on its own is the whole pair; `[1]` picks one item.
- 7
  - Counting from 0, index 1 is the second item.
- an `IndexError`
  - The pair has indexes 0 and 1, so 1 is inside it.
```

## How steep is a ramp?

A ramp rises 30 cm to the door of a community hall. The step gives us
the *rise*, the vertical change in height. The *run* (also called the
*going*) is the horizontal distance along the ground. In this sketch
the run is 3 m. The sloping surface is a little longer.

<img src="ramp-from-the-side.svg" alt="The hall's ramp seen from the side, drawn to scale. A long, thin triangle rises from the ground to the top of a step at the door. Its run, or going, along the ground is 3 m, and its rise, the height of the step, is 0.3 m.">

Imagine fitting the same climb into just 1 metre of ground. We’d gain
all 30 cm in one metre. Over 3 metres, how much height would we gain
per metre?

$$\text{slope} = \frac{\text{rise}}{\text{run}}$$

*Gradient* is another word for *slope*. Both distances in the first
cell are in metres. The two printouts describe the same climb in
different ways.

```python exec
id: straight-ramp-1
rise = 0.3   # metres, the height of the step
run = 3.0    # metres along the ground
ramp_slope = rise / run
print(ramp_slope)
print("1 in", round(1 / ramp_slope))
```

The first line prints `0.09999999999999999`. The small difference from
$0.1$ comes from the way Python stores a *float*{.term}, as we saw in
[Everything is ones and
zeros](tutorial:everything-is-ones-and-zeros#why-01-02-is-not-03).

A slope of $0.1$ means a rise of 10 cm for every metre across. For a
rise of one whole metre, we’d need 10 metres across at the same
gradient. That’s the second line, `1 in 10`, also written $1:10$.

For a rising ramp, `1 / ramp_slope` gives the run per unit of rise. The
cell rounds the result to a whole number for display. We’ll use the
original slope for comparisons.

**A shadow on the Moon.** In [NASA’s photograph of the Apollo 11
landing site](https://science.gsfc.nasa.gov/attic/spacemath.gsfc.nasa.gov/Algebra1/Lunar21.pdf),
each pixel covers about 1.4 m across. The part of the lunar module left
on the Moon stands about 3.5 m tall and casts a shadow roughly 27 m
long.

Imagine tracing a ray of sunlight backwards from the tip of the shadow
to the top of the module. In a side view, the shadow gives us the run
and the module gives us the rise.

Suppose a nearby rock casts a shadow three pixels long. On level
ground, how tall would you estimate the rock to be?

<details class="dl-answer"><summary>Using the lunar module as a measuring stick</summary>

The shadow is about $3 \times 1.4 = 4.2$ metres long. The sunlight
reaches the rock and the module at the same angle, so both triangles
have the same gradient. For every metre across, we rise about
$3.5/27$ metres. The rock’s height is about

$$4.2 \times \frac{3.5}{27} \approx 0.54 \text{ m}.$$

Even a rock too narrow to fill a pixel could leave a shadow several
pixels long. If the Sun rose higher in the sky, what would happen to
the length of the shadow?

</details>

## The rule for a ramp

Back at the hall, suppose we move the foot of the ramp from 5 m to
5.1 m away from the door. The climb gets gentler. Could a program
accept the first design and reject the second?

Here’s a simplified rule for our experiment. The program sorts ramps
into three groups by run. Longer runs get a lower limit on steepness.
We’re testing how the program makes decisions. A real access design
needs more than this classroom model.

| Horizontal run | Maximum gradient in our model |
|---|---|
| Up to and including 2 m | 1:12 |
| Over 2 m and up to 5 m | 1:15 |
| Over 5 m and up to 10 m | 1:20 |

As in [Choosing a
path](tutorial:choosing-a-path#more-than-two-paths-elif), Python takes
the first matching branch. A run of 1.5 m meets all three `<=` tests,
so the order matters.

For the 3 m sketch, predict the answer to `steep enough to fail?` A
result of `True` means the slope exceeds the limit.

```python exec
id: straight-rule-1
def steepest_allowed(going):
    """Return the steepest slope allowed for a ramp with this going, in metres.

    Uses the three rows of the table. Gives back None past 10 m, where
    the table has no row.
    """
    if going <= 2:
        return 1 / 12
    elif going <= 5:
        return 1 / 15
    elif going <= 10:
        return 1 / 20
    return None

limit = steepest_allowed(run)
print("the ramp:", round(ramp_slope, 3), " the limit:", round(limit, 3))
print("steep enough to fail?", ramp_slope > limit)
```

The program prints `True`. The slope is $0.1$, above the model’s limit
of $1/15$, or about $0.067$. Python rounds the displayed numbers and
compares the original values.

### Your turn

Let’s try the extra 10 cm. Keep the rise at 0.3 m. In the first cell,
change `run` to `5.0`, then run both cells in order. Predict which
numbers will get smaller when you change `run` to `5.1`. Run both cells
again and compare the two verdicts.

<details class="dl-answer"><summary>What changed at 5 metres?</summary>

At 5 m, the slope is $0.06$, below the limit of about $0.067$. At 5.1 m
the slope falls to about $0.059$, but the limit drops to $0.05$. The
gentler ramp fails because the program has switched rows.

A run of 5.01 m would also switch rows. The model puts a sharp boundary
at 5 m even though the slope changes gradually.

</details>

How far beyond 5 m would the foot of the ramp have to go before the
program accepts the design again? You could try a few runs or [work
backwards](tutorial:running-a-formula-backwards#the-same-move-on-both-sides)
from the new limit using $\text{run} = \text{rise} / \text{slope}$.

For the two cells together, choose a positive run of at most 10 m.
Beyond 10 m the function returns `None` and the print line tries to
round it. When you’re ready to compare with the original sketch,
restore `run = 3.0` and run both cells again.

## Slope between any two points

Draw a straight line from $(1,2)$ to $(5,4)$. If you trace the line
backwards, your pencil goes down. Does the slope change sign?

From the first point to the second, the change in $x$ is $5-1=4$ and
the change in $y$ is $4-2=2$. The slope is $2/4=0.5$. We use $m$ for
the slope between points with different $x$ coordinates.

$$m = \frac{y_2 - y_1}{x_2 - x_1}$$

The cell draws the two points, the line through them, and the rise and
the run as dashed lines. The grey lines are the axes, through 0.

```python exec
id: straight-points-1
import matplotlib.pyplot as plt

start = (1, 2)
end = (5, 4)
plt.plot([start[0], end[0]], [start[1], end[1]], marker="o")
plt.plot([start[0], end[0]], [start[1], start[1]], linestyle="--", color="orange")
plt.plot([end[0], end[0]], [start[1], end[1]], linestyle="--", color="orange")
plt.text(3, 1.6, "run = 4")
plt.text(5.1, 3, "rise = 2")
plt.axis("equal")
plt.axhline(0, color="grey")
plt.axvline(0, color="grey")
```

A line can go downhill too. From $(0, 6)$ to $(3, 0)$, $y$ falls by 6
while $x$ grows by 3, so the rise is $-6$ and the slope is $-2$. A
*negative slope* means the line goes down as we read it from left to
right.

Here is a tool, and its last line is yours to write. The line
`x1, y1 = p` gives each value in the pair a name, as the *swap*{.term} on
[Sorting a hand of cards](tutorial:sorting-a-hand-of-cards#swapping-two-cards)
named two values at once.

```python exec
id: straight-toolkit-slope
toolkit: yes
def slope(p, q):
    """Return the slope of the straight line through the points p and q.

    p and q are (x, y) pairs with different x values.
    slope((1, 2), (5, 4)) is 0.5, and slope((0, 6), (3, 0)) is -2.
    """
    x1, y1 = p
    x2, y2 = q
    ...
```

```python toolkit-reference
for: straight-toolkit-slope
def slope(p, q):
    """Return the slope of the straight line through the points p and q.

    p and q are (x, y) pairs with different x values.
    slope((1, 2), (5, 4)) is 0.5, and slope((0, 6), (3, 0)) is -2.
    """
    x1, y1 = p
    x2, y2 = q
    return (y2 - y1) / (x2 - x1)
```

The comparison table runs your function alongside a solution. The
starter returns `None` until you add a `return` line. The first and
third rows use the same path in opposite directions. How would you
complete the third row by hand?

```inputs
for: straight-toolkit-slope
slope((1, 2), (5, 4))
slope((0, 6), (3, 0))      # downhill is negative
slope((5, 4), (1, 2))      # either order: the same as the first row?
slope((0, 3), (7, 3))      # flat ground
slope((0, 0), (3, 0.3))    # the hall's ramp...
ramp_slope                 # ...and its slope from the first cell
```

```solution
for: straight-toolkit-slope
def slope(p, q):
    """Return the slope of the straight line through the points p and q.

    p and q are (x, y) pairs with different x values.
    slope((1, 2), (5, 4)) is 0.5, and slope((0, 6), (3, 0)) is -2.
    """
    x1, y1 = p
    x2, y2 = q
    return (y2 - y1) / (x2 - x1)
```

```hint
for: straight-toolkit-slope
after: 3 runs
Try `print(slope((1, 2), (5, 4)))` on its own. What came back? Which two
differences does the formula divide?
```

Tracing the line backwards changes the sign of both differences. The
quotient is still $(-2)/(-4)=0.5$. The direction your pencil moves
depends on where you start. The slope belongs to the line.

## A wall has no slope

Looking at the hall from the side again, take two points on a vertical
wall, $(2, 0)$ and $(2, 5)$. Which part of the calculation will cause
trouble? Try the next cell with your completed `slope` function.

```python exec
id: straight-wall-1
print(slope((2, 0), (2, 5)))
```

With the formula in place, the *traceback*{.term} ends in
`ZeroDivisionError: division by zero`. The run is $2-2=0$. If you see
`None`, check whether the earlier cell still has `...` in place of a
return statement.

The *docstring*{.term} specifies points with different $x$ values. A
*vertical line* falls outside that promise. Its slope is undefined in
the *real numbers*{.term}. A horizontal line has zero
rise and a slope of zero.

## A line as a rule: y = mx + c

A third server is available for the app from [Drawing a
rule](tutorial:drawing-a-rule#straight-lines-and-where-two-meet).
Server C starts faster than B and slows down more gradually than A. Is
there a crowd size where C is the fastest of all three?

In this model, $x$ counts thousands of people using the app and $y$
measures response time in milliseconds (ms). A lower time means a
faster response. Server A follows $y = 2x + 8$. Each extra thousand
people adds 2 ms. The slope now has units, **milliseconds per thousand
people**. On the ramp, metres divided by metres gave a plain number.

We can write any non-vertical straight line as

$$y = mx + c$$

Here $m$ is the slope and $c$ is the *y-intercept*, the value of $y$
when $x=0$. Server A starts at 8 ms. Server B takes 20 ms throughout.
Server C starts at 15 ms and adds 1.2 ms per thousand people.

The plot includes a fourth line, `server_a_no_start`, so we can see
what removing A’s initial 8 ms would do. Only A, B and C are available
to choose. Try following the lowest of those three lines from left to
right.

```python exec
id: straight-rule-picture-1
def server_a(thousands):
    return 2 * thousands + 8

def server_a_no_start(thousands):
    return 2 * thousands

def server_c(thousands):
    return 1.2 * thousands + 15

def server_b(thousands):
    return 0 * thousands + 20

for rule in [server_a, server_a_no_start, server_c, server_b]:
    plot_rule(rule, 0, 10)
plt.legend()
```

The two versions of A stay 8 ms apart. They share a slope, while B has
a slope of zero.

You could check your choice at 5,000 and 7,000 people. To settle the
question about C for the whole graph, one useful place to look is where
A and B meet.

<details class="dl-answer"><summary>Could C ever be fastest?</summary>

At 6,000 people, A and B both take 20 ms. C takes 22.2 ms. To the left
of the crossing, A’s advantage over C grows as the crowd gets smaller.
To the right, B stays at 20 ms while C gets slower. C eventually beats
A, but by then B is faster than both.

</details>

For a different challenge, change just the starting time in `server_c`.
Which starting time would give a three-way tie at 6,000 people?

Given two points with different $x$ values, we can reconstruct the
line. First find $m$ with
`slope`. Then, since the first point $(x_1, y_1)$ is on the line,
$y_1 = m x_1 + c$, and moving $m x_1$ to the other side gives

$$c = y_1 - m x_1$$

That is your second tool. It returns the pair `(m, c)`.

```python exec
id: straight-toolkit-line
toolkit: yes
def line_through(p, q):
    """Return (m, c) for the line y = mx + c through the points p and q.

    p and q are (x, y) pairs with different x values.
    line_through((0, 8), (10, 28)) is (2.0, 8.0), server A's line.
    """
    ...
```

```python toolkit-reference
for: straight-toolkit-line
def line_through(p, q):
    """Return (m, c) for the line y = mx + c through the points p and q.

    p and q are (x, y) pairs with different x values.
    line_through((0, 8), (10, 28)) is (2.0, 8.0), server A's line.
    """
    m = slope(p, q)
    x1, y1 = p
    c = y1 - m * x1
    return (m, c)
```

The first row reconstructs server A’s rule from two response times. The
next uses two readings from the TMP36 temperature chip. Before
comparing the results, try to recover the slope and intercept from the
warm-up formula.

```inputs
for: straight-toolkit-line
line_through((0, 8), (10, 28))       # server A
line_through((0.5, 0), (0.75, 25))   # the TMP36 chip
line_through((1, 2), (5, 4))
line_through((0, 6), (3, 0))
line_through((-3, 7), (2, -1.5))
```

```solution
for: straight-toolkit-line
def line_through(p, q):
    """Return (m, c) for the line y = mx + c through the points p and q.

    p and q are (x, y) pairs with different x values.
    line_through((0, 8), (10, 28)) is (2.0, 8.0), server A's line.
    """
    m = slope(p, q)
    x1, y1 = p
    c = y1 - m * x1
    return (m, c)
```

Choose one of the last three rows and put both points back into your
rule. For example, a line through $(1, 2)$ and $(5, 4)$ needs to give
$2$ at $x=1$ and $4$ at $x=5$.

```hint
for: straight-toolkit-line
after: 3 runs
title: some steps
1. Find `m` with your toolkit's `slope(p, q)`.
2. Give the two values of `p` a name each: `x1, y1 = p`.
3. Work out `c = y1 - m * x1`, and give back `(m, c)`.

Why can we use either point to find $c$?
```

The line through $(1, 2)$ and $(5, 4)$ is $y = 0.5x + 1.5$, and two
readings were enough to find the chip's whole rule.

<aside class="dl-note" id="straight-note-bresenham">

**A line made of pixels.** Imagine drawing a line of slope $0.5$ on a
square grid of pixels. After two columns we need to move up one row.
Which pixel would you light in the column halfway between? A drawing
program needs a rule for choosing between the two equally close rows.

</aside>

## Every line at once: ax + by + c = 0

A wall gives a drawing program a different puzzle. At $x=2$, both
$(2, 0)$ and $(2, 5)$ belong to the wall. A rule for $y$ would have to give
two answers for the same input. Instead we can ask whether a point lies
on the line.

$$ax + by + c = 0$$

This is the *general form* of a line. At least one of $a$ and $b$ must
be non-zero. For the wall, $1x + 0y - 2 = 0$ accepts every point with
$x=2$. For server A, subtracting $y$ from both sides of $2x+8=y$ gives
$2x-y+8=0$.

The function below uses `close_enough` to allow for rounding. Can you
find a point that would give `True` for both equations? You could try
adding your point to the list.

```python exec
id: straight-general-1
def on_line(a, b, c, point):
    """Return True when point is on the line ax + by + c = 0."""
    x, y = point
    return close_enough(a * x + b * y + c, 0)

for point in [(2, 0), (2, 3.7), (0, 8)]:
    print(point, "wall:", on_line(1, 0, -2, point), " server A:", on_line(2, -1, 8, point))
```

Of the three points in the original cell, the first two lie on the wall
and the third lies on server A’s line. To satisfy both equations at
once, use the wall’s $x=2$ in $y=2x+8$. The two lines meet at $(2,12)$
on the grid.

When $b$ is non-zero, rearranging gives

$$y = -\frac{a}{b}x - \frac{c}{b}$$

So the slope is $-a/b$ and the intercept is $-c/b$. The letter $c$ can
be misleading here. Double every coefficient in $2x-y+8=0$ and we get
$4x-2y+16=0$. The constant has doubled to 16, yet the intercept is
still $-16/(-2)=8$.

```question
id: straight-general-2
type: multiple-choice
answer: 2

What is the slope of the line $2x + 4y - 8 = 0$?

- 2
  - 2 is the number with x before rearranging, and y has a 4 with it.
- −0.5
  - Rearranged, 4y = −2x + 8, so y = −0.5x + 2.
- 0.5
  - The size is the same, but moving 2x to the other side makes it negative.
- −8
  - −8 is the number on its own; it moves the line, and does not tilt it.
```

## Parallel and perpendicular

The two versions of server A are *parallel lines*{.term}. Their
*equations*{.term} have the same slope and different intercepts, so the
lines never meet. We saw what this means for solving equations in
[Several unknowns at
once](tutorial:several-unknowns-at-once#when-there-is-no-single-answer).
Two distinct vertical lines are parallel too.

How could we draw a square with every side tilted? We need a way to
turn a line through a right angle. Two lines meeting at a right angle
are *perpendicular*.

A step of 2 across and 1 up gives a slope of $1/2$. Turn the step a
quarter turn to the left. Now we go 1 back and 2 up, giving a slope of
$-2$.

For a non-zero slope $m$, a quarter turn gives $-1/m$. So when both
slopes are defined, we can test for a right angle on a square grid by
checking whether

$$m_1 \times m_2 = -1$$

The floor and the wall also meet at a right angle. We can recognise a
horizontal and vertical pair directly.

The cell draws $y = 0.5x + 1$ and $y = -2x + 6$ twice. On the left,
matplotlib chooses the scale of each axis. On the right,
`plt.axis("equal")` makes a unit across the same length as a unit up.
Before you run it, which picture do you think shows the right angle?

```python exec
id: straight-perpendicular-1
figure, (left, right) = plt.subplots(1, 2, figsize=(9, 4))
xs = [0, 4]
for axes in [left, right]:
    axes.plot(xs, [0.5 * 0 + 1, 0.5 * 4 + 1])
    axes.plot(xs, [-2 * 0 + 6, -2 * 4 + 6])
    axes.axhline(0, color="grey")
    axes.axvline(0, color="grey")
right.axis("equal")

print(0.5 * -2)
```

The cell prints `-1.0`. Both pictures use the same coordinates. The
left plot fits each axis separately into the available space, so a
square on the grid can look like a rectangle. The right plot keeps the
same scale in both directions.

### Your turn

On a square grid of dots one unit apart, a 5 by 5 square has area 25.
Can you draw another square of area 25 with a dot at every corner
and **no horizontal or vertical sides**?

<details class="dl-hint"><summary>A first side to try</summary>

Start at $(3,0)$ and draw a line to $(7,3)$. That’s 4 across and 3 up.
What happens if you turn the step a quarter turn to the left? You can
check the slopes of the two sides with `slope`.

</details>

<details class="dl-answer"><summary>One square and a way to check its area</summary>

Join $(3,0)$, $(7,3)$, $(4,7)$ and $(0,4)$ in order, then return to
$(3,0)$. The first two slopes are $3/4$ and $-4/3$. Their product is
$-1$. Each step is a quarter turn of the previous one, so the four
sides have equal length as well as meeting at right angles.

Draw a larger square around the tilted one, from 0 to 7 on each axis.
Four triangles fill the gaps at the corners. Each takes up half of a 3
by 4 rectangle, so the area left in the middle is

$$7^2 - 4 \times 6 = 25.$$

</details>

What other areas can you make by choosing a different first step? You
might try for an area of 13.

<details class="dl-why"><summary>Why this way?</summary>

Moving the ramp by 10 cm changed two numbers. The gradient changed
smoothly while the program’s limit jumped. On the server graph, the
response times changed smoothly too, even where we switched our choice
of server. In each case we had to decide what to compare before a slope
could help us.

</details>

## Four questions, looking back

| The question | On this page |
|---|---|
| What is named here? | A point gives a position. A slope describes a rate of change. |
| What is promised? | For two points with different $x$ values, `line_through` gives a rule that fits both. |
| What happens when? | The first matching branch sets the ramp limit. The comparison then uses the unrounded slope. |
| What does this space let us do? | On a grid we can test whether a point lies on a line, even when the line is vertical. |

## What we have now

| Term or tool | What it means |
|---|---|
| rise, run (going) | change in $y$ and change in $x$ |
| slope, gradient, $m$ | rise over run: $m = \frac{y_2 - y_1}{x_2 - x_1}$ |
| 1:12, "one in twelve" | a gradient as a ratio: 1 up for 12 along, a slope of $\frac{1}{12}$ |
| negative slope | a line that goes down from left to right |
| vertical line | a line straight up, like $x = 2$, with no slope |
| $y = mx + c$ | a line as a rule: slope $m$, crossing the $y$ axis at $c$ |
| y-intercept | where a line crosses the $y$ axis |
| $ax + by + c = 0$ | general form, with at least one of $a$ and $b$ non-zero |
| parallel lines | distinct lines with equal slopes, or two distinct vertical lines |
| perpendicular lines, $m_1 m_2 = -1$ | lines at a right angle. The product test needs two defined slopes |
| `slope(p, q)` | your toolkit tool: the slope of the line through two points |
| `line_through(p, q)` | your toolkit tool: the `(m, c)` of the line through two points |

On the practice page, two readings put a spacecraft at the same height
six minutes apart. How much of the flight could a slope of zero hide?

In [How far apart?](tutorial:how-far-apart) we’ll measure the distance
between two points.

## Where to read more

The dewlab page
[Straight lines: slope, and the line that breaks the formula](tutorial:slope-and-lines)
meets slope as a rate, and the one line $y = mx + c$ cannot write, from
another direction.

Stand-up Maths (2015). *NYC: The Linear Equation of Broadway.*
<https://www.youtube.com/watch?v=Quwvw0vYkRA>. Matt Parker walks along
Broadway in New York with graph paper, and finds the equation of the
street as a straight line. Eleven minutes.
