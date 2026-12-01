---
title: "A floor in perspective: tiles that run away"
year: "2026-2027"
version: 2026.12.01.1
---

# A floor in perspective: tiles that run away

Imagine standing at the end of a long tiled corridor. Although
the tiles are all the same size, the ones further away appear
smaller, while the edges running along the corridor seem to
converge at a point in the distance.

![A floor of tiles that runs away to a vanishing point, with a row of posts on each side.](a-floor-with-posts.png)

In [Lines from equations](tutorial:lines-from-equations), we
used a *vanishing point* to determine the direction of the
receding edges of a cube. Here we will develop that idea into
a way of drawing a tiled floor, using a relationship between
the distance of an object and its apparent size and position.
The same relationship will help us add rows of posts that
stand convincingly on the floor.

## Bunching towards the horizon

One feature of a simple perspective projection is that apparent
size varies inversely with distance. An object twice as far
away appears half as large, and its projected position moves
closer to the vanishing point.

For our drawing, we will represent the vertical distance below
the horizon using the expression $400/d$, where $d$ describes
the distance along the floor. The constant 400 determines the
scale of our particular picture. The next cell calculates the
rounded offsets for distances 4 through 12.

```python exec
id: a-floor-probe
for distance in range(4, 13):
    print(distance, round(400 / distance))
```

```predict
type: number

What is the last number the cell prints, for a distance of 12?
```

At distance 4, the offset is 100; at distance 8, the offset
is 50. Although successive distances differ by the same amount,
their projected positions do not. We can examine the differences
between consecutive offsets to see why the rows of tiles appear
closer together towards the horizon.

## A floor

Our tiled floor consists of two sets of lines. The first set
runs from the bottom edge of the canvas towards the vanishing
point, while the second crosses the floor at successive
distances. We can use our segment function for the first set
and our horizontal-line function for the second.

Suppose the horizon is at row 100. A point at distance $d$
will be drawn at row

$$y = 100 - \operatorname{round}(400/d).$$

We would like `paint_floor(canvas, horizon, vanishing_x, spacing)`
to use this same relationship for distances 4 through 39.
The parameters describe the position of the vanishing point
and the spacing between the starting points of the receding
lines. For this version, we assume a horizon at row 100 or
higher, within the canvas, so the calculated horizontal rows
remain on the picture. The spacing is a positive integer.

```python exec
id: a-floor-1
toolkit: yes
expect: (lambda c: (paint_floor(c, 100, 100, 20), all(v > 0 for v in c[0]) and all(v > 0 for v in c[50]) and c[99][0] == 0)[1])(make_canvas(120, 200))
def paint_floor(canvas, horizon, vanishing_x, spacing):
    """Paint a floor in perspective: lines from the bottom edge to the vanishing point (vanishing_x, horizon), and a row of tiles at each distance 4, 5, 6 and so on."""
    # Which function paints a line between two points?
    # Where does a row at this distance land? What happens to the gaps as the distance grows?
    ...
```

```python toolkit-reference
for: a-floor-1
def paint_floor(canvas, horizon, vanishing_x, spacing):
    columns = len(canvas[0])
    for x in range(0, columns, spacing):
        # Lines that run away from us all point at the vanishing point.
        paint_segment(canvas, x, 0, vanishing_x, horizon)
    for distance in range(4, 40):
        # Equal steps in distance land closer and closer together on the picture.
        y = horizon - round(400 / distance)
        paint_horizontal(canvas, y, 0, columns - 1)
```

```hint
after: 3 errors
Try a canvas of 120 by 200 with the horizon at row 100 and the vanishing
point at column 100. The row for distance 4 is `100 - round(400 / 4)`,
which is row 0. Is that row painted all the way across?
```

```solution
def paint_floor(canvas, horizon, vanishing_x, spacing):
    columns = len(canvas[0])
    for x in range(0, columns, spacing):
        # Lines that run away from us all point at the vanishing point.
        paint_segment(canvas, x, 0, vanishing_x, horizon)
    for distance in range(4, 40):
        # Equal steps in distance land closer and closer together on the picture.
        y = horizon - round(400 / distance)
        paint_horizontal(canvas, y, 0, columns - 1)
---
The first loop constructs the receding tile edges by joining points
along the bottom row to the vanishing point. In the second loop, the
term `400 / distance` describes the projected distance below the
horizon. Subtracting the rounded value from the horizon gives rows
that become closer together as the represented distance increases.
```

