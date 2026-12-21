---
title: "Homogeneous coordinates and the projection matrix"
year: "2026-2027"
version: 2026.12.21.1
worlds:
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
covers:
  a-move-no-matrix-can-make:
    covers: [CMPS-LO4]
  one-more-row:
    covers: [CMPS-LO4]
  everything-in-one-matrix:
    covers: [CMPS-LO4]
  the-divide-as-a-matrix:
    covers: [CMPS-LO4]
  field-of-view:
    covers: [CMPS-LO4]
    touches: [MIT-4.6]
---

# Homogeneous coordinates and the projection matrix

Imagine sliding a cube two units to the right. Every corner
moves, but an arrow pointing from one corner to the next still
points the same way. How could one matrix tell the difference
between a position and a direction?

We'll add a fourth number to each column. That lets us combine
a move with a turn. Later, the same row will tell us what to
divide by to put each corner on screen.

The first cell sets up the cube, the drawing tools and the matrix
functions from [Turning a cube in 3D](tutorial:turning-a-cube).
Running it makes them available to the cells below. The first
picture comes after we've moved the cube.

```python exec
id: a-move-no-matrix-can-make-1
{{include: setup/cube.py}}
```

## A move no matrix can make

For our slide to work, the origin $(0, 0, 0)$ would have to
move to $(2, 0, 0)$. Let's try multiplying its column by a
$3 \times 3$ matrix. Which entry of `any_matrix` could you
change to get a 2 at the top of the result?

```python exec
id: a-move-no-matrix-can-make-2
origin = [[0], [0], [0]]
any_matrix = [[2, 7, 1], [-3, 5, 0], [4, 4, 4]]
print(multiply(any_matrix, origin))
```

The cell prints `[[0], [0], [0]]`. In the top row we get

$$2 \cdot 0 + 7 \cdot 0 + 1 \cdot 0 = 0.$$

Whatever numbers we put in that row, each one gets multiplied
by zero. The same goes for the other rows. A $3 \times 3$ matrix
acting on these three coordinates always leaves the origin
where it is.

Think of a wheel in a racing game. It turns about its axle, the
car carries it along the road and the camera follows the car.
Every point on the wheel goes through the same sequence of turns
and moves. If we could combine them in one matrix, we could work
it out once for the wheel and use it for all those points.

```question
id: a-move-no-matrix-can-make-3
type: multiple-choice
answer: 1

Which of these can a 3×3 matrix do to a cube centred on the origin?

- Turn it about its centre
  - A matrix turns points about the origin, and the cube's centre is at the origin.
- Slide it two units to the right
  - A matrix times the origin is always the origin, so the centre cannot move two units.
- Both of those
  - The turn is possible; the slide would move the origin, which a matrix never does.
```

## One more row

Let's write the origin as $(0, 0, 0, 1)$. The extra 1 gives
the last column of a larger matrix something to multiply by.
We call the fourth coordinate ***w***. Writing a point this way
is an example of using ***homogeneous coordinates***.

A **translation** moves every point by the same amount. In this
***translation matrix*** the last column tells us how far to
move along each axis.

$$T = \begin{bmatrix} 1 & 0 & 0 & d_x \\ 0 & 1 & 0 & d_y \\ 0 & 0 & 1 & d_z \\ 0 & 0 & 0 & 1 \end{bmatrix}$$

The top row gives $x + d_x w$. For a slide two units to the
right, $d_x = 2$ and both other offsets are zero.

- **A position.** The origin has $w = 1$. Its new $x$ coordinate
  is $0 + 2 \times 1 = 2$.
- **A direction.** A step to the right is $(1, 0, 0, 0)$.
  With $w = 0$, its first coordinate stays $1 + 2 \times 0 = 1$.
  Sliding the cube leaves the step between two corners unchanged.

The last row keeps $w$ unchanged, ready for another move.
In the next cell, `with_ones` gives each corner a fourth entry.
This time we'll move the cube five units ahead, along positive
$z$. Which of the two printed rows should change from `cube4`?

