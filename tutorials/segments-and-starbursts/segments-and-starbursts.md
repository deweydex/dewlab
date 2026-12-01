---
title: "Segments and starbursts: painting between two points"
year: "2026-2027"
version: 2026.12.01.1
---

# Segments and starbursts: painting between two points

In [Lines from equations](tutorial:lines-from-equations), we
developed a function that paints a line from its slope and
intercept. When designing a picture, though, we often know
the points we would like to join before we know the equation
of the line. The corners of a house or the points along the
edge of a starburst, for instance, give us enough geometric
information to describe the following pictures.

![A white 100 by 100 grid with a thin outline of a house: a square with a pointed roof and two diagonal braces that cross.](a-house-of-segments.png)

![A white 101 by 101 grid with straight rays from the centre to evenly spaced points all round the edge. The rays are black where they crowd the centre.](a-starburst.png)

If we can express the relationship between two points and
the equation of their line, we can make that calculation
part of our toolkit. A second function will then use the
same operation repeatedly to draw rays around the canvas.

## A segment between two points

A *line segment* is the portion of a straight line between
two endpoints. Given $(x_1,y_1)$ and $(x_2,y_2)$, we can
find the slope by dividing the change in height by the
change in horizontal position:

$$a = \frac{y_2-y_1}{x_2-x_1}.$$

Since the first point lies on the line, its coordinates
satisfy $y_1 = ax_1+b$. Rearranging that equation gives
$b=y_1-ax_1$, so we have both of the coefficients needed
by `paint_line()`.

There is one situation in which this calculation cannot
give us a slope: a vertical segment, whose endpoints
have the same horizontal coordinate. How might we handle
that case using our earlier drawing functions?

Our goal is for `paint_segment()` to paint the portion
of the line between two integer-coordinate points, including
both endpoints, regardless of the order in which the caller
supplies them.

```python exec
id: a-segment-1
toolkit: yes
expect: (lambda c: (paint_segment(c, 0, 0, 3, 3), paint_segment(c, 5, 1, 5, 4), sum(map(sum, c)) == 8 and c[2][2] == 1)[2])(make_canvas(6, 6)) and (lambda c: (paint_segment(c, 3, 3, 0, 0), sum(map(sum, c)) == 4)[1])(make_canvas(6, 6))
def paint_segment(canvas, x1, y1, x2, y2):
    """Paint the straight line that joins the points (x1, y1) and (x2, y2), both ends included."""
    # Which numbers does paint_line need? How do you find them from two points?
    # paint_line needs its start and its end in order. What if x1 is bigger than x2?
    # What is the slope when x1 and x2 are the same? What can you do instead?
    ...
```

```python toolkit-reference
for: a-segment-1
def paint_segment(canvas, x1, y1, x2, y2):
    """Paint the straight line that joins the points (x1, y1) and (x2, y2), both ends included."""
    if x1 == x2:
        # A vertical line has no slope, so walk up it one square at a time.
        for y in range(min(y1, y2), max(y1, y2) + 1):
            paint_xy(canvas, x1, y)
    else:
        a = (y2 - y1) / (x2 - x1)
        b = y1 - a * x1
        paint_line(canvas, a, b, min(x1, x2), max(x1, x2))
```

```hint
after: 3 errors
Try one segment on a small canvas, such as from (0, 0) to (3, 3), and
print the canvas. Which squares did it paint, and which should it have?
```

```hint
after: 6 errors
title: some steps
1. Find the slope: `a = (y2 - y1) / (x2 - x1)`.
2. Find where the line crosses the $y$ axis: `b = y1 - a * x1`.
3. Call `paint_line` with `min(x1, x2)` and `max(x1, x2)` so the start is
   never past the end.
4. A vertical segment has `x1 == x2`, so step 1 divides by zero. Give it
   its own branch, and walk up with `paint_xy`.
```

```solution
def paint_segment(canvas, x1, y1, x2, y2):
    """Paint the straight line that joins the points (x1, y1) and (x2, y2), both ends included."""
    if x1 == x2:
        # A vertical line has no slope, so walk up it one square at a time.
        for y in range(min(y1, y2), max(y1, y2) + 1):
            paint_xy(canvas, x1, y)
    else:
        a = (y2 - y1) / (x2 - x1)
        b = y1 - a * x1
        paint_line(canvas, a, b, min(x1, x2), max(x1, x2))
---
When the two points share an $x$ coordinate, the denominator in the
slope calculation is zero, so the vertical segment needs its own
branch. For other segments, `min` and `max` arrange the horizontal
coordinates in increasing order. Both approaches use the same coordinate
convention through `paint_xy`, and reversing the two endpoints leaves
the picture unchanged.
```

We can now use a series of points to describe the outline
of a house, including its roof and diagonal braces. Before
working with the cell below, you might sketch a design on
paper and decide which pairs of coordinates to join.
What would make your own house recognisable?

