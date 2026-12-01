---
title: "Strings and polygons: curves from straight lines"
year: "2026-2027"
version: 2026.12.01.1
---

# Strings and polygons: curves from straight lines

Can we draw a curve using only straight lines? Imagine stretching
threads between two straight arms that meet at a corner. As we move
the ends of the threads along the arms, the region outlined by the
threads begins to take on a curved shape, even though each individual
thread remains straight.

![Four curves made only of straight lines. Each curve bows towards the middle of the canvas.](four-curves.png)

![Four outlines on a white canvas: a triangle, a hexagon, a twelve-sided polygon and a pentagon.](four-polygons.png)

![Two stars side by side, a five-pointed star and a seven-pointed star, drawn in thin lines.](two-stars.png)

All three pictures can be made with the segment function from
[Segments and starbursts](tutorial:segments-and-starbursts).
What differs between them is the rule we use to choose the endpoints
of each segment. In this tutorial, we will develop those rules into
functions for drawing fans of threads, regular polygons and stars,
using a little geometry to describe quite elaborate patterns.

## String art

Imagine the two arms of a fan divided into five equal intervals.
The first thread joins the outer end of one arm to the corner.
For the next thread, we move one end towards the corner and the
other away from it, by one interval along each arm. The final
thread coincides with the second arm.

If $P$ and $Q$ represent positions, a point a fraction $t$ of the
way from $P$ to $Q$ has position

$$P + (Q-P)t.$$

We can apply this calculation to the horizontal and vertical
coordinates separately. At $t=0$, the result is $P$; at $t=1$,
the result is $Q$. What would a fraction of one half give us?

In Python, we can represent a point as a *tuple*, a collection
of values written here as `(x, y)`. The assignment
`corner_x, corner_y = corner` associates two separate names with
the two coordinates. Our function `paint_fan()` receives three
such points and a positive integer number of steps. We want
each successive thread to join the positions calculated using
the same fraction along the two arms.

```python exec
id: a-fan-1
toolkit: yes
expect: (lambda c: (paint_fan(c, (0, 0), (0, 10), (10, 0), 5), c[0][0] > 0 and c[10][0] > 0 and c[0][10] > 0 and c[10][10] == 0)[1])(make_canvas(11, 11))
def paint_fan(canvas, corner, first_end, second_end, steps):
    """Paint steps + 1 threads. Each one joins a point that slides from first_end to the corner with a point that slides from the corner to second_end."""
    # Inputs: corner, first_end and second_end are each a point. What type holds the two numbers of a point?
    # As a fraction of the way along, what is each end at step 0, and at the last step?
    # How do you find the point that is a given fraction of the way from one point to another?
    ...
```

```python toolkit-reference
for: a-fan-1
def paint_fan(canvas, corner, first_end, second_end, steps):
    corner_x, corner_y = corner
    first_x, first_y = first_end
    second_x, second_y = second_end
    for step in range(steps + 1):
        fraction = step / steps
        # One end of the string slides in from first_end to the corner,
        # and the other end slides out from the corner to second_end.
        x1 = round(first_x + (corner_x - first_x) * fraction)
        y1 = round(first_y + (corner_y - first_y) * fraction)
        x2 = round(corner_x + (second_x - corner_x) * fraction)
        y2 = round(corner_y + (second_y - corner_y) * fraction)
        paint_segment(canvas, x1, y1, x2, y2)
```

```hint
after: 3 errors
Try a fan on a small canvas, such as 11 by 11 with the corner at (0, 0)
and arms that reach (0, 10) and (10, 0). Print the canvas. The first
thread should run down the left edge and the last along the bottom edge.
Which of the two is missing, or wrong?
```

```hint
after: 6 errors
title: some steps
1. Take each point apart: `corner_x, corner_y = corner`, and the same
for the two ends.
2. Go round a loop for `steps + 1` threads, and let `fraction = step /
steps`.
3. One end of the thread is `first_x + (corner_x - first_x) * fraction`,
and the same for y. The other end slides from the corner to `second_end`
in the same way.
4. Round both ends, then call `paint_segment`.
```

