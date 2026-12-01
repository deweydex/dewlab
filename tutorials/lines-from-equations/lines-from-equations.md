---
title: "Lines from equations: painting y = ax + b"
year: "2026-2027"
version: 2026.12.01.1
---

# Lines from equations: painting y = ax + b

Our drawing toolkit already describes horizontal and vertical lines,
but what if we want to draw a line that slopes across the canvas?
The equation $y = 0.4x + 1$ gives us a relationship between the horizontal
and vertical coordinates of every point along one such line. The next
cell calculates the height for each integer $x$ from 0 to 7, then rounds
that height to identify a row of our canvas.

```python exec
id: points-on-a-line-1
for x in range(0, 8):
    y = 0.4 * x + 1
    print(x, y, round(y))
```

```predict
type: number

What will the last number on the last line be?
```

In the equation $y = ax + b$, the coefficient $a$ is the *slope*: the
change in $y$ for a unit increase in $x$. The constant $b$ gives the height
where the line crosses the vertical axis, at $x = 0$. A continuous line
contains infinitely many points, whereas our canvas contains only a
finite number of squares, so we need to decide which squares best
represent the line. Rounding is one possible approach, and we will
investigate where that approach needs some refinement.

## Where is (0, 0)?

On [A canvas of numbers](tutorial:a-canvas-of-numbers), we chose to
display row 0 at the bottom of the picture, making $(0, 0)$ the
bottom-left square. That choice allows us to use familiar graph
coordinates: $x$ identifies a column and $y$ identifies a row.
If we were displaying row 0 at the top instead, we would need to
convert the height into a row number.

Our new function, `paint_xy(canvas, x, y)`, will bring that coordinate
convention into the drawing toolkit. We would also like the function
to ignore points outside the picture, because a line might continue
well beyond the visible part of the canvas.

Why do we need to check negative coordinates? The next experiment uses
a list of letters to explore what Python does with a negative index.

```python exec
id: where-is-the-origin-1
letters = ["a", "b", "c"]
print(letters[-1])
```

```predict
type: text

What will the cell print?
```

A negative index counts backwards from the end of a list. Without
a boundary check, a point at height -1 would appear in the top row
of our picture, rather than disappearing below the bottom edge.
Our function should paint just the points whose integer coordinates
identify squares within a non-empty rectangular canvas.

```python exec
id: paint-xy
toolkit: yes
expect: (lambda c: (paint_xy(c, 0, 0), paint_xy(c, 9, 9), paint_xy(c, -1, 1), paint_xy(c, 1, -1), c[0][0] + c[2][0] == 1 and sum(map(sum, c)) == 1)[4])(make_canvas(3, 3))
def paint_xy(canvas, x, y):
    """Paint the square at the point (x, y), with (0, 0) in the bottom-left square. Do nothing when the point is off the canvas."""
    # Which row holds y? That depends on the origin you chose on the first page.
    # Which conditions must be true before the square is painted?
    # What does Python do with a row of -1, or a column of -1?
    ...
```

```python toolkit-reference
for: paint-xy
def paint_xy(canvas, x, y):
    """Paint the square at the point (x, y), with (0, 0) in the bottom-left square. Do nothing when the point is off the canvas."""
    # A row of -1 would quietly wrap to the last row, so test both ends.
    if 0 <= y < len(canvas) and 0 <= x < len(canvas[0]):
        paint_point(canvas, y, x)
```

```hint
after: 3 errors
On a canvas of 3 rows, which row holds the point where $y$ is 0, with
the origin you chose? Which conditions must be true before `paint_point`
is called?
```

```solution
def paint_xy(canvas, x, y):
    """Paint the square at the point (x, y), with (0, 0) in the bottom-left square. Do nothing when the point is off the canvas."""
    # A row of -1 would quietly wrap to the last row, so test both ends.
    if 0 <= y < len(canvas) and 0 <= x < len(canvas[0]):
        paint_point(canvas, y, x)
---
With our bottom origin, the row is simply $y$. The two comparisons
check both lower and upper bounds before calling `paint_point`. For a
canvas displayed with its origin at the top, we could instead calculate
`row = len(canvas) - 1 - y` and check that row number.
```

We could investigate all four boundaries on a small rectangular
canvas. Which points should leave the canvas unchanged, and which
should add exactly one layer of ink?

## A line from a and b

Now that we can paint a point using graph coordinates, we can
use the calculations at the top of the page to develop
`paint_line(canvas, a, b, start_x, end_x)`. Initially, we will
consider lines with a gentle slope, taking one step in $x$ at a
time between the two supplied endpoints, including both ends.

```python exec
id: a-line-from-a-and-b-1
toolkit: yes
expect: (lambda c: (paint_line(c, 1, 0, 0, 11), sum(map(sum, c)) == 12 and c[0][0] == 1 and c[11][11] == 1)[1])(make_canvas(12, 12))
def paint_line(canvas, a, b, start_x, end_x):
    """Paint the line y = a * x + b for every whole x from start_x to end_x."""
    # What is y for one x? How do you turn it into a whole number?
    # Which earlier function paints a point at (x, y)?
    # Does your function work for a steep line, such as a = 3? What do you see?
    ...
```