![A white 100 by 100 grid with a thin outline of a house: a square with a pointed roof and two diagonal braces that cross.](a-house-of-segments.png)

```python exec
id: a-segment-2
# Your house
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(100, 100)
paint_segment(canvas, 20, 10, 80, 10)     # the floor
paint_segment(canvas, 80, 10, 80, 60)     # the right wall
paint_segment(canvas, 80, 60, 20, 60)     # the ceiling
paint_segment(canvas, 20, 60, 20, 10)     # the left wall
paint_segment(canvas, 20, 60, 50, 90)     # the roof
paint_segment(canvas, 50, 90, 80, 60)
paint_segment(canvas, 20, 10, 80, 60)     # two braces
paint_segment(canvas, 20, 60, 80, 10)
show_picture(canvas, darkest=2)
---
Each segment includes both endpoints, so corners where two or more
segments meet receive several layers of ink. The braces also intersect:
with `darkest=2`, their crossing appears black while the squares on
individual lines are grey.
```

Reversing the endpoints of a segment should leave the
resulting canvas unchanged. A vertical segment, a horizontal
one and a segment whose endpoints coincide give us three
different situations in which to investigate that property.
The last case should paint just one square.

## A starburst

Instead of choosing every pair of endpoints ourselves,
we can use a rule to generate them. A starburst offers
an interesting example: all the rays begin at one point
and extend to regularly spaced positions along the edges
of a picture.

On a canvas with `rows` rows and `columns` columns, a
point along the bottom edge has coordinates $(x,0)$,
whereas a point along the top edge has coordinates
$(x,\text{rows}-1)$. The left and right edges offer
a similar relationship. A range with a positive integer
step allows us to choose the positions along each edge.

Our function `paint_starburst(canvas, x, y, spacing)`
should draw a segment from the supplied centre to every
position selected by that spacing, beginning at coordinate
zero on each edge. If two edges select the same corner,
our current rule paints that ray twice. This gives us
something to investigate when we count the layers at
the centre.

```python exec
id: a-starburst-1
toolkit: yes
expect: (lambda c: (paint_starburst(c, 2, 2, 2), c[2][2] == 12 and c[0][0] >= 1 and c[4][4] >= 1)[1])(make_canvas(5, 5))
def paint_starburst(canvas, x, y, spacing):
    """Paint a ray from the point (x, y) to every spacing-th square along each of the four edges of the canvas."""
    # Which function paints a ray between two points?
    # Along the bottom row the end of each ray is (column, 0). What is it along the top row?
    # Along the left column and the right column?
    # What is the last index of a row, and of a column?
    ...
```

```python toolkit-reference
for: a-starburst-1
def paint_starburst(canvas, x, y, spacing):
    """Paint a ray from the point (x, y) to every spacing-th square along each of the four edges of the canvas."""
    rows = len(canvas)
    columns = len(canvas[0])
    for column in range(0, columns, spacing):
        paint_segment(canvas, x, y, column, 0)
        paint_segment(canvas, x, y, column, rows - 1)
    for row in range(0, rows, spacing):
        paint_segment(canvas, x, y, 0, row)
        paint_segment(canvas, x, y, columns - 1, row)
```

```hint
after: 3 errors
The last column has the index `len(canvas[0]) - 1`, not
`len(canvas[0])`. Which rays does your function paint on a canvas of 5 by
5 with a spacing of 2? Print the canvas and look for a ray that is
missing.
```

```solution
def paint_starburst(canvas, x, y, spacing):
    """Paint a ray from the point (x, y) to every spacing-th square along each of the four edges of the canvas."""
    rows = len(canvas)
    columns = len(canvas[0])
    for column in range(0, columns, spacing):
        paint_segment(canvas, x, y, column, 0)
        paint_segment(canvas, x, y, column, rows - 1)
    for row in range(0, rows, spacing):
        paint_segment(canvas, x, y, 0, row)
        paint_segment(canvas, x, y, columns - 1, row)
---
The first loop visits columns, painting rays to the bottom and top
edges; the second visits rows, painting rays to the left and right
edges. Every ray passes through $(x, y)$, including the rays that share
an endpoint at a corner. Their ink accumulates at the centre.
```

Here is one possible starburst, on a canvas with an odd
number of rows and columns. How would we choose the
centre and the spacing to reproduce the pattern?

![A white 101 by 101 grid with straight rays from the centre to evenly spaced points all round the edge. The rays are black where they crowd the centre.](a-starburst.png)

```python exec
id: a-starburst-2
# Your starburst
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(101, 101)
paint_starburst(canvas, 50, 50, 10)
show_picture(canvas, darkest=4)
---
Every ray passes through the centre, where the accumulated ink is much
greater than on an individual ray. Choosing `darkest=4` makes several
layers of ink distinguishable while rendering the busiest areas black.
```