```python exec
id: one-more-row-1
def with_ones(points):
    return points + [[1] * len(points[0])]

def translation(dx, dy, dz):
    return [[1, 0, 0, dx],
            [0, 1, 0, dy],
            [0, 0, 1, dz],
            [0, 0, 0, 1]]

cube4 = with_ones(cube)
shifted = multiply(translation(0, 0, 5), cube4)
print("z row:  ", shifted[2])
print("ones row:", shifted[3])
```

The depths change from $-1$ and $1$ to $4$ and $6$. The last
row still contains eight ones. Each column now describes one
corner in front of the camera.

`shifted[:3]` gives `draw` the three rows it expects. Because
every $w$ is still 1, we can read the positions straight from
those rows.

```python exec
id: one-more-row-2
draw(shifted[:3])
```

### Your turn

To combine the move and the turn we need both matrices to have
the same shape. The setup cell gives us `rotate_y(angle)`, a
$3 \times 3$ rotation. How could we use it to build a
function called `rotation_y(angle)` that returns a
$4 \times 4$ matrix?

The first three rows should turn the point without shifting it. The last row should leave $w$ alone. The cases below let
you check the result at zero and at a quarter turn.

```python exec
id: one-more-row-3
hint: Take each row of rotate_y(angle) and add a 0 on the end, then add the row [0, 0, 0, 1].
# Your rotation_y(angle), a 4x4 matrix
```

```inputs
rotation_y(0)
rotation_y(math.radians(90))     # 6e-17 is 0, apart from rounding
```

```solution
def rotation_y(angle):
    rows = [row + [0] for row in rotate_y(angle)]
    return rows + [[0, 0, 0, 1]]
```

The next cell uses your definition of `rotation_y`. If you're
using the worked solution, you can copy it into the cell above
and run it there. **Compare with a solution** runs the example
in a separate copy.

What should Python print if a turn through zero leaves every
corner where it started?

```python exec
id: one-more-row-4
print(multiply(rotation_y(0), cube4) == cube4)
```

`True` means that the two lists agree. A function that always
returns the identity matrix would also pass this test. That's
a reason to try the quarter turn as well.

## Everything in one matrix

Let's turn the cube 30° on the spot and then move it five
units ahead. In `place` the matrix nearest the points acts
first, so the turn goes on the right. The result of applying
`place` to `cube4` contains all eight new positions.

```python exec
id: everything-in-one-matrix-1
place = multiply(translation(0, 0, 5), rotation_y(math.radians(30)))
draw(multiply(place, cube4)[:3])
```

The centre is now at $(0, 0, 5)$. What if we move the cube
first and then turn it about the camera?

The next cell uses 15° so the drawing fits. For a comparison
at the same angle, you could try 15° above as well. Returning
`place` to 30° afterwards will match the later pictures.

```python exec
id: everything-in-one-matrix-2
swing = multiply(rotation_y(math.radians(15)), translation(0, 0, 5))
draw(multiply(swing, cube4)[:3])
```

The centre swings to the right because it's now five units
from the axis when the turn begins.

### Your turn