```python toolkit-reference
for: a-line-from-a-and-b-1
def paint_line(canvas, a, b, start_x, end_x):
    """Paint the line y = a * x + b for every whole x from start_x to end_x."""
    if abs(a) <= 1:
        for x in range(start_x, end_x + 1):
            paint_xy(canvas, x, round(a * x + b))
    else:
        # A steep line climbs more than one row per column, so stepping through x
        # leaves gaps. Step through y instead, and find x for each row.
        first_y = round(a * start_x + b)
        last_y = round(a * end_x + b)
        for y in range(min(first_y, last_y), max(first_y, last_y) + 1):
            paint_xy(canvas, round((y - b) / a), y)
```

```hint
after: 3 errors
For $x = 0$ on the line $y = 0.4x + 1$, what is $y$? What does the
cell at the top of the page print for it? Which function paints that
square?
```

```solution
def paint_line(canvas, a, b, start_x, end_x):
    """Paint the line y = a * x + b for every whole x from start_x to end_x."""
    for x in range(start_x, end_x + 1):
        paint_xy(canvas, x, round(a * x + b))
---
This first implementation samples the equation at each integer $x$,
rounding the resulting $y$ before painting. For gentle slopes this gives
us a continuous-looking line; the steep-line investigation below explores
when we need to sample in a different direction.
```

We have enough information to reproduce the following picture.
Three straight lines intersect on a canvas of 255 by 255 squares,
and the numbers along the axes give us clues about their equations.
Could we determine the slope and intercept of each line by choosing
two points on it? Before displaying the result, we can record a
prediction about which two lines meet nearest the bottom-left corner.

![A white 255 by 255 grid with three long lines of black squares: one rising steeply from the bottom-left corner, one rising gently from the left edge, and one falling gently from the upper left.](three-lines.png)

```python exec
id: a-line-from-a-and-b-2
# Your three lines
```

```hint
Read three points off each line, using the numbers along the edge. How
much does $y$ rise when $x$ goes up by 100? That is $100a$, and it gives
you $a$.
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(255, 255)
paint_line(canvas, 1, 0, 0, 254)
paint_line(canvas, 0.4, 30, 0, 254)
paint_line(canvas, -0.4, 220, 0, 254)
show_picture(canvas)
---
The lines $y = x$ and $y = 0.4x + 30$ intersect where their $y$ values
agree: $x = 0.4x + 30$, so $x = 50$. The equation also gives $y = 50$,
which is the crossing nearest the bottom-left corner.
```

Our choice of rounding also affects the shape of the resulting
line. Python rounds an exact halfway value towards the even
integer: `round(2.5)` is 2, whereas `round(3.5)` is 4.
The three equations in the example do not produce halfway heights
when evaluated at integer horizontal coordinates. We could
instead investigate $y = 0.5x + 20$, examining the pattern of
steps and comparing the displayed squares with the calculated heights.

## A steep line

A slope of 3 means that the line rises three rows for every
column it moves to the right. Our original approach visits just
one square per column, so we might expect quite a different
picture from the one below, in which neighbouring squares touch.

![A white 255 by 255 grid with one steep line of black squares that touch each other, rising from near the bottom-left corner.](a-steep-line.png)

```python exec
id: a-steep-line-1
# Your steep line
```

```predict
type: choice

If your `paint_line` steps through $x$ only, how will its squares look?

- Joined, with no gaps
  - A line is made of squares that touch.
- In separate dots
  - Each whole $x$ gives one square, and the line climbs three rows for each.
```

What happened when you tried the steep line? We can adapt our
algorithm by rearranging the equation to find $x$ in terms of
$y$, then choosing a square in every successive row rather than
every successive column. This would give us a new question about
the slope: when would that direction of sampling be preferable?

The function's own cell above provides a place to develop the
second approach, while the steep-line cell lets us investigate
the result.

```hint
for: a-steep-line-1
after: 2 unchanged runs
title: a way to start
There are only as many squares as there are whole values of $x$. For a
steep line, can you step through $y$ instead? The rule rearranged is
$x = (y - b) / a$. Which of the first and last $y$ is smaller when $a$
is negative?
```

```solution
needs: setup/painting/toolkit.py
for: a-steep-line-1
canvas = make_canvas(255, 255)
paint_line(canvas, 3, -2, 1, 80)
show_picture(canvas)
---
The toolkit version of `paint_line` samples successive rows rather than
columns for steep slopes. Taking the minimum and maximum of the two
endpoint heights means that the same approach works for negative slopes.
```

A line with a negative slope offers another useful test, because
the height decreases as $x$ increases. We could also draw a line
that crosses the bottom edge of the canvas and see how our
earlier boundary check works as part of this larger calculation.