```solution
def paint_fan(canvas, corner, first_end, second_end, steps):
    corner_x, corner_y = corner
    first_x, first_y = first_end
    second_x, second_y = second_end
    for step in range(steps + 1):
        fraction = step / steps
        # One end of the string slides in from first_end to the corner,
        # and the other end slides out from the corner to second_end.
        x1 = round(first_x + (corner_x - first_x) * fraction)
        y1 = round(first_y + (corner_y - first_y) * fraction)
        x2 = round(corner_x + (second_x - corner_x) * fraction)
        y2 = round(corner_y + (second_y - corner_y) * fraction)
        paint_segment(canvas, x1, y1, x2, y2)
---
The fraction varies from 0 to 1, so at the beginning the thread joins
`first_end` to the corner, and at the end it joins the corner to
`second_end`. Between those two positions, both endpoints move at a
constant rate along their respective arms. The resulting straight lines
trace the envelope of a parabola; our finite, rounded collection of
threads gives us a drawing of that curve.
```

The following example uses a canvas of 101 by 101 squares, so
the arms from its bottom-left corner extend 100 units along
the axes. Twenty intervals would place adjacent attachment
points five units apart. Could we reproduce the fan, or design
one that extends along arms of different lengths?

![A white 101 by 101 grid. Straight threads join the left edge to the bottom edge, and together they form a curve that bows towards the bottom-left corner.](a-fan.png)

```python exec
id: a-fan-2
# Your fan
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(101, 101)
paint_fan(canvas, (0, 0), (0, 100), (100, 0), 20)
show_picture(canvas, darkest=2)
---
With the corner at (0, 0), the endpoints (0, 100) and (100, 0)
give us two perpendicular arms of equal length. Twenty intervals
along each arm provide twenty-one threads, including the two arms.
```

By changing the three points in our function call, we can
construct fans in other parts of the picture. The next image
combines one fan from each corner. Before drawing, we might
consider which points the neighbouring fans have in common
and where their threads are likely to overlap.

![A white 101 by 101 grid with four curves of straight threads, one in each corner, that together make a star with curved sides.](four-curves.png)

```python exec
id: a-fan-3
# Four fans
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(101, 101)
paint_fan(canvas, (0, 0), (0, 100), (100, 0), 20)
paint_fan(canvas, (100, 0), (0, 0), (100, 100), 20)
paint_fan(canvas, (100, 100), (100, 0), (0, 100), 20)
paint_fan(canvas, (0, 100), (100, 100), (0, 0), 20)
show_picture(canvas, darkest=6)
---
Each fan begins at a different corner of the canvas and extends to
the two neighbouring corners. Where their threads cross, the ink
accumulates, so a larger display scale makes the overlapping patterns
easier to distinguish.
```

How does the appearance of a fan depend on the angle between
its arms, their lengths and the number of threads? We could
hold two of these properties constant while changing the
third, comparing the resulting curves on canvases of the
same size and using the same display scale.

## Polygons

A regular polygon has vertices spaced evenly around a circle.
Rather than working out each vertex independently, we can
calculate its position from the angle through which we would
turn to reach it.

Python's `math` module provides the functions `cos()` and
`sin()`, which give the horizontal and vertical coordinates
of a point on a circle of radius 1. These functions use
*radians*, with a full turn corresponding to $2\pi$. A
polygon with $n$ sides therefore needs an angle of $2\pi/n$
between consecutive vertices.

To move from the unit circle at the origin to a circle of
radius $r$ centred at $(c_x,c_y)$, we multiply the coordinates
by $r$ and then add the corresponding coordinates of the
centre:

$$x=c_x+r\cos(\theta),\qquad y=c_y+r\sin(\theta).$$

Our function `polygon_points()` will return a list of the
resulting points, with the coordinates rounded to whole
numbers so that our drawing functions can use them. For the
four vertices of a square, we can work out the expected
positions without using trigonometry, giving us a useful
first test of the calculation.

