---
title: "Matrix transformations: what a matrix does to a picture"
year: "2026-2027"
version: 2026.12.17.1
worlds:
  pixel-art: Pictures made of small squares, the way a screen draws them.
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
covers:
  where-does-a-point-go:
    covers: [CMPS-LO4]
    touches: [MIT-3.2]
  a-playground:
    covers: [CMPS-LO4]
  read-the-columns:
    covers: [CMPS-LO4]
  a-matching-game:
    covers: [CMPS-LO4]
---

# Matrix transformations: what a matrix does to a picture

How could we make a letter twice as wide without making it any
taller? In [the last lesson](tutorial:grid-of-numbers) a matrix
held a picture. This time we’ll list the corners of an F and
use a 2×2 matrix to tell each corner where to go.

We used to count rows downwards and columns to the right.
Here we’re plotting points $(x, y)$. From the *origin* $(0, 0)$,
positive $x$ takes us right and positive $y$ takes us up.
Negative values take us left or down.

```python exec
id: where-does-a-point-go-1
F = [(0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5)]
print(len(F), "corners")
```

The cell counts the corners. We’ll draw the F by joining them
in order. The bottom edge runs from `(0, 0)` to `(1, 0)`.
Where should that second corner go if we double the width?

## Where does a point go?

The second corner goes to $(2, 0)$. The third, $(1, 2)$, is
one unit to the right and two up. It moves to $(2, 2)$.

We can describe this stretch with a *transformation matrix*.

$$\begin{bmatrix}2 & 0 \\ 0 & 1\end{bmatrix}$$

The first row gives us the new horizontal coordinate,
$2x + 0y$. The second gives us the new vertical coordinate,
$0x + 1y$. For the third corner that works out as

$$ (2 \times 1 + 0 \times 2,\; 0 \times 1 + 1 \times 2) = (2, 2). $$

Changing the four numbers lets us make other moves. With
$\begin{bmatrix}a & b \\ c & d\end{bmatrix}$ the new point is

$$(ax + by,\; cx + dy).$$

How could we make `transform(m, point)` return that pair for
any 2×2 matrix `m`? The second function, `transform_all`, is
ready to apply our rule to each corner. Both functions will
be part of our toolkit on later pages.

```python exec
id: matrix-move
toolkit: yes
def transform(m, point):
    """Where the 2x2 matrix m sends the point (x, y)."""
    x, y = point
    ...


def transform_all(m, shape):
    """Every corner of shape, moved by m."""
    return [transform(m, point) for point in shape]
```

```python toolkit-reference
for: matrix-move
def transform(m, point):
    """Where the 2x2 matrix m sends the point (x, y)."""
    x, y = point
    return (m[0][0] * x + m[0][1] * y, m[1][0] * x + m[1][1] * y)


def transform_all(m, shape):
    """Every corner of shape, moved by m."""
    return [transform(m, point) for point in shape]
```

```inputs
transform([[2, 0], [0, 1]], (1, 2))
transform([[1, 1], [0, 1]], (0, 3))
transform([[0, -1], [1, 0]], (1, 0))
transform_all([[1, 0], [0, -1]], [(1, 1), (2, 3)])
```

```hint
`x, y = point` gives us the two original coordinates. The first
row, `m[0]`, gives us `new_x = m[0][0] * x + m[0][1] * y`.
Which row will we need for `new_y`? We can return both values
together as `(new_x, new_y)`.
```

```solution
def transform(m, point):
    """Where the 2x2 matrix m sends the point (x, y)."""
    x, y = point
    new_x = m[0][0] * x + m[0][1] * y
    new_y = m[1][0] * x + m[1][1] * y
    return (new_x, new_y)


def transform_all(m, shape):
    """Every corner of shape, moved by m."""
    return [transform(m, point) for point in shape]
---
Each coordinate is a [dot product](tutorial:the-dot-product).
We multiply the first entry of a row by $x$ and the second by
$y$, then add the results. Keeping `new_x` separate means we
still have the original $x$ when we work out `new_y`.
```