## Your turn: a cube on a table

Perspective drawing uses geometry to give a flat picture a sense
of depth. In the cube below, the three edges that appear to run
away from us are directed towards a common *vanishing point*.
Their visible portions stop at the back of the cube, but we can
use the position of that point, $(80, 88)$, to find their equations.

![A cube on a table drawn in perspective. The cube has a grey front face, a white top and a darker side, and casts a grey shadow on the table top.](a-cube-on-a-table.png)

The canvas is 120 by 120. The front face can be described using
rectangles and horizontal and vertical lines, while the sloping
edges give us an opportunity to use `paint_line()`. We also
have some decisions about the drawing itself: which edges are
visible, how much ink should each face receive, and where might
a shadow fall?

```python exec
id: your-turn-1
# Your cube on a table
```

```hint
Start with the front face of the cube, which is a square with a flat
edge on every side. Then the three edges that run back are lines that
pass through $(80, 88)$. If one end is at $(60, 58)$, which $a$ and $b$
make $y = ax + b$ go through both points?
```

```hint
after: 2 unchanged runs
title: a way to start
The front face is a rectangle from $(30, 28)$ to $(60, 58)$. The edge
from $(60, 58)$ to the vanishing point has the slope
$(88 - 58) / (80 - 60)$. Which line of $y = ax + b$ is that? The cube
stops before the vanishing point, so paint only a few squares of it.
```

```solution
needs: setup/painting/toolkit.py
# Edges hold 3 ink (black), the front face 1, the shaded side 2 and the shadow 1.
canvas = make_canvas(120, 120)

for row in range(28, 41):                    # the shadow on the table
    left = round(60 + (row - 28) / 3)
    paint_horizontal(canvas, row, left, left + 16)
paint_rectangle(canvas, 28, 30, 58, 60)      # the front face
for x in range(60, 65):                      # the shaded side, one column at a time
    for layer in range(2):
        paint_vertical(canvas, x, round(3 * x - 152), round(1.5 * x - 32))

for layer in range(3):
    paint_horizontal(canvas, 14, 6, 100)     # the table: front edge and back edge
    paint_horizontal(canvas, 51, 65, 90)     # the cube hides the rest of the back edge
    paint_line(canvas, 1, 8, 6, 29)          # its two sides run towards the vanishing point
    paint_line(canvas, -3.7, 384, 90, 100)   # the cube hides the left side from x = 30
    paint_horizontal(canvas, 6, 6, 100)      # the table's edge, and its legs
    paint_vertical(canvas, 6, 6, 14)
    paint_vertical(canvas, 100, 6, 14)
    paint_rectangle(canvas, 0, 8, 5, 10)
    paint_rectangle(canvas, 0, 96, 5, 98)
    paint_horizontal(canvas, 28, 30, 60)     # the front face of the cube
    paint_horizontal(canvas, 58, 30, 60)
    paint_vertical(canvas, 30, 28, 58)
    paint_vertical(canvas, 60, 28, 58)
    paint_horizontal(canvas, 64, 40, 64)     # the back edges, seen above and beside it
    paint_vertical(canvas, 64, 40, 64)
    paint_line(canvas, 0.6, 40, 30, 40)      # three edges that run back to the vanishing point
    paint_line(canvas, 1.5, -32, 60, 64)
    paint_line(canvas, 3, -152, 60, 64)
show_picture(canvas, darkest=3)
---
The three receding edges have slopes 0.6, 1.5 and 3. Substituting
$x = 80$ into their equations gives $y = 88$ in each case, so their
extensions meet at the chosen vanishing point. Each edge receives three
layers of ink, while parts of the table stop where the cube obscures them.
```

## Looking back

We have developed a way of translating a continuous mathematical
relationship into a discrete arrangement of squares. Our experiments
with steep lines revealed why the direction in which we sample the
equation matters: choosing the axis along which the line travels
further allows us to represent the line without leaving gaps.

As another investigation, we could draw the diagonals of a square
canvas and develop them into a star shape, with several lines
meeting at a common centre. Which equations would pass through
that point? How would we choose their endpoints?

```python challenge
# The two diagonals of a 255 by 255 canvas, and then more lines through its centre.
canvas = make_canvas(255, 255)
```

[Segments and starbursts](tutorial:segments-and-starbursts)
will develop a drawing operation that takes two points directly,
so we can describe the geometry of a picture without calculating
every slope and intercept ourselves.

## Where to read more

Wikipedia. *Bresenham's line algorithm.*
<https://en.wikipedia.org/wiki/Bresenham%27s_line_algorithm>. An algorithm
for choosing the pixels along a straight line using integer arithmetic,
addressing the same representation problem we encountered here.

Grant Sanderson (3Blue1Brown) (2016). *Essence of Linear Algebra,
Chapter 1: Vectors, What Even Are They?*
<https://www.youtube.com/watch?v=fNk_zzaMoSs>. A visual exploration
of coordinates and vectors, ideas we will develop in the matrices series.
