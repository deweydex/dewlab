---
title: "A rule for every square: patterns and spirals"
year: "2026-2027"
version: 2026.12.01.1
---

# A rule for every square: patterns and spirals

We have been making pictures by choosing the shapes we want
to paint and then identifying the squares along those shapes.
What if we approached the problem from the other direction?
Given the position of a square, we could calculate how much
ink belongs there, without tracing a line or filling a region.

![A black and white spiral with arms that stay the same width.](a-spiral.png)

![A checkerboard of black and white squares, each 8 squares wide.](a-checkerboard.png)

![Black and white rings around the centre, each 6 squares wide.](rings.png)

Each of these pictures can be described by a function that
takes two coordinates, $x$ and $y$, and returns an amount
of ink. We will call such a function a *rule*. Because Python
allows us to pass a function as an argument to another function,
we can develop one drawing operation that works with many
different rules. The mathematics of the pattern can then change
while the code that visits the canvas remains the same.

## Two operators for patterns

In the programming tutorials, we used floor division (`//`)
to count complete groups and remainder (`%`) to describe
values that repeat in a cycle. Together, they give us a useful
way of describing patterns on a canvas.

The next cell displays several calculations for a collection
of horizontal coordinates. Before running the example, we
can consider what happens when $x$ crosses a multiple of eight.

```python exec
id: two-operators-1
for x in [0, 3, 7, 8, 15, 16, 24]:
    print(x, x // 8, x % 2, (x // 8) % 2)
```