The next cell defines `draw_shapes`. It joins each list of
points into an outline, connecting the last point back to the
first. We’ll see the picture when we call it in the playground.

```python exec
id: matrix-draw
toolkit: yes
import matplotlib.pyplot as plt


def draw_shapes(shapes, closed=True):
    """Draw each shape, a list of (x, y) points, on one pair of axes."""
    plt.figure()
    for shape in shapes:
        xs = [x for x, y in shape]
        ys = [y for x, y in shape]
        if closed:
            xs.append(xs[0])
            ys.append(ys[0])
        plt.plot(xs, ys, marker="o")
    plt.axhline(0, color="grey", linewidth=0.5)
    plt.axvline(0, color="grey", linewidth=0.5)
    plt.gca().set_aspect("equal")
```

## A playground

Let’s compare the original F with its stretched outline on
the same axes. The grey lines meet at the origin. The first
outline is the original, in blue. The second, in orange, may
cover parts of it. Which edges still line up?

```python exec
id: a-playground-1
m = [[2, 0], [0, 1]]
draw_shapes([F, transform_all(m, F)])
```

One way to check a corner is to add `print(transform(m, (1, 2)))`
to the cell. The picture shows the whole change, while the
coordinates tell us exactly where that corner went.

Which move would you like to try next? We can replace `m` with
any matrix in the table and run the cell again. For a *shear*,
imagine sliding the pages of a book sideways, each page a
little further than the one below.

| Name | `m` |
|---|---|
| stretch | `[[2, 0], [0, 1]]` |
| squash | `[[1, 0], [0, 0.5]]` |
| turn | `[[0, -1], [1, 0]]` |
| shear | `[[1, 1], [0, 1]]` |
| flip | `[[1, 0], [0, -1]]` |

We can tell which way the F turns by following its bottom edge.
The next cell uses `[:3]` to print the first three corners
after the turn. They start at `(0, 0)`, `(1, 0)` and `(1, 2)`.
Before we run it, we could work out the three new pairs. Then
we can compare the direction we choose with the numbers we see.

```python exec
id: a-playground-2
turn = [[0, -1], [1, 0]]
print(transform_all(turn, F)[:3])
```

```predict
What turn would those three pairs describe?

- Turned a quarter anticlockwise, lying on its back with its arms up
  - The bottom edge went from pointing right to pointing up.
- Turned a quarter clockwise
  - A clockwise quarter turn would send (1, 0) to (0, -1). Where did it land?
- Upside down
  - A half turn would send (1, 0) to (-1, 0). Which way would the bottom edge point then?
```

The output is `[(0, 0), (0, 1), (-2, 1)]`. The bottom edge now
points up, and the next edge goes two units left. That’s a quarter
turn anticlockwise about the origin. To see the whole letter, we
can add `draw_shapes([F, transform_all(turn, F)])` to the cell.

<details class="dl-answer"><summary>What to look for in the other moves</summary>

The stretch doubles the width. The squash halves the height.
The shear adds $y$ to $x$, so the bottom edge stays put and
the top moves five units right. The flip changes the sign of
$y$. It reflects the F across the horizontal axis, leaving
its arms pointing right.

</details>

All five moves keep the origin fixed. Could we choose four
numbers that would move it one unit to the right?

## Read the columns

The rows help us calculate a new point. The columns give us
a way to design a move. Let’s follow two points, each one step
from the origin, $(1, 0)$ to the right and $(0, 1)$ straight up.

```python exec
id: read-the-columns-1
for name, m in [("turn", [[0, -1], [1, 0]]), ("shear", [[1, 1], [0, 1]])]:
    print(name, transform(m, (1, 0)), transform(m, (0, 1)))
```

For the turn we get `(0, 1)` and `(-1, 0)`. Reading down the
first column of `turn` gives us the first pair. Reading down
the second gives us the other. Does the shear follow the same
pattern?

In the rule $(ax + by,\; cx + dy)$, putting in $(1, 0)$ leaves
$(a, c)$. Putting in $(0, 1)$ leaves $(b, d)$. So we can choose
where “right” and “up” should go and use those pairs as the
columns of our matrix.