The following floor uses a canvas of 120 rows by 200 columns.
What would change if we moved the vanishing point to the left
while keeping the horizon at the same height? We can compare
that with a change to the spacing between the receding lines.

![A white 120 by 200 grid. Lines run from the bottom edge to a point on the horizon at the middle. Rows cross them and bunch together towards the horizon.](a-floor.png)

```python exec
id: a-floor-2
# Your floor
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(120, 200)
paint_floor(canvas, 100, 100, 20)
show_picture(canvas, darkest=2)
---
For this canvas, the row at distance 4 falls on row 0, and the
row at distance 8 falls on row 50. The vanishing point at (100, 100)
gives all the receding lines a common destination, while their
starting positions are twenty squares apart.
```

As the distance grows, some consecutive distances may round
to the same row number. Where would we expect that to happen
first, and how would the extra ink appear in our picture?
The drawing gives us a way to investigate the consequences
of rounding in a perspective projection.

## Posts along the floor

If we add objects to our scene, their projected positions
and dimensions need to follow the same perspective model.
Imagine a pair of rows of posts, one on each side of the
floor. Each pair stands at an equal distance from us.

For our chosen scale, the position and height of a post at
distance $d$ are described by three related quantities:

- Its base is approximately $400/d$ squares below the horizon.
- Its height is approximately $300/d$ squares.
- Its horizontal displacement from the vanishing point is
  approximately $600/d$ squares, to either the left or the right.

The shared denominator means that as a post recedes into the
distance, its base approaches the horizon, its height becomes
smaller and its horizontal position approaches the vanishing
point. Could we calculate the two endpoints of each vertical
segment from those three quantities?

![The same floor with a row of thin vertical posts on each side. The posts get shorter and closer together towards the vanishing point.](a-floor-with-posts.png)

```python exec
id: a-floor-3
# Your floor with posts
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(120, 200)
paint_floor(canvas, 100, 100, 20)
for distance in range(4, 30):
    base_y = 100 - round(400 / distance)
    top_y = base_y + round(300 / distance)           # a post that is twice as far looks half as tall
    left_x = 100 - round(600 / distance)
    right_x = 100 + round(600 / distance)
    paint_segment(canvas, left_x, base_y, left_x, top_y)
    paint_segment(canvas, right_x, base_y, right_x, top_y)
show_picture(canvas, darkest=2)
---
In this model, doubling the distance halves both the projected height
of a post and its horizontal displacement from the vanishing point,
before rounding. Because the feet of the posts use the same projected
floor coordinates, they meet the corresponding rows of tiles. The
nearest posts may extend beyond the canvas, where `paint_xy` skips
out-of-bounds squares.
```

We could investigate the perspective model by changing the
height of all the posts without moving their feet, or by
varying the separation between the two rows of posts.
What would happen if we lowered the horizon below row 100?
That change would also give us a reason to consider how
our floor function handles horizontal lines outside the
canvas, in contrast to the boundary checks in `paint_xy()`.

## Looking back

The same inverse relationship has allowed us to draw both
the floor and the objects that stand on it. Although their
sizes and positions vary across the picture, their dimensions
in the scene need not change.

Our next challenge is to draw a road that narrows towards
the horizon, with posts or lamp standards along either side.
Which quantities would determine the width of the road at
each distance? We might develop a function that calculates
the projected position of a point and use that function
throughout the drawing.

```python challenge
# A road to the horizon. Your toolkit has paint_floor, paint_segment and paint_rectangle.
canvas = make_canvas(120, 200)
```

## Where to read more

Wikipedia. *Vanishing point.*
<https://en.wikipedia.org/wiki/Vanishing_point>. An exploration
of the geometry of perspective drawings and how receding
parallel lines converge in a projected image.
