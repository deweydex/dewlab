---
title: "The rotation matrix: turning a cube in 3D"
year: "2026-2027"
version: 2026.12.21.1
worlds:
  starships: Starships, and the structures they are built from.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  eight-corners-twelve-edges:
    covers: [CMPS-LO4]
  a-matrix-that-turns:
    covers: [CMPS-LO4]
    touches: [MIT-4.6]
  a-flip-book:
    covers: [CMPS-LO4]
  two-turns-at-once:
    covers: [CMPS-LO4]
---

# The rotation matrix: turning a cube in 3D

Imagine putting a sticker on one corner of a plain cube and
turning the cube a quarter turn on a table. The outline can
look exactly as it did before. Where has the sticker gone?

Let's follow one corner through a turn. Once we can do that,
we can use the same matrix to turn all eight corners together.
We'll also see why a change to the order of two
operations can send the whole cube off to the side.

## Eight corners, twelve edges

The camera is at the ***origin***, $(0, 0, 0)$, looking along
the positive $z$ axis. Positive $x$ is to the right and positive
$y$ is up. As in [the road of posts](tutorial:a-point-on-the-screen),
we'll divide by depth to find where each point appears on screen.

For now the cube is centred at the origin too. Each edge is two
units long, so each coordinate of a corner is either $-1$ or $1$.
This first cell stores the corners and the lines that join them.
It doesn't draw anything yet.

```python exec
id: eight-corners-twelve-edges-1
import matplotlib.pyplot as plt

cube = [
    [-1, 1, 1, -1, -1, 1, 1, -1],   # x of each corner
    [-1, -1, 1, 1, -1, -1, 1, 1],   # y
    [-1, -1, -1, -1, 1, 1, 1, 1],   # z
]
edges = [(0, 1), (1, 2), (2, 3), (3, 0),   # the square at the front
         (4, 5), (5, 6), (6, 7), (7, 4),   # the square at the back
         (0, 4), (1, 5), (2, 6), (3, 7)]   # the four joining them
```

Each **column** of `cube` is one corner. Reading down column 0
gives $(-1, -1, -1)$. Let's put the sticker there. The opposite
corner is in column 6 at $(1, 1, 1)$.

The pairs in `edges` tell us which columns to join. For example,
`(0, 1)` joins the first two corners. Four edges go round the
front square, four round the back and four connect the two.