For example, the corner $(1, 2)$ is one step right and two up.
After the turn, one step right becomes one up and each step up
becomes one left. That accounts for the $(-2, 1)$ we saw earlier.

## A matching game

The four plots are labelled A to D. Can we name the move in
each one by following the bottom edge and the arms of the F?

To see where one corner goes in all four pictures, we could add
`print(name, transform(mysteries[name], (1, 2)))` inside the
loop, lined up with `moved = ...`.

```python exec
id: a-matching-game-1
mysteries = {
    "A": [[-1, 0], [0, 1]],
    "B": [[1, 0], [0.5, 1]],
    "C": [[0, 1], [-1, 0]],
    "D": [[0.5, 0], [0, 0.5]],
}
fig, axes = plt.subplots(1, 4, figsize=(12, 3.5))
for ax, name in zip(axes, mysteries):
    moved = transform_all(mysteries[name], F)
    for shape in [F, moved]:
        ax.plot([x for x, y in shape] + [shape[0][0]], [y for x, y in shape] + [shape[0][1]])
    ax.set_title(name)
    ax.set_aspect("equal")
plt.tight_layout()
```

```question
id: matrix-matching
type: fill-in-the-blank

- Picture A was made by a {mirror left to right|quarter turn clockwise|shear upwards|shrink to half size}.
- Picture B was made by a {shear upwards|mirror left to right|quarter turn clockwise|shrink to half size}.
- Picture C was made by a {quarter turn clockwise|shrink to half size|mirror left to right|shear upwards}.
- Picture D was made by a {shrink to half size|shear upwards|quarter turn clockwise|mirror left to right}.
```

Now we have the original F and a list of new corners called
`mystery`. Can we recover the matrix that connects them? The
points are in the same order in both lists.

```python exec
id: guess-the-matrix-1
mystery = [(0, 0), (1, 0), (2, 2), (3, 2), (3.5, 3), (2.5, 3), (3, 4), (5, 4), (5.5, 5), (2.5, 5)]
draw_shapes([F, mystery])
```

The starting guess is the *identity matrix*. It leaves every
point where it is. We can change `your_guess` and use the
comparison below to check all ten corners at once. If it prints
`False`, comparing one pair of corners may help us decide
which number to change.

```python exec
id: guess-the-matrix-2
your_guess = [[1, 0], [0, 1]]
print(transform_all(your_guess, F) == mystery)
```

```inputs
transform_all(your_guess, F)
```

```hint
The bottom edge tells us where $(1, 0)$ went. That gives us the
first column. The last corner went from $(0, 5)$ to $(2.5, 5)$.
What would one step up give us, instead of five?
```

```solution
{{include: setup/matrices/transform.py}}

F = [(0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5)]
mystery = [(0, 0), (1, 0), (2, 2), (3, 2), (3.5, 3), (2.5, 3), (3, 4), (5, 4), (5.5, 5), (2.5, 5)]
your_guess = [[1, 0.5], [0, 1]]
print(transform_all(your_guess, F) == mystery)
---
The first column is $(1, 0)$ because that corner stayed put.
Dividing both coordinates of $(2.5, 5)$ by 5 gives us the
second column, $(0.5, 1)$. This shear moves the top of the F
2.5 units right and a point at height 2 just one unit right.
```

## Your world

We can now design a move and test it by following one point
whose destination we know.

<div class="dl-world" data-world="pixel-art">

Transposing the pixel grid exchanged rows and columns. Here we
can exchange $x$ and $y$. The two flips may look different
because the rows ran down the screen and $y$ increases upwards.

Can we make `swap` exchange the coordinates of each corner
and `mirror` reflect the F across the vertical axis? Both start
as the identity, so at first the outlines in each plot overlap
completely.

```python exec
id: matrix-your-world--pixel-art
swap = [[1, 0], [0, 1]]
mirror = [[1, 0], [0, 1]]
draw_shapes([F, transform_all(swap, F)])
draw_shapes([F, transform_all(mirror, F)])
```

```inputs
transform(swap, (1, 2))
transform(mirror, (1, 2))
```