```python exec
id: polygon-points-1
toolkit: yes
expect: polygon_points(10, 10, 5, 4) == [(15, 10), (10, 15), (5, 10), (10, 5)]
import math
def polygon_points(center_x, center_y, radius, sides):
    """A list of the corners of a polygon, as (x, y) points, spread evenly round a circle."""
    # Returns: a list of points. What type is each point? How many are there?
    # Corner number k sits at the angle 2 * math.pi * k / sides.
    # math.cos(angle) and math.sin(angle) give the x and y of that angle on a circle of radius 1.
    # A square needs a whole number. What turns a decimal into a whole number?
    ...
```

```python toolkit-reference
for: polygon-points-1
import math
def polygon_points(center_x, center_y, radius, sides):
    points = []
    for corner in range(sides):
        angle = 2 * math.pi * corner / sides
        x = round(center_x + radius * math.cos(angle))
        y = round(center_y + radius * math.sin(angle))
        points.append((x, y))
    return points
```

```hint
after: 3 errors
Print `polygon_points(10, 10, 5, 4)`. The corners of a square should be
at the right, the top, the left and the bottom of the circle. Which one
is wrong, and what angle does it have?
```

```solution
import math
def polygon_points(center_x, center_y, radius, sides):
    points = []
    for corner in range(sides):
        angle = 2 * math.pi * corner / sides
        x = round(center_x + radius * math.cos(angle))
        y = round(center_y + radius * math.sin(angle))
        points.append((x, y))
    return points
---
Dividing the full turn by `sides` gives the angle between consecutive
corners. The cosine and sine supply coordinates on a unit circle;
multiplication by the radius and addition of the centre transform
those coordinates to the desired circle. Rounding then chooses a
square of the canvas for each corner.
```

Now that we can generate vertices, we need to connect them.
The function `paint_polygon(canvas, points)` should join
each point to the following one, and close the shape by
joining the last point back to the first. The list therefore
describes the order of the sides as well as their endpoints.

We encountered a similar circular relationship in
[Variables, data types and text](tutorial:storing-and-computing),
when the letter after Z was A. Could we use the same
remainder calculation to return to the beginning of a list?

```python exec
id: polygon-1
toolkit: yes
expect: (lambda c: (paint_polygon(c, [(0, 0), (4, 0), (4, 4)]), c[0][2] > 0 and c[2][4] > 0 and c[2][2] > 0)[1])(make_canvas(5, 5))
def paint_polygon(canvas, points):
    """Paint a segment from each point to the next, and from the last point back to the first."""
    # In words: join each point to the next, and the last point back to the first.
    # What does the % operator give when an index runs past the end of the list?
    ...
```

```python toolkit-reference
for: polygon-1
def paint_polygon(canvas, points):
    for index in range(len(points)):
        x1, y1 = points[index]
        x2, y2 = points[(index + 1) % len(points)]   # the % joins the last point back to the first
        paint_segment(canvas, x1, y1, x2, y2)
```

```hint
after: 3 errors
Which segment joins the last point back to the first? When `index` is
the last position, what is `index + 1`, and what is `(index + 1) %
len(points)`?
```

```solution
def paint_polygon(canvas, points):
    for index in range(len(points)):
        x1, y1 = points[index]
        x2, y2 = points[(index + 1) % len(points)]   # the % joins the last point back to the first
        paint_segment(canvas, x1, y1, x2, y2)
---
The expression `(index + 1) % len(points)` gives the next position
in the list, returning to position 0 after the final index. This
allows the same operation to draw every side, including the closing
side from the last point back to the first.
```

Here are four polygons drawn on a single canvas. The number
of vertices changes from one shape to another, while the
centres and radii determine how the shapes fit into the
available space. Could we create our own arrangement of
polygons, perhaps using the number of sides to explore how
closely a polygon can approximate a circle?

![A white 160 by 160 grid with four outlines: a triangle at the top left, a hexagon at the top right, a twelve-sided polygon at the bottom left and a pentagon at the bottom right.](four-polygons.png)