```predict
type: number

What is the last number the cell prints? It is `(x // 8) % 2` for x =
24.
```

For the non-negative coordinates of our canvas, `x // 8`
identifies the block of eight columns to which a square
belongs. Every value from 0 to 7 belongs to block 0,
whereas the values from 8 to 15 belong to block 1.
Applying `% 2` to those block numbers gives us alternating
amounts of ink: 0, 1, 0, 1 and so on.

## Painting from a rule

Rather than writing a new loop for every picture, we can
describe the process of visiting every square in
`paint_where(canvas, rule)`. At each position, the function
will call `rule(x, y)` and add the returned amount to the
square's existing value. Our convention remains the same as
in `paint_xy()`: $x$ is the column and $y$ is the row.

The test uses `lambda x, y: x`, an expression that creates
a function taking two arguments and returning the first.
We could express the same rule with a named function whose
body is simply `return x`. On a rectangular canvas, the
result should let us distinguish the horizontal coordinate
from the vertical one.

```python exec
id: paint-where-1
toolkit: yes
expect: (lambda c: (paint_where(c, lambda x, y: x), c[0] == [0, 1, 2] and c[1] == [0, 1, 2])[1])(make_canvas(2, 3))
def paint_where(canvas, rule):
    """Add to every square the ink that rule(x, y) gives for it, where x is the column and y is the row."""
    # Inputs: what type is rule? What does it take, and what does it give back?
    # In words: ask the rule how much ink every square gets, and add that ink to the square.
    # Which of x and y is the column, and which is the row?
    ...
```

```python toolkit-reference
for: paint-where-1
def paint_where(canvas, rule):
    for row in range(len(canvas)):
        for column in range(len(canvas[0])):
            ink = rule(column, row)      # x is the column and y is the row
            canvas[row][column] = canvas[row][column] + ink
```

```hint
after: 3 errors
Try the rule `lambda x, y: x` on a canvas of 2 rows and 3 columns. Each
row should read 0, 1, 2. If your rows read 0, 0, 0 and 1, 1, 1, which of
the two names did you give the column?
```

```solution
def paint_where(canvas, rule):
    for row in range(len(canvas)):
        for column in range(len(canvas[0])):
            ink = rule(column, row)      # x is the column and y is the row
            canvas[row][column] = canvas[row][column] + ink
---
The nested loops visit each square once, supplying its column and row
as the horizontal and vertical coordinates of the rule. Since the
returned amount is added to the existing value, we can also apply a
rule to a picture that has already been painted.
```

How could we check that the operation adds ink rather than
replaces it? Applying the same rule twice to a blank canvas
gives us one way of investigating that property.

## Rules for pictures

All four pictures in this section use a canvas of 64 by 64.
We can begin with a rule for vertical stripes, then develop
variations that depend on both coordinates. The cells provide
space to define a rule, apply it using `paint_where()` and
display the resulting picture.

![Vertical black and white stripes, each 8 squares wide.](stripes.png)

```python exec
id: rule-stripes
# Your rule for stripes
```

```solution
needs: setup/painting/toolkit.py
def stripes(x, y):
    return (x // 8) % 2


canvas = make_canvas(64, 64)
paint_where(canvas, stripes)
show_picture(canvas)
---
Floor division by 8 groups the columns into blocks of eight. Taking
the remainder modulo 2 then assigns alternating blocks the values
0 and 1, giving us the white and black stripes.
```

For a checkerboard, we need the pattern to change when we
cross a boundary in either direction. We could think of
each eight-by-eight block as having its own row and column
number. What property of those two numbers would give
neighbouring blocks different shades?

![A checkerboard of black and white squares, each 8 squares wide.](a-checkerboard.png)

```python exec
id: rule-checker
# Your rule for a checkerboard
```

```solution
needs: setup/painting/toolkit.py
def checkerboard(x, y):
    return (x // 8 + y // 8) % 2


canvas = make_canvas(64, 64)
paint_where(canvas, checkerboard)
show_picture(canvas)
---
Adding the horizontal and vertical block numbers gives a value whose
parity changes whenever we move to a neighbouring block. The remainder
modulo 2 produces the alternating shades in both directions.
```

The next pattern also consists of alternating bands, though
their positions depend on the distance from a central point
rather than the horizontal coordinate alone. If the centre
is $(32,32)$, Pythagoras gives the distance from any point
$(x,y)$ as

$$d = \sqrt{(x-32)^2+(y-32)^2}.$$

Could we use that distance in place of the column number
in our stripe rule?

![Black and white rings around the centre, each 6 squares wide.](rings.png)

```python exec
id: rule-rings
# Your rule for rings
```

```solution
needs: setup/painting/toolkit.py
def rings(x, y):
    distance = math.sqrt((x - 32) ** 2 + (y - 32) ** 2)
    return int(distance) // 6 % 2


canvas = make_canvas(64, 64)
paint_where(canvas, rings)
show_picture(canvas)
---
Pythagoras gives the distance from the centre. We can group those
distances into bands of width six and alternate their shades in the
same way that we alternated the shades of the vertical stripes.
```

We can also use distance to define a filled circle, or
*disc*, by assigning ink to the squares whose positions
lie within a chosen radius of the centre. For a radius of
24, which squares along the horizontal line through the
centre would belong to the disc?

![A solid black disc in the middle of a white canvas.](a-disc.png)

```python exec
id: rule-disc
# Your rule for a disc
```

```solution
needs: setup/painting/toolkit.py
def disc(x, y):
    if (x - 32) ** 2 + (y - 32) ** 2 <= 24 ** 2:
        return 1
    return 0


canvas = make_canvas(64, 64)
paint_where(canvas, disc)
show_picture(canvas)
---
A point belongs to the disc when its distance from the centre is at
most 24. Since both distances are non-negative, comparing their squares
is equivalent to comparing the distances themselves and avoids having
to calculate a square root.
```

These rules return either zero or one, but the drawing
operation does not require us to use just two shades.
A rule that returns an increasing amount of ink as we
approach the centre could produce a shaded disc, for example.
What mathematical expression might give us that effect?

## A spiral

A ring pattern depends only on the distance from a central
point. To transform the rings into a spiral, we can allow
the position of each band to change as we turn around the
centre.

Python's `math.atan2(dy, dx)` gives the angle of a direction
from the positive horizontal axis, using radians between
$-\pi$ and $\pi$. By dividing by $2\pi$, we can express
that angle as a fraction of a full turn. If the radius
increases by twelve units with every turn, we can subtract
twelve times that fraction before applying our repeating
band rule.

The following picture has its centre at $(50,50)$. Can we
develop a rule that produces the repeating spiral bands?
Once we have a working version, we might change the gap
between the bands or reverse the direction of the spiral.

![A black and white spiral on a 101 by 101 grid. The arms stay the same width, and the gap between them is 12 squares.](a-spiral.png)

```python exec
id: rule-spiral
# Your spiral
```

```solution
needs: setup/painting/toolkit.py
def spiral(x, y):
    dx = x - 50
    dy = y - 50
    radius = math.sqrt(dx * dx + dy * dy)
    turns = math.atan2(dy, dx) / (2 * math.pi)     # the angle, as a fraction of a full turn
    if (radius - 12 * turns) % 12 < 5:             # the radius grows by 12 every turn
        return 1
    return 0


canvas = make_canvas(101, 101)
paint_where(canvas, spiral)
show_picture(canvas)
---
Dividing the angle by $2\pi$ expresses it as a fraction of a turn.
Subtracting twelve times that fraction from the radius shifts the
radial pattern according to the angle. The remainder selects a band
five units wide in the radial direction, repeating every twelve units.
A jump of one full turn changes the expression by twelve, which leaves
the remainder unchanged.
```

## Looking back

What difference did it make to separate the calculation of
ink at a single position from the operation that visits
every square? We can now investigate a rule at a few chosen
coordinates before drawing the entire picture, and we can
combine patterns without changing the traversal of the canvas.

Our next challenge is to make a plaid from two sets of
stripes, with more ink where the horizontal and vertical
stripes overlap. Could we describe each set of stripes
using a separate rule and then combine their results?
The earlier experiments with overlapping shapes offer a
way to predict the shades we should see.

```python challenge
# A plaid from a rule. Your toolkit has paint_where and show_picture.
canvas = make_canvas(80, 80)
```

## Where to read more

Wikipedia. *Sierpinski triangle.*
<https://en.wikipedia.org/wiki/Sierpi%C5%84ski_triangle>.
A geometric pattern that can be investigated using a bitwise
AND operation (`&`) on the coordinates of a square.