```hint
Where should $(1, 0)$ and $(0, 1)$ land in each picture?
Swapping the coordinates exchanges those two points. For
the mirror, a step up stays a step up. What happens to a
step right?
```

```solution
{{include: setup/matrices/transform.py}}

F = [(0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5)]
swap = [[0, 1], [1, 0]]
mirror = [[-1, 0], [0, 1]]
draw_shapes([F, transform_all(swap, F)])
draw_shapes([F, transform_all(mirror, F)])
---
The corner $(1, 2)$ goes to $(2, 1)$ with `swap` and to
$(-1, 2)$ with `mirror`. The first reflection fixes every
point on the diagonal $y = x$. The second fixes every point
on the vertical axis $x = 0$. Which corners of the F stay
put in both pictures?
```

</div>

<div class="dl-world" data-world="starships">

The nose of this ship is at $(0, 4)$. Where will it point
after a 30° turn anticlockwise about the origin? How about
a 90° turn from the same starting position?

For an angle $\theta$, the matrix for an anticlockwise turn is

$$\begin{bmatrix}\cos\theta & -\sin\theta \\ \sin\theta & \cos\theta\end{bmatrix}.$$

The cosine and sine of the angle give the new $x$ and $y$
of a point that started one step to the right. That’s our
first column. The nose is four steps up from the origin,
so which column will tell us where it goes?

Can we make `turn_by(degrees)` return this matrix? Python’s
`math.cos` and `math.sin` use *radians*, another unit for angles.
`angle = math.radians(degrees)` converts the input for us.

The starter defines the ship and the function. To see a turn,
we can add `draw_shapes([ship, transform_all(turn_by(30), ship)])`
below the function, then change 30 to 90.

```python exec
id: matrix-your-world--starships
import math

ship = [(0, 4), (1, 1), (2, -1), (1, -0.5), (-1, -0.5), (-2, -1), (-1, 1)]


def turn_by(degrees):
    """The matrix that turns a shape anticlockwise by this many degrees."""
    ...
```

```inputs
[[round(v, 3) for v in row] for row in turn_by(90)]
[[round(v, 3) for v in row] for row in turn_by(30)]
```

```hint
The first row is `[math.cos(angle), -math.sin(angle)]`.
The nose starts at $(0, 4)$, so only the second column
contributes to its new position. What should that column
look like for a 90° turn to the left?
```

```solution
{{include: setup/matrices/transform.py}}

import math

ship = [(0, 4), (1, 1), (2, -1), (1, -0.5), (-1, -0.5), (-2, -1), (-1, 1)]


def turn_by(degrees):
    """The matrix that turns a shape anticlockwise by this many degrees."""
    angle = math.radians(degrees)
    return [[math.cos(angle), -math.sin(angle)],
            [math.sin(angle), math.cos(angle)]]


draw_shapes([ship,
             transform_all(turn_by(30), ship),
             transform_all(turn_by(90), ship)])
---
The three outlines show the original ship and two turns of
that same ship. At 30° the nose is near $(-2, 3.46)$.
At 90° it’s at $(-4, 0)$, pointing left.

In Python, `math.cos(math.radians(90))` is about
$6 \times 10^{-17}$. That tiny rounding difference explains
why the second coordinate of the nose may be close to zero
even when the plotted point looks exactly on the axis.
```

</div>

<div class="dl-world" data-world="space-scenes">

Imagine facing north and sketching the Plough. In this model
we place the Pole Star at the origin and turn the sketch
anticlockwise by about 15° for each hour that passes.

The starter draws the seven stars of the Plough. Megrez appears
twice to complete the bowl. With `closed=False` we avoid drawing
an extra line back to the tip of the handle.

Where would the handle be after 6 hours and after 12 hours?
Both turns start from the original `plough`. For an
anticlockwise turn through an angle $\theta$, `turn_by(degrees)` should return

$$\begin{bmatrix}\cos\theta & -\sin\theta \\ \sin\theta & \cos\theta\end{bmatrix}.$$