We used [one column per corner](tutorial:multiplying-grids#every-corner-at-once)
for the letter F. Here the third row adds depth. To get the
whole cube in front of the camera, `move` adds 5 to that row.

Then `project` pairs each $x$ with its own depth using `zip`
and does the same for $y$. What do you expect at the start of
each printed row for our sticker?

```python exec
id: eight-corners-twelve-edges-2
def move(points, dx, dy, dz):
    xs, ys, zs = points
    return [[x + dx for x in xs], [y + dy for y in ys], [z + dz for z in zs]]

def project(points):
    xs, ys, zs = points
    return [[x / z for x, z in zip(xs, zs)], [y / z for y, z in zip(ys, zs)]]

print(project(move(cube, 0, 0, 5)))
```

Both rows start with `-0.25`. Corner 0 has moved to
$(-1, -1, 4)$, so each of the first two coordinates is divided
by 4.

Corner 4 has the same $x$ and $y$ but is two units further
ahead. Its screen coordinates are both $-1/6$, about $-0.167$.
Which square will appear inside the other when we join the points?

```python exec
id: eight-corners-twelve-edges-3
def draw_edges(screen_points, color="C0", limit=0.6):
    screen_xs, screen_ys = screen_points
    for start, end in edges:
        plt.plot([screen_xs[start], screen_xs[end]],
                 [screen_ys[start], screen_ys[end]], color=color)
    plt.xlim(-limit, limit)
    plt.ylim(-limit, limit)
    plt.gca().set_aspect("equal")

def draw(points, color="C0"):
    draw_edges(project(points), color)

draw(move(cube, 0, 0, 5))
```

The larger square is the front face. Its width on screen is
$2/4$, while the back face has width $2/6$. We can see every
edge, even the ones a solid face would hide. This kind of line
drawing is called a ***wireframe***.

### Your turn

You can use the empty cell to explore either change.

- **Further away.** Try `draw(move(cube, 0, 0, 20))`.
  How do the widths of the two squares compare now?
- **Off to one side.** Try `draw(move(cube, 1, 0, 5))`.
  The left edge of each square now lies on the same line.
  Which coordinate makes that happen?

```python exec
id: eight-corners-twelve-edges-4
hint: At depth 20 the faces are at 19 and 21. For the sideways move, try adding 1 to the x coordinates of corners 0 and 4.
```

<details class="dl-answer"><summary>Checking the two views</summary>

Further away, the widths are $2/19$ and $2/21$. The front
square is now about 11% wider than the back one. At the original
position it was 50% wider.

Moving one unit right changes the left corners' $x$ coordinates
from $-1$ to 0. Dividing zero by 4 or by 6 still gives zero,
so the two left edges overlap.

</details>

## A matrix that turns

In the [matrix playground](tutorial:what-a-matrix-does-to-a-picture#a-playground),
`turn = [[0, -1], [1, 0]]` turned the F anticlockwise by 90°.
For an angle $\theta$ (theta), the ***rotation matrix*** is

$$R(\theta) = \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$$

The first column tells us where $(1, 0)$ lands. The second
tells us where $(0, 1)$ lands. At 90° the cosine is zero and
the sine is one. That gives the columns $(0, 1)$ and $(-1, 0)$
from `turn`.

Now imagine the cube on a turntable. The ***axis*** is the line
it turns around. Here it's the vertical line through the centre
of the cube. Every point keeps its height $y$, while $x$ and $z$
can change.

$$R_y(\theta) = \begin{bmatrix} \cos\theta & 0 & \sin\theta \\ 0 & 1 & 0 \\ -\sin\theta & 0 & \cos\theta \end{bmatrix}$$

To see what the minus sign does, let's try a positive quarter
turn. Each column gives the new position of a point one unit
along an axis.

- The first sends $(1, 0, 0)$ to $(0, 0, -1)$. The right side
  turns towards us once the cube is out in front.
- The middle column keeps $(0, 1, 0)$ in place.
- The last sends $(0, 0, 1)$ to $(1, 0, 0)$. The back turns
  towards the right.

So a quarter turn takes $(x, y, z)$ to $(z, y, -x)$. Where
will that put our sticker at $(-1, -1, -1)$ before we move
the cube out in front?

The next cell defines the functions from
[Matrix multiplication](tutorial:multiplying-grids). Running
it makes `multiply` available for the rest of the page.

```python exec
id: a-matrix-that-turns-1
import math

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def transpose(m):
    rows, cols = len(m), len(m[0])
    return [[m[r][c] for r in range(rows)] for c in range(cols)]

def multiply(a, b):
    bt = transpose(b)
    return [[dot(row, col) for col in bt] for row in a]
```

Let's start with a smaller turn. Python's sine and cosine
functions take angles in radians, so `math.radians(30)` converts
30° for us. Each column of `turned` holds one corner after
the turn.

```python exec
id: a-matrix-that-turns-2
def rotate_y(angle):
    cos_angle, sin_angle = math.cos(angle), math.sin(angle)
    return [[cos_angle, 0, sin_angle],
            [0, 1, 0],
            [-sin_angle, 0, cos_angle]]

turned = multiply(rotate_y(math.radians(30)), cube)
draw(move(turned, 0, 0, 5))
```

Here we turn the cube while its centre is at the origin, then
move it five units ahead. What if we move it first?

The next cell uses 15° to keep the picture within the axes.
For a fair comparison, try 15° in the cell above too. Watch
where the centre of the cube goes.

```python exec
id: a-matrix-that-turns-3
draw(multiply(rotate_y(math.radians(15)), move(cube, 0, 0, 5)))
```

Turning first leaves the centre at the origin. After the move,
it's at $(0, 0, 5)$, straight ahead.

Moving first puts the centre at $(0, 0, 5)$ **before** the turn.
The axis still passes through the camera. The centre swings
round it to about $(1.29, 0, 4.83)$, so the cube appears on the
right. This is the start of an [orbit](tutorial:a-ball-in-orbit#a-ball-in-orbit)
around the camera. Our `project` function assumes positive depths,
so it won't give a reliable picture all the way round.

### Your turn

How could we make the cube tip about the $x$ axis instead?
This time $x$ stays fixed. A positive quarter turn takes the
centre of the top face, $(0, 1, 0)$, to the centre of the back
face, $(0, 0, 1)$.

You could build `rotate_x(angle)` by deciding where those three
unit steps go, or fit the 2D rotation into the rows and columns
for $y$ and $z$. The two cases below let you test your function
at zero and at a quarter turn.

```python exec
id: a-matrix-that-turns-4
hint: The first row and first column are [1, 0, 0]. The 2D rotation matrix fills the other four places, cos on the diagonal and the minus sign top right.
# Your rotate_x(angle)
```

```inputs
rotate_x(0)                                              # no turn at all
multiply(rotate_x(math.radians(90)), [[0], [1], [0]])    # the top, a quarter turn
```

```solution
def rotate_x(angle):
    c, s = math.cos(angle), math.sin(angle)
    return [[1, 0, 0],
            [0, c, -s],
            [0, s, c]]
```

The next cell uses your definition of `rotate_x`. Comparing
with a solution runs the solution in a separate copy. If you'd
like to use that version, you can copy it into the cell above
and run it there first.

How close does the quarter turn come to $(0, 0, 1)$?

```python exec
id: a-matrix-that-turns-5
print(multiply(rotate_x(math.radians(90)), [[0], [1], [0]]))
```

The middle number is about $6 \times 10^{-17}$. The exact cosine
of 90° is zero. Python's calculation uses an approximation to
the angle, so we see a small rounding difference.

## A flip-book

As with [the ball in orbit](tutorial:a-ball-in-orbit), we can
draw a sequence of still pictures, or **frames**. Here we turn
the cube 30° between pictures. `plt.sca(frame)` selects the
part of the figure to draw in.

The sticker is imaginary. Can you follow corner 0 from the
first picture to the one labelled 90°?

```python exec
id: a-flip-book-1
figure, frames = plt.subplots(3, 4, figsize=(10, 7.5))
for index, frame in enumerate(frames.flat):
    angle = index * 2 * math.pi / 12
    plt.sca(frame)
    draw(move(multiply(rotate_y(angle), cube), 0, 0, 5))
    frame.set_xticks([])
    frame.set_yticks([])
    frame.set_title(f"{round(math.degrees(angle))}°")
```

At 90° our sticker has moved from $(-1, -1, -1)$ to
$(-1, -1, 1)$ before we add the depth. That's where corner 4
started. On screen, the sticker would have moved from the
bottom left of the larger square to the bottom left of the
smaller one. The outline repeats because another face has
taken the place of the first.

For a closer look between frames, you could change `/ 12` to
`/ 24` in the angle calculation. The twelve pictures now start
at 0°, 15°, 30° and 45°. Which vertical edges line up at 45°?

Let's turn the pages. The animation sets up twelve lines, one
per edge. At each step `draw_step` finds the new screen positions
of the corners. Then `set_data` moves the two ends of each line.

```python exec
id: a-flip-book-2
from matplotlib.animation import FuncAnimation

figure, stage = plt.subplots(figsize=(3.4, 3.4))
lines = [stage.plot([], [], color="C0")[0] for edge in edges]
stage.set_xlim(-0.6, 0.6)
stage.set_ylim(-0.6, 0.6)
stage.set_aspect("equal")

def draw_step(step):
    turned = move(multiply(rotate_y(step * 2 * math.pi / 48), cube), 0, 0, 5)
    screen_xs, screen_ys = project(turned)
    for line, (start, end) in zip(lines, edges):
        line.set_data([screen_xs[start], screen_xs[end]], [screen_ys[start], screen_ys[end]])

FuncAnimation(figure, draw_step, frames=48, interval=60)
```

Each step advances the angle by $360/48 = 7.5$ degrees. The
last frame shows 352.5°. The step back to the first picture
completes the turn.

You can change both 48s to 96 to take twice as many steps at
the same time interval. Or try `rotate_x` in place of `rotate_y`
inside `draw_step`. Which way does the top of the cube move
at the start?

## Two turns at once

Let's tip the turntable towards us so we can see the top face
as the cube spins. We'll use a fixed tilt of **−25°** about
$x$. The negative sign matters here. A positive quarter turn
sent the top towards the back.

Putting two transformations together is called ***composing***
them. With points written as columns, the matrix closest to
the points acts first. So `multiply(tilt, rotate_y(angle))`
spins the cube first and then tilts it.

The four pictures use spins of 0°, 30°, 60° and 90°. Watch the
edges that were vertical before we tilted the turntable.

```python exec
id: two-turns-at-once-1
tilt = rotate_x(math.radians(-25))
figure, frames = plt.subplots(1, 4, figsize=(10, 2.5))
for index, frame in enumerate(frames.flat):
    angle = index * 2 * math.pi / 12
    both = multiply(tilt, rotate_y(angle))
    plt.sca(frame)
    draw(move(multiply(both, cube), 0, 0, 5))
    frame.set_xticks([])
    frame.set_yticks([])
```

### Your turn

What if we tilt the cube first, then spin it about the room's
vertical axis? You can copy the four-frame cell and change just
the line that sets `both` to use `multiply(rotate_y(angle), tilt)`.

Which picture would you expect to stay the same? The example in
[Order matters](tutorial:multiplying-grids#order-matters) shows
how swapping two matrices can change the result.

```python exec
id: two-turns-at-once-2
hint: Follow the centre of the top face. Does a spin about the vertical axis move that point before the tilt? What about after it?
```

<details class="dl-answer"><summary>Following the top face</summary>

At 0° there's only the tilt, so both orders give the same view.
In the original order, the centre of the top face lies on the
spin axis before the tilt. It ends up in the same place in
every picture.

In the new order, tilting first moves that point off the spin
axis. The spin now carries it round in a circle.

</details>

<details class="dl-answer"><summary>The 30° turn in NumPy</summary>

In [NumPy](tutorial:matrices-in-numpy), `@` turns all eight corners at
once, and adding a column moves them:

```python
import numpy as np

angle = np.radians(30)
rotation = np.array([[np.cos(angle), 0, np.sin(angle)],
                     [0, 1, 0],
                     [-np.sin(angle), 0, np.cos(angle)]])
moved = rotation @ np.array(cube) + np.array([[0], [0], [5]])
screen = moved[:2] / moved[2]
print(np.round(screen[:, 0], 3))
```

NumPy adds the column `[[0], [0], [5]]` to every column of the
rotated cube. Each corner moves five units along $z$. Then
`moved[:2] / moved[2]` divides each $x$ and $y$ by its own depth.
The cell prints `[-0.295 -0.216]`, the screen coordinates of
corner 0 rounded to three decimal places.

</details>

## Your world

Would you like to design a tower for a starship or explore how
a flat letter looks from different angles? Both challenges use
`rotate_y` and `multiply` from earlier on this page.

<div class="dl-world" data-world="starships">

Imagine a communications tower on the deck of a starship.
How many corners and edges will you need for its wireframe?

The tower has a square base one unit wide, centred on the $y$
axis. Its walls run from $y = -2$ to $y = 1$. The tip of the
roof is at $(0, 2.5, 0)$.

Try drawing the tower after a 30° turn about $y$ and a move
seven units along $z$. You could start with the walls and add
the roof once you have the walls in place.

```python exec
id: cube-your-world--starships
```

```hint
title: Joining the roof to the tower
One numbering uses 0 to 3 round the bottom, 4 to 7 round the top of
the tower, and 8 for the point. The edges are the two squares, the four
sides between them, and four lines from the top square to the point.
The function `draw_edges` uses the cube's `edges`. You can adapt
its loop for a `draw_shape` function that takes its own list.
```

```solution
import math

import matplotlib.pyplot as plt


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def transpose(m):
    rows, cols = len(m), len(m[0])
    return [[m[r][c] for r in range(rows)] for c in range(cols)]


def multiply(a, b):
    bt = transpose(b)
    return [[dot(row, col) for col in bt] for row in a]


def rotate_y(angle):
    cos_angle, sin_angle = math.cos(angle), math.sin(angle)
    return [[cos_angle, 0, sin_angle], [0, 1, 0], [-sin_angle, 0, cos_angle]]


spire = [
    [-0.5, 0.5, 0.5, -0.5, -0.5, 0.5, 0.5, -0.5, 0],
    [-2, -2, -2, -2, 1, 1, 1, 1, 2.5],
    [-0.5, -0.5, 0.5, 0.5, -0.5, -0.5, 0.5, 0.5, 0],
]
spire_edges = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4),
               (0, 4), (1, 5), (2, 6), (3, 7), (4, 8), (5, 8), (6, 8), (7, 8)]


def draw_shape(points, shape_edges, depth=7):
    xs, ys, zs = points
    for start, end in shape_edges:
        plt.plot([xs[start] / (zs[start] + depth), xs[end] / (zs[end] + depth)],
                 [ys[start] / (zs[start] + depth), ys[end] / (zs[end] + depth)], color="C0")
    plt.xlim(-0.6, 0.6)
    plt.ylim(-0.6, 0.6)
    plt.gca().set_aspect("equal")


plt.figure(figsize=(4, 4))
draw_shape(multiply(rotate_y(math.radians(30)), spire), spire_edges)
---
The two squares give us eight corners. The tip makes nine.
The tower has twelve edges before we join the four upper
corners to the tip, giving sixteen in all.

In `draw_shape`, adding 7 to each $z$ before dividing has the
same effect as moving the tower out after the turn. The tip
lies on the axis, so it stays directly above the centre of
the picture. That's one way to check the drawing at another angle.
```

</div>

<div class="dl-world" data-world="pixel-art">

Imagine the letter F painted on a flat card. The card turns
about a vertical line through its middle. Which side comes
closer to us as it turns from 0° to 90°?

The starter sets up the outline and joins the last corner back
to the first. It doesn't draw the card yet. Try drawing four
views at 0°, 30°, 60° and 90°, moving the card eight units
ahead after each turn.

```python exec
id: cube-your-world--pixel-art
outline = [(0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5)]
card = [[x - 1.5 for x, y in outline], [y - 2.5 for x, y in outline], [0] * len(outline)]
card_edges = [(k, (k + 1) % len(outline)) for k in range(len(outline))]
```

```hint
title: Drawing the outline
The cube's `draw_edges` uses the cube's own list of edges.
You can adapt its loop to use `card_edges` instead.

For each angle, `multiply(rotate_y(math.radians(degrees)), card)`
turns the points. Then `move` and `project` give you the screen
positions. Try `plt.subplots(1, 4)` for four pictures side by side.
```

```solution
import math

import matplotlib.pyplot as plt


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def transpose(m):
    rows, cols = len(m), len(m[0])
    return [[m[r][c] for r in range(rows)] for c in range(cols)]


def multiply(a, b):
    bt = transpose(b)
    return [[dot(row, col) for col in bt] for row in a]


def rotate_y(angle):
    cos_angle, sin_angle = math.cos(angle), math.sin(angle)
    return [[cos_angle, 0, sin_angle], [0, 1, 0], [-sin_angle, 0, cos_angle]]


outline = [(0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5)]
card = [[x - 1.5 for x, y in outline], [y - 2.5 for x, y in outline], [0] * len(outline)]
card_edges = [(k, (k + 1) % len(outline)) for k in range(len(outline))]

figure, frames = plt.subplots(1, 4, figsize=(10, 2.8))
for frame, degrees in zip(frames, [0, 30, 60, 90]):
    xs, ys, zs = multiply(rotate_y(math.radians(degrees)), card)
    plt.sca(frame)
    for start, end in card_edges:
        plt.plot([xs[start] / (zs[start] + 8), xs[end] / (zs[end] + 8)],
                 [ys[start] / (zs[start] + 8), ys[end] / (zs[end] + 8)], color="C0")
    frame.set_xlim(-0.4, 0.4)
    frame.set_ylim(-0.4, 0.4)
    frame.set_aspect("equal")
    frame.set_title(f"{degrees}°")
---
The right side comes towards us. Each corner starts at $z = 0$,
so the change in depth is `-sin_angle * x`. Positive $x$ gives
a smaller depth during this turn. The right end of the top bar
appears higher than the left.

At 90° we see the card edge on. The whole outline looks like
one vertical line. For a further test, try 180° in place of 90°.
Which way will the F face?
```

</div>

## Reflection

A sticker let us tell two identical outlines apart. Could you
choose a point on the cube that would stay put throughout the
spin? What would happen to that point if you moved the cube
first?

Every $3 \times 3$ matrix sends the column $(0, 0, 0)$ back to
zero. Yet `move(cube, 0, 0, 5)` takes the cube's centre from
the origin to $(0, 0, 5)$. How could we include that move in
a matrix calculation?

[Homogeneous coordinates and the projection matrix](tutorial:the-fourth-number)
introduces a fourth coordinate so we can combine turns and moves.

## Where to read more

Grant Sanderson (3Blue1Brown) (2016). *Essence of Linear Algebra,
Chapter 4: Matrix Multiplication as Composition.*
<https://www.youtube.com/watch?v=XkY2DOUCWMU>. This video shows why two
turns applied one after the other are one matrix, and why the one nearest the points
goes first.

O'Flaherty-Chan, G. (2026). *Divide by depth for instant 3D.*
<https://gabrieloc.com/2026/09/15/perspective.html>. This post draws,
live in a browser, the rotating cube that this tutorial's flip-book
copies on paper.

Hughes, J. F., van Dam, A., McGuire, M., Sklar, D. F., Foley, J. D.,
Feiner, S. K. and Akeley, K. (2013). *Computer Graphics: Principles and
Practice* (3rd ed.). Addison-Wesley. Its chapter on transformations in
three dimensions has every rotation matrix, and the reasons for the
signs.