Because all the rays contribute ink to the central square,
we can predict its value by counting the number of segments
we have drawn. For a canvas of five by five and a spacing
of two, for example, each of the four edges contributes
three rays. What would change if we used a six-by-nine
canvas and placed the centre near one corner? Could we
develop a variation that visits every selected corner
only once?

## Play with fades and rays

The toolkit we have developed offers several ways to describe
a picture. Rather than introducing another function here,
we can investigate how combinations of the existing functions
produce different patterns. The following three pictures
suggest some possibilities for experiments of your own.

Earlier, we painted a rectangle whose shade changed as
we moved upwards. Could we produce the following gradient
instead, where the amount of ink changes with the column
but remains constant from one row to the next?

![A wide block that is black on its left and fades to white on its right.](fade-left-to-right.png)

```python exec
id: play-with-fades-1
# A block that fades from left to right
```

```solution
needs: setup/painting/toolkit.py
# A block that fades from left to right: each row is a fade.
canvas = make_canvas(30, 120)
for row in range(30):
    paint_fade(canvas, row, 0, 100)
show_picture(canvas, darkest=100)
---
Each row receives the same horizontal fade. Repeating that operation
for all thirty rows produces the block, without needing a separate
function for its interior.
```

A *ridge* is another variation on the gradient. Here the
shade becomes darker towards the centre of the picture
and lighter as we move away from that centre in either
vertical direction. We could think of the image as two
gradients joined together, or explore a single expression
that calculates the ink from the distance to the middle.

![A tall block that is white at the top and bottom and darkest in the middle row.](a-ridge.png)

```python exec
id: play-with-fades-2
# A ridge
```

```solution
needs: setup/painting/toolkit.py
# A ridge: the ink rises to the middle row and falls away again.
canvas = make_canvas(100, 60)
paint_gradient(canvas, 0, 0, 49, 59)             # rows 0 to 49 get 1 to 50 ink
for row in range(50, 100):                       # a second block that fades the other way
    for column in range(60):
        canvas[row][column] = canvas[row][column] + (100 - row)
show_picture(canvas, darkest=50)
---
The first gradient increases the ink from 1 to 50 over rows 0 to 49.
The second half begins at 50 and decreases towards 1. Together they
form a ridge with two equally dark middle rows.
```

For a sunrise scene, we can combine the gradual changes
of a sky with the straight rays of a starburst. Before
constructing the image, consider how the ink from the two
patterns will interact: can we predict whether the order
of the drawing operations makes a difference?

![A sky that is black at the top and pale near the bottom, with grey rays fanning out from a point on the bottom edge.](a-sunrise.png)

```python exec
id: play-with-fades-3
# A sunrise
```

```solution
needs: setup/painting/toolkit.py
# A sunrise: a sky that is dark at the top, with rays from a sun on the horizon.
canvas = make_canvas(101, 101)
paint_gradient(canvas, 0, 0, 100, 100)
for layer in range(12):
    paint_starburst(canvas, 50, 0, 10)
show_picture(canvas, darkest=100)
---
Both painting operations add ink to the existing values. Consequently,
reversing their order leaves the canvas unchanged. Giving the rays
several layers allows them to remain visible against the gradient.
```

The display scale gives us another way to explore each
picture without changing its numbers. If the darkest
square contains 100 layers of ink, what differences would
we see between display scales of 20, 100 and 200?

## Looking back

Our drawing operations have developed into a collection
of related tools. A starburst uses segments, a nonvertical
segment uses a line, and both kinds of segment ultimately
paint individual points through `paint_xy()`. That
relationship matters when we want to change a coordinate
convention: one function can translate graph coordinates
for all the operations built on top of it. The earlier
functions that work directly with row and column indexes
would still use those indexes.

What picture would you like to construct using at least
three different operations from the toolkit? Perhaps a
landscape, an abstract pattern or a building with a
geometric design on its wall. The calculations we need
to repeat may suggest another useful function to add to
our collection.

```python challenge
# A picture of your own. Your toolkit has make_canvas, paint_point,
# paint_horizontal, paint_vertical, paint_rectangle, paint_square,
# paint_grid, paint_fade, paint_gradient, paint_xy, paint_line,
# paint_segment, paint_starburst and show_picture.
canvas = make_canvas(100, 100)
```

The next series, beginning with
[Strings and polygons](tutorial:strings-and-polygons),
will explore how mathematical rules can describe more
elaborate arrangements of lines and points.

## Where to read more

Wikipedia. *Line drawing algorithm.*
<https://en.wikipedia.org/wiki/Line_drawing_algorithm>. A look at
how computers choose pixels to represent the line between two
points, including algorithms that handle vertical and steep lines.