Try drawing four views of `swing` at 0°, 30°, 60° and 90°.
You can start with `plt.subplots(1, 4)` and use `plt.sca(frame)`
to choose where to draw each view, as in the
[flip-book](tutorial:turning-a-cube#a-flip-book).

Before running the loop, picture where the cube will be at
90°. If you see lines across the middle of the picture, how
could you check whether the cube really came back into view?

```python exec
id: everything-in-one-matrix-3
hint: Build swing inside the loop. If points = multiply(swing, cube4), try printing points[2] before calling draw(points[:3]). Which depths are negative?
```

<details class="dl-answer"><summary>Why the lines come back</summary>

With the usual limits of −0.6 to 0.6, part of the cube is
already outside the picture at 30°. At 60° the whole cube is
off to the right. That frame is blank.

At 90° the corners are still to our right, but four have depth
1 and four have depth −1, apart from rounding. Dividing by a
negative depth puts the corners behind us on the left of the
drawing. The code joins them to corners on the right. Those
crossing lines come from drawing edges through the camera's
plane without first cutting them at a safe depth.

</details>

For a different orbit, imagine a point starting two units to
the right of the origin. How could you make it circle a centre
five units ahead, like the [ball in orbit](tutorial:a-ball-in-orbit#a-ball-in-orbit)?

<details class="dl-hint"><summary>Choosing the centre of the orbit</summary>

Try turning the point **before** moving the whole circle
forward, as in `place`. A point at the origin would stay on
the spin axis, so the starting offset matters.

To follow the earlier ball exactly, start at $(2, -0.8, 0, 1)$.
Use `rotation_y(-angle)` so the ball moves away from us first,
then `translation(0, 0, 5)`. A quarter turn should give depth 7.

</details>

## The divide as a matrix

A matrix can prepare the
[perspective divide](tutorial:a-point-on-the-screen#why-dividing-works).
The division itself is a separate step. Here's a
***projection matrix*** that copies the depth into the fourth row
of our result.

$$P = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}$$

Let's follow the point $(2, 1, 4, 1)$.

1. Multiplying by $P$ gives $(2, 1, 4, 4)$. The bottom row has
   picked out the depth, so $w$ is now 4.
2. Dividing all four entries by 4 gives $(0.5, 0.25, 1, 1)$.
   We need only the first two for the drawing.

The two columns $(2, 1, 4, 4)$ and $(0.5, 0.25, 1, 1)$
represent the same projected point. Scaling all four entries
by the same non-zero factor leaves their ratios to $w$
unchanged. When $w$ is zero we can't take those ratios.

`divide_by_w` uses `zip` to pair each $x$ and $y$ with the
$w$ from the same column. It returns just the two screen rows.
The next cell compares this route with `project` on the same
cube. Where would you look in the output to check corner 0?

```python exec
id: the-divide-as-a-matrix-1
simple_projection = [[1, 0, 0, 0],
                     [0, 1, 0, 0],
                     [0, 0, 1, 0],
                     [0, 0, 1, 0]]

def divide_by_w(points):
    xs, ys, zs, ws = points
    return [[x / w for x, w in zip(xs, ws)], [y / w for y, w in zip(ys, ws)]]

on_screen = divide_by_w(multiply(simple_projection, shifted))
print(on_screen)
print(project(shifted[:3]))
```

Both printouts start each row with `-0.25`. Corner 0 was at
$(-1, -1, 4)$ after the move. Both methods divide its first
two coordinates by 4.

Now we can combine the projection with `place`, so the cube
turns as well. Where does the division happen in the next cell?

```python exec
id: the-divide-as-a-matrix-2
camera = multiply(simple_projection, place)
draw_edges(divide_by_w(multiply(camera, cube4)))
```

The matrix `camera` combines the turn, the move and the
projection for this cube. The call to `divide_by_w` still
comes **after** the multiplication. Then `draw_edges` joins
the corners on screen.

## Field of view

Suppose we want more of the scene to fit in the picture
without moving the camera. We could widen the ***field of view***,
the angle from one edge of the picture to the opposite edge
as seen from the camera.

For our square picture we use the same scale $f$ across and up.
At depth 1, the distance from the centre to one side of the
view is the tangent of half the angle. To make that side land
at 1 on screen, we use the reciprocal.

$$f = \frac{1}{\tan(\text{fov} / 2)}$$

At 90° the scale is 1. Which of the other angles below would
make the cube look bigger? `math.radians` converts the angle
from degrees before `math.tan` takes the tangent.

```python exec
id: field-of-view-1
for fov in [30, 60, 90, 120]:
    f = 1 / math.tan(math.radians(fov) / 2)
    print(f"{fov} degrees: f = {f:.2f}")
```

At 30° the scale is about 3.73. At 120° it's about 0.58.
The wider view fits more in by drawing the cube smaller.

There's another reason to change our projection. With
`simple_projection`, dividing the third entry by the fourth
gives $z/z = 1$ for every point ahead of us. If two surfaces
cover the same part of the picture, we've lost the information
that would tell us which is nearer.

Let's keep a depth we can compare. The
[near plane](tutorial:a-ball-in-orbit#through-the-camera)
sets the closest depth we want to draw. The ***far plane*** sets
the furthest. Our convention gives the near plane a converted
depth of $-1$ and the far plane a converted depth of $1$.

The new matrix uses $f$ in the first two rows and two numbers
in the third, $a$ for `depth_scale` and $b$ for `depth_shift`.

$$P = \begin{bmatrix} f & 0 & 0 & 0 \\ 0 & f & 0 & 0 \\ 0 & 0 & a & b \\ 0 & 0 & 1 & 0 \end{bmatrix}$$

For a point at depth $z$ with $w = 1$, the last two entries
become $az + b$ and $z$. The loop below divides the third
entry by the fourth. How much does the result change when
depth doubles from 1 to 2? How about from 10 to 20?

```python exec
id: field-of-view-2
def projection(fov_degrees, near, far):
    f = 1 / math.tan(math.radians(fov_degrees) / 2)
    depth_scale = (far + near) / (far - near)
    depth_shift = -2 * far * near / (far - near)
    return [[f, 0, 0, 0],
            [0, f, 0, 0],
            [0, 0, depth_scale, depth_shift],
            [0, 0, 1, 0]]

for depth in [1, 2, 5, 10, 20]:
    point = multiply(projection(60, near=1, far=20), [[0], [0], [depth], [1]])
    x, y, z, w = [row[0] for row in point]
    print(f"depth {depth:2} -> {z / w:.3f}")
```

Depths 1 and 20 give `-1.000` and `1.000`. The two doublings
use very different amounts of the available range.

- From 1 to 2, the result goes from `-1.000` to `0.053`,
  a change of about 1.053.
- From 10 to 20, it goes from `0.895` to `1.000`,
  a change of about 0.105.

A renderer can use these depths to decide which surface to
show. Cutting away the parts outside the view is another step,
called ***clipping***. Our wireframe code draws all the edges.
It doesn't clip them at the near or far plane, or hide one
surface behind another.

For a check, try adding `21` to the list of depths. The loop
will print a value above 1. The matrix gives us information
we could use to reject that point. It doesn't remove it.
At depth zero, dividing by $w$ here would raise
`ZeroDivisionError`.

The next cell keeps the cube in the same place for both views.
With the edges of the screen at −1 and 1, which view leaves
more room for another cube?

```python exec
id: field-of-view-3
figure, frames = plt.subplots(1, 2, figsize=(8, 4))
for frame, fov in zip(frames, [100, 40]):
    camera = multiply(projection(fov, near=1, far=20), place)
    plt.sca(frame)
    draw_edges(divide_by_w(multiply(camera, cube4)), limit=1)
    frame.set_title(f"field of view {fov}°")
```

The 100° view leaves more space around the cube. At 40° the
same cube fills most of the picture.

<details class="dl-answer"><summary>Comparing projection matrices in other examples</summary>

Our camera looks along positive $z$, so we copy $z$ into $w$.
For a camera looking along negative $z$, a point in front has
a negative $z$ coordinate. You may see a last row that uses
$-z$ for $w$ instead.

You may also see the horizontal scale divided by the ratio of
the picture's width to its height. That keeps a circle facing
the camera round on a wide screen. Our square pictures have
a ratio of 1.

</details>

### Your turn

Moving the near plane closer lets us include objects nearer
the camera. What does that cost us at the far end of the view?

Try the loop that prints converted depths with
`projection(60, near=0.01, far=100)`. Compare the results for
10 and 20 with the first run. For a closer look at which setting
matters most, you could change just one limit at a time.

```python exec
id: field-of-view-4
hint: Copy the loop beginning with for depth in [1, 2, 5, 10, 20]. Change the call to projection inside that loop. The two-picture cell uses a different loop.
```

<details class="dl-answer"><summary>Checking the new limits</summary>

In order, the five results are `0.980`, `0.990`, `0.996`,
`0.998` and `0.999`. By depth 1 we've already used about 99%
of the range from −1 to 1. Depths 10 and 20 now differ by
only about 0.001. With limited precision, two distant surfaces
close together can be harder to tell apart.

</details>

<details class="dl-answer"><summary>Projecting the cube in NumPy</summary>

In [NumPy](tutorial:matrices-in-numpy) we can use `@` for
matrix multiplication. Here `place` already combines a turn
and a move. The code adds a 60° field of view.

```python
import numpy as np

cube4_array = np.array(cube4, dtype=float)
camera_array = np.array(projection(60, near=1, far=20)) @ np.array(place)
out = camera_array @ cube4_array
screen = out[:2] / out[3]
print(out.shape, screen.shape)
```

The cell prints `(4, 8) (2, 8)`. There are eight corners in
both arrays. The four rows of `out` hold the results of the
matrix multiplication. Dividing the first two rows by the
fourth gives two rows of screen coordinates.

</details>

## Your world

How could we use one cube several times in the same picture?
You can arrange parts of a starship or follow a planet round
a star. Both challenges use `cube4`, `rotation_y` and the
projection tools from this page.

<div class="dl-world" data-world="starships">

Three towers stand in a line across a starship's deck.
We'll model each one with a cube. Their centres are three
units apart at depth 10. The middle tower faces us corner first.

Try drawing all three in one view. How could you turn just
the middle tower through 45° while keeping its centre in line
with the other two?

```python exec
id: fourth-your-world--starships
```

```hint
title: One lens for three towers
Try `lens = projection(60, near=1, far=30)`. The three
$x$ positions are −3, 0 and 3. For each tower, what order
of turn and translation keeps its centre where you want it?

You can combine `lens` with the tower's matrix, multiply
by `cube4` and pass the result to `divide_by_w`. Calling
`draw_edges` with `limit=1` keeps the same scale for all three.
```

```solution
{{include: setup/cube.py}}


def with_ones(points):
    return points + [[1] * len(points[0])]


def translation(dx, dy, dz):
    return [[1, 0, 0, dx], [0, 1, 0, dy], [0, 0, 1, dz], [0, 0, 0, 1]]


def rotation_y(angle):
    rows = [row + [0] for row in rotate_y(angle)]
    return rows + [[0, 0, 0, 1]]


def projection(fov_degrees, near, far):
    f = 1 / math.tan(math.radians(fov_degrees) / 2)
    return [[f, 0, 0, 0], [0, f, 0, 0],
            [0, 0, (far + near) / (far - near), -2 * far * near / (far - near)],
            [0, 0, 1, 0]]


def divide_by_w(points):
    xs, ys, zs, ws = points
    return [[x / w for x, w in zip(xs, ws)], [y / w for y, w in zip(ys, ws)]]


cube4 = with_ones(cube)
lens = projection(60, near=1, far=30)
plt.figure(figsize=(5, 5))
for x, degrees in [(-3, 0), (0, 45), (3, 0)]:
    tower = multiply(translation(x, 0, 10), rotation_y(math.radians(degrees)))
    draw_edges(divide_by_w(multiply(multiply(lens, tower), cube4)), limit=1)
---
The loop turns each tower about its own centre before moving
it onto the deck. For the middle tower, the turn leaves the
origin fixed. The translation then puts its centre at
$(0, 0, 10)$. The same lens projects all three towers.
```

</div>

<div class="dl-world" data-world="space-scenes">

A planet circles a star at a distance of four units. Let's
use a cube for each body and draw the planet at four moments
in one picture. It starts to the right of the star, then
moves a quarter turn between drawings.

You could start with the star at the origin and move the planet
four units to the right before turning it about the $y$ axis.
To see the orbit from above, tilt the whole system by −30°
about $x$ and then move it 14 units ahead.

Where would you expect the largest image of the planet to
appear? Try drawing all four positions with the same lens.

```python exec
id: fourth-your-world--space-scenes
```

```hint
title: Moving the system together
You can build `rotation_x` from `rotate_x` in the same way
you built `rotation_y`. Let `system` combine the tilt and
the move forward. That's enough to place the star.

For the planet, try `multiply(rotation_y(angle), translation(4, 0, 0))`
first. Apply `system` to that result. A lens such as
`projection(60, near=1, far=30)` can then project both bodies.
```

```solution
{{include: setup/cube.py}}


def with_ones(points):
    return points + [[1] * len(points[0])]


def translation(dx, dy, dz):
    return [[1, 0, 0, dx], [0, 1, 0, dy], [0, 0, 1, dz], [0, 0, 0, 1]]


def rotation_y(angle):
    rows = [row + [0] for row in rotate_y(angle)]
    return rows + [[0, 0, 0, 1]]


def projection(fov_degrees, near, far):
    f = 1 / math.tan(math.radians(fov_degrees) / 2)
    return [[f, 0, 0, 0], [0, f, 0, 0],
            [0, 0, (far + near) / (far - near), -2 * far * near / (far - near)],
            [0, 0, 1, 0]]


def rotation_x(angle):
    rows = [row + [0] for row in rotate_x(angle)]
    return rows + [[0, 0, 0, 1]]


def divide_by_w(points):
    xs, ys, zs, ws = points
    return [[x / w for x, w in zip(xs, ws)], [y / w for y, w in zip(ys, ws)]]


cube4 = with_ones(cube)
lens = projection(60, near=1, far=30)
system = multiply(translation(0, 0, 14), rotation_x(math.radians(-30)))
plt.figure(figsize=(5, 5))
draw_edges(divide_by_w(multiply(multiply(lens, system), cube4)), color="C1", limit=1)
for turn in [0, 0.25, 0.5, 0.75]:
    planet = multiply(system, multiply(rotation_y(turn * 2 * math.pi), translation(4, 0, 0)))
    draw_edges(divide_by_w(multiply(multiply(lens, planet), cube4)), limit=1)
---
The planet starts on the right. A quarter turn brings it to
the near side. The tilt puts its centre two units below the
star and the smaller depth makes it look largest here.

At half a turn it's on the left. At three quarters it's on
the far side, higher and smaller. The outlines overlap because
we draw every edge, including those a solid star would hide.

If you swap the planet's first move and turn, where will its
centre be in each of the four drawings?
```

</div>

## Reflection

Suppose two points at different depths land on the same spot
on screen. Which rows would you keep if you wanted to decide
which point to draw? At what step does `divide_by_w` leave
that information behind?

You can take the idea of
[combining matrices](tutorial:multiplying-grids) into
[Make it: your own scene](tutorial:your-own-scene).
For a different way to explore perspective,
[An orbit in pure CSS](tutorial:an-orbit-in-css) uses the
browser's `perspective` property to show a ball circling a sun.

## Where to read more

O'Flaherty-Chan, G. (2026). *Divide by depth for instant 3D.*
<https://gabrieloc.com/2026/09/15/perspective.html>. This tutorial
builds to the matrix at the end of this post. The post also gives a
clear answer to the question "what is the extra 1 for?".

Scratchapixel. *The Perspective and Orthographic Projection Matrix.*
<https://www.scratchapixel.com/lessons/3d-basic-rendering/perspective-and-orthographic-projection-matrix/>.
This lesson derives every entry of the matrix in Field of view from the
near plane, the far plane and the field of view, one at a time.

Grant Sanderson (3Blue1Brown) (2016). *Essence of Linear Algebra,
Chapter 4: Matrix Multiplication as Composition.*
<https://www.youtube.com/watch?v=XkY2DOUCWMU>. This video shows how to combine a sequence of transformations
by multiplying their matrices.

Josh's Channel (2022). *In Video Games, The Player Never Moves.*
<https://www.youtube.com/watch?v=wiYTxjJjfxs>. This video explores how moving
the world relative to a player can give the impression of a moving
camera. It ends with homogeneous coordinates.