```python exec
id: polygon-2
# Your polygons
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(160, 160)
paint_polygon(canvas, polygon_points(40, 120, 30, 3))
paint_polygon(canvas, polygon_points(115, 120, 32, 6))
paint_polygon(canvas, polygon_points(40, 40, 32, 12))
paint_polygon(canvas, polygon_points(115, 40, 32, 5))
show_picture(canvas, darkest=2)
---
We use the same two functions for all four shapes: `polygon_points`
calculates the vertices and `paint_polygon` joins them. Choosing the
centre, radius and number of sides gives us control over the size,
position and shape of each outline.
```

## Stars

Instead of joining consecutive vertices, suppose we connect
each vertex to the one two positions further around the
circle. With five vertices, that rule gives us a five-pointed
star, and a different offset can produce a different pattern
without changing the original points.

Our function `paint_star(canvas, points, step)` will use the
step to choose the destination of every segment. How much
of the polygon function can we reuse, and what would we
expect when the step is 1?

```python exec
id: star-1
toolkit: yes
expect: (lambda c: (paint_star(c, [(0, 0), (4, 0), (4, 4), (0, 4)], 2), c[2][2] >= 2 and c[0][2] == 0)[1])(make_canvas(5, 5))
def paint_star(canvas, points, step):
    """Paint a segment from each point to the point `step` places on, going round the ring."""
    # How is this like paint_polygon? What is paint_polygon in terms of paint_star?
    ...
```

```python toolkit-reference
for: star-1
def paint_star(canvas, points, step):
    for index in range(len(points)):
        x1, y1 = points[index]
        x2, y2 = points[(index + step) % len(points)]
        paint_segment(canvas, x1, y1, x2, y2)
```

```hint
after: 3 errors
A step of 1 should give the same picture as `paint_polygon`. Does it?
What is the position of the point two places on from the last point?
```

```solution
def paint_star(canvas, points, step):
    for index in range(len(points)):
        x1, y1 = points[index]
        x2, y2 = points[(index + step) % len(points)]
        paint_segment(canvas, x1, y1, x2, y2)
---
The only change from `paint_polygon` is the offset used to select
the next vertex. With a step of 1, both functions produce the same
outline. Larger steps allow us to connect non-neighbouring vertices
while the remainder operation keeps the indexes within the ring.
```

The two stars below have five and seven points respectively.
A step of 2 works for the first, but the second offers several
possible designs depending on how many positions we advance.
Which of those designs would you choose for your own picture?

![A white 90 by 170 grid with two stars drawn in thin lines: a five-pointed star on the left and a seven-pointed star on the right.](two-stars.png)

```python exec
id: star-2
# Your stars
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(90, 170)
paint_star(canvas, polygon_points(42, 45, 40, 5), 2)
paint_star(canvas, polygon_points(127, 45, 40, 7), 3)
show_picture(canvas, darkest=2)
---
With five vertices, a step of 2 produces the five-pointed star shown
here. With seven vertices, a step of 3 produces the other star. We
could investigate other choices of step on the same seven vertices.
```

What happens when we begin with eight vertices and connect
each one to the vertex three positions further along? We
could compare the result with steps of 2 and 4, tracing the
sequence of vertex indexes starting from 0. Some choices
give one closed path through every vertex, while others
give separate cycles. What relationship between the number
of vertices and the step determines which occurs?

## Looking back

We have used fractions to locate points along a segment,
angles to locate points around a circle and remainders to
choose connections between those points. In each case, a
mathematical rule gives us a way to generate a geometric
pattern without specifying all of its coordinates by hand.

Our next challenge is to draw a flower using a ring of
overlapping polygons. We already have a function that
generates points on a circle: could those points become
the centres of the petals? A change to the number of
centres or the size of the polygons may produce a quite
different flower.

```python challenge
# A flower of polygons. Your toolkit has polygon_points and paint_polygon.
canvas = make_canvas(120, 120)
```

## Where to read more

Wikipedia. *String art.* <https://en.wikipedia.org/wiki/String_art>.
An exploration of patterns made by straight threads, including the
parabolic curves they can trace.