Python’s `math.cos` and `math.sin` take angles in radians.
We can convert the angle with `math.radians(degrees)`. Once
`turn_by` works, how could we use `transform_all` to make a
new list of points called `later`? We can compare the two
positions with `draw_shapes([plough, later, pole_star], closed=False)`.

```python exec
id: matrix-your-world--space-scenes
import math

# Alkaid, Mizar, Alioth, Megrez, Phecda, Merak, Dubhe, and back to Megrez
plough = [(-18.4, -36.3), (-12.6, -32.7), (-7.9, -33.1), (-2.2, -32.9),
          (1.0, -36.3), (8.4, -32.5), (6.9, -27.4), (-2.2, -32.9)]
pole_star = [(0, 0)]
draw_shapes([plough, pole_star], closed=False)


def turn_by(degrees):
    """The matrix that turns a shape anticlockwise by this many degrees."""
    ...
```

```hint
Six hours gives us six lots of 15°. With
`angle = math.radians(degrees)`, the first row is
`[math.cos(angle), -math.sin(angle)]`. To check the second,
where would a quarter turn send $(1, 0)$ and $(0, 1)$?
```

```solution
{{include: setup/matrices/transform.py}}

import math

plough = [(-18.4, -36.3), (-12.6, -32.7), (-7.9, -33.1), (-2.2, -32.9),
          (1.0, -36.3), (8.4, -32.5), (6.9, -27.4), (-2.2, -32.9)]
pole_star = [(0, 0)]


def turn_by(degrees):
    """The matrix that turns a shape anticlockwise by this many degrees."""
    angle = math.radians(degrees)
    return [[math.cos(angle), -math.sin(angle)],
            [math.sin(angle), math.cos(angle)]]


draw_shapes([plough,
             transform_all(turn_by(90), plough),
             transform_all(turn_by(180), plough),
             pole_star], closed=False)
---
Six hours gives a quarter turn and twelve hours a half turn.
Alkaid, at the tip of the handle, starts at $(-18.4, -36.3)$.
After six hours it’s at $(36.3, -18.4)$ and after twelve
at $(18.4, 36.3)$, to the precision of the sketch.

The stars keep their distances from one another. We could
check this by following a pair of stars at the edge of the
bowl, such as Merak and Dubhe, through all three positions.
```

</div>

## Looking back

Both rows give zero when $x$ and $y$ are zero. Sliding every
point one unit right would have to move the origin too, so no
2×2 matrix acting on $(x, y)$ can do that.

What if we wanted to flatten the F onto the line $y = x$?
In the Notebook, we can change `flatten` and look for pairs
whose two coordinates agree. Can you find two different
matrices that do this without sending every corner to the
same point?

Could another 2×2 matrix turn the line back into the original F?
Every point on that line is a multiple of $(1, 1)$. Where can
all those multiples go?

```python challenge
F = [(0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5)]


def transform(m, point):
    x, y = point
    return (m[0][0] * x + m[0][1] * y, m[1][0] * x + m[1][1] * y)


flatten = [[1, 0], [0, 1]]   # change this so every point lands on y = x
print([transform(flatten, p) for p in F])
```

The next page, [Matrix multiplication](tutorial:multiplying-grids),
asks what happens when one move follows another, such as a shear and
then a turn. Is there one matrix that does both?

## Where to read more

Grant Sanderson (3Blue1Brown) (2016). *Essence of Linear Algebra, Chapter
3: Linear Transformations and Matrices.*
<https://www.youtube.com/watch?v=kYB8IZa5AuE>. The animation follows
two unit steps as the whole grid moves.

Hughes, J. F., van Dam, A., McGuire, M., Sklar, D. F., Foley, J. D.,
Feiner, S. K. and Akeley, K. (2013). *Computer Graphics: Principles and
Practice* (3rd ed.). Addison-Wesley. Chapter 6 covers these
transformation matrices as they are used to move things on a screen.

Looking Glass Universe (2018). *Matrices, matrix multiplication and linear
transformations.* <https://www.youtube.com/watch?v=CBIO4xJ1Cok>. A matrix
as instructions for where each arrow goes, which is how this page moves a
picture. About fourteen minutes.
