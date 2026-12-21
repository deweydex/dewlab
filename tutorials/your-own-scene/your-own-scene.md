---
title: "Make it: your own scene"
year: "2026-2027"
version: 2026.12.21.1
worlds:
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Make it: your own scene

What makes a shape recognisable when we turn it? A letter might
be easy to read from the front and almost disappear from the side.

Let's design a **wireframe**, a drawing made of points joined by
straight lines, and choose a view that shows what matters in it.
One shape and a view you're happy with make a complete project.
You can also build a scene from copies or take the camera through it.

## The tools

The first cell sets up the tools for the rest of the page. Once
you've run it, you can go straight to the pyramid and come back to
this list as you need it.

```python exec
id: your-own-scene-tools
{{include: setup/graphics/scene.py}}
```

- `translation` moves a shape and `scaling` changes its size.
  `rotation_x`, `rotation_y` and `rotation_z` turn it about the axes
  through the origin, $(0, 0, 0)$. The angles are in radians, so
  `math.radians(30)` gives a turn of 30°.
- `projection(60)` gives the camera a 60° field of view. A larger
  angle takes in more of the scene.
- `chain(a, b, c)` combines the matrices. They act from right to
  left, starting with `c`.
- `place(shape, matrix)` makes a copy with new positions for the
  points. The same edges still join them.
- `combine([shape1, shape2])` puts the points together and adjusts
  the numbers in each pair so the edges still join the same corners.
- `draw_wireframe(shape, camera)` draws the view. If either end of
  an edge has a depth of less than 0.1 in the camera's view, the
  whole edge is left out.

## A first step

The pyramid has a square base and a tip. Python stores the shape
as a pair, `(points, edges)`. Each **column** of the three rows
gives one point's $x$, $y$ and $z$ coordinates.

Counting from 0, the last column is point 4. Reading down gives
$(0, 2, 0)$, the tip. The edge `(0, 4)` joins one corner of the
base to that tip.

```python exec
id: a-first-step-1
pyramid = (
    [[-1, 1, 1, -1, 0],     # x
     [0, 0, 0, 0, 2],       # y
     [-1, -1, 1, 1, 0]],    # z
    [(0, 1), (1, 2), (2, 3), (3, 0),
     (0, 4), (1, 4), (2, 4), (3, 4)],
)
camera = chain(projection(60), translation(0, -0.5, 7),
               rotation_x(math.radians(-20)), rotation_y(math.radians(30)))

plt.figure(figsize=(4, 4))
draw_wireframe(pyramid, camera)
```

Once you've seen the pyramid, try changing the last value in the
`y` row from `2` to `3`. Before running it again, pick out the edges you
expect to change. Afterwards, see how the pairs account for
which lines changed and which stayed put.

The camera gives us another way to change the picture. Reading
from the right, we turn the pyramid 30° about the $y$ axis, tilt
it by −20° about $x$, then move it down half a unit and 7 units
away before projecting it. A different tilt can reveal more of
the base without changing a single point in `pyramid`.

## Make it yours

You could adapt the drawing in your world or start with a sketch
of your own. On squared paper, it helps to number the corners from
0 and write a pair of numbers beside each line. Each corner needs
one entry in each of the three rows.

As you compare the picture with your sketch, look for a feature
you wanted to stand out. If a line seems to be missing, a small
turn can tell you whether it lines up with another edge.

<div class="dl-world" data-world="starships">

A lighthouse could guide a starship to a landing pad. Four corners
mark the base of the tower, four more mark its narrower top and
another four form the top of the lamp room. Point 12 is the tip
of the roof.

```python exec
id: make-it-yours-1--starships
lighthouse = (
    [[-1, 1, 1, -1, -0.6, 0.6, 0.6, -0.6, -0.7, 0.7, 0.7, -0.7, 0],
     [0, 0, 0, 0, 4, 4, 4, 4, 4.6, 4.6, 4.6, 4.6, 5.4],
     [-1, -1, 1, 1, -0.6, -0.6, 0.6, 0.6, -0.7, -0.7, 0.7, 0.7, 0]],
    [(0, 1), (1, 2), (2, 3), (3, 0),            # the base
     (4, 5), (5, 6), (6, 7), (7, 4),            # the top of the tower
     (0, 4), (1, 5), (2, 6), (3, 7),            # the tower's sides
     (8, 9), (9, 10), (10, 11), (11, 8),        # the lamp room
     (4, 8), (5, 9), (6, 10), (7, 11),
     (8, 12), (9, 12), (10, 12), (11, 12)],     # the roof
)
camera = chain(projection(60), translation(0, -2.5, 10))
plt.figure(figsize=(4, 4))
draw_wireframe(lighthouse, camera)
```

For a steeper roof, try changing `5.4` to `6.4` in the `y` row.
Which part of the beacon would you change to make it distinctive from a distance?
You can test the design by increasing the `10` in `translation`
to move the tower further away.

For the three copies below, you can add
`small = place(lighthouse, scaling(0.8))` before the loop
to leave space between the copies.

</div>

<div class="dl-world" data-world="space-scenes">

In this solar system the star and the planets share a shape.
Each is an **octahedron**, like two square pyramids joined at the
base. An orbit looks round from above, though we draw it with
36 straight edges. At the last point, `(k + 1) % corners` takes
us back to point 0 to close the ring.

```python exec
id: make-it-yours-1--space-scenes
def orbit(radius, corners=36):
    xs = [radius * math.cos(2 * math.pi * k / corners) for k in range(corners)]
    zs = [radius * math.sin(2 * math.pi * k / corners) for k in range(corners)]
    edges = [(k, (k + 1) % corners) for k in range(corners)]
    return [xs, [0] * corners, zs], edges


def body(size):
    s = size
    points = [[s, -s, 0, 0, 0, 0], [0, 0, s, -s, 0, 0], [0, 0, 0, 0, s, -s]]
    edges = [(0, 2), (0, 3), (0, 4), (0, 5), (1, 2), (1, 3), (1, 4), (1, 5),
             (2, 4), (4, 3), (3, 5), (5, 2)]
    return points, edges


system = combine([
    body(0.8),
    orbit(3), place(body(0.3), translation(3, 0, 0)),
    orbit(5), place(body(0.4), chain(rotation_y(math.radians(120)), translation(5, 0, 0))),
])
camera = chain(projection(60), translation(0, 0, 14), rotation_x(math.radians(-25)))
plt.figure(figsize=(4, 4))
draw_wireframe(system, camera)
```

The outer planet starts 5 units from the star along the positive
$x$ axis. A turn of 120° takes it a third of the way round the
orbit. Where would a 90° turn put it? Once you've tried it,
compare the view with the tilt at −25° and at 0°. What happens
to the two rings when we look at them edge on?

For a further challenge, give the inner planet a moon. How could
you vary the moon's angle while keeping it the same distance from
the planet at `(3, 0, 0)`? The order of the moves matters here.

For the three copies below, you can add
`small = place(system, scaling(0.2))` before the loop
to leave space between the copies.

</div>

<div class="dl-world" data-world="pixel-art">

Let's give a flat letter F some depth. Each pair in `outline` is
a corner on a square grid. To **extrude** it, we make
a second F one unit behind the first and join matching corners.
We can see through the letter because we're drawing only the edges.

```python exec
id: make-it-yours-1--pixel-art
outline = [(0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5)]


def extrude(outline, depth=1):
    """A flat outline made solid: a front copy, a back copy, and edges between."""
    n = len(outline)
    xs = [x for x, y in outline] * 2
    ys = [y for x, y in outline] * 2
    zs = [0] * n + [depth] * n
    edges = [(k, (k + 1) % n) for k in range(n)]
    edges = edges + [(n + k, n + (k + 1) % n) for k in range(n)]
    edges = edges + [(k, n + k) for k in range(n)]
    return [xs, ys, zs], edges


letter_f = extrude(outline)
camera = chain(projection(60), translation(-1.5, -2.5, 10), rotation_y(math.radians(30)))
plt.figure(figsize=(4, 4))
draw_wireframe(letter_f, camera)
```

With `extrude(outline, depth=2)`, which lines would you expect to
grow longer in the picture? Try looking straight at the F as well
by changing the 30° turn to 0°.

For your own outline, a block letter like L or T has a single
boundary to follow. The code joins the last point back to the
first, so you only need to list the starting point once.

For the three copies below, you can add
`small = place(letter_f, scaling(0.5))` before the loop
to leave space between the copies.

</div>

### A scene of three copies

To explore how the order of two moves affects a scene, let's start
with the pyramid from **A first step**. Running that cell first
gives us `pyramid`. The loop below turns three copies through 0°,
30° and 60° about the $y$ axis, then moves them into a row.

```python exec
id: a-scene-of-three-copies-1
copies = []
for number, x in enumerate([-3, 0, 3]):
    turn = rotation_y(math.radians(30 * number))
    copies.append(place(pyramid, chain(translation(x, 0, 0), turn)))
scene = combine(copies)

camera = chain(projection(60), translation(0, -1.5, 10))
plt.figure(figsize=(4, 4))
draw_wireframe(scene, camera)
```

Before swapping `turn` and `translation(x, 0, 0)` inside `chain`,
predict which copies will move to a new position. Run the scene
again and compare the bases. For the left copy the turn is zero.
For the middle one the move is zero. What path does the centre of
the right-hand base follow when we move it **before** we turn it?

With the original order back in place, try `projection(30)` and
`projection(100)`. One view cuts off part of the row. The other
leaves room around it. Which angle would you choose to show all
three shapes and still see the detail?

To see your own design in the row, run its cell and replace
`pyramid` in `place(pyramid, ...)` with your shape's name.
If you used the scaling suggestion above, that name is `small`.

### Something more

Each example below uses the three-copy scene. After a change to
your shape, run its cell and then the copies cell again to update
`scene` and `camera`. You can paste any one example into the empty
cell below the three headings. For an animation, leave
`FuncAnimation(...)` as the last line so Dewlab can display it.

<details class="dl-hint"><summary>A turntable</summary>

The entire row turns about the $y$ axis through the origin.
At what point in the turn will the three pyramids overlap
in the picture? The rotation comes last in `chain` so it acts
before we move the scene away from the camera.

```python
from matplotlib.animation import FuncAnimation

figure = plt.figure(figsize=(4, 4))


def draw_step(step):
    plt.cla()
    spin = rotation_y(2 * math.pi * step / 36)
    draw_wireframe(scene, chain(projection(60), translation(0, -1.5, 10), spin))


FuncAnimation(figure, draw_step, frames=36, interval=80)
```

`plt.cla()` clears the previous drawing. With 36 frames in a
full turn, the angle changes by 10° each time.

</details>

<details class="dl-hint"><summary>A camera that flies</summary>

For this example, include `from matplotlib.animation import FuncAnimation`
as the first line in the empty cell, then paste the code below it.

The camera starts at `(0, 1, -14)` and travels forward 0.4 units
per frame. We get that view by moving the scene in the opposite
direction. That's why the translation uses `-1` and `-z`.

```python
figure = plt.figure(figsize=(4, 4))


def draw_step(step):
    plt.cla()
    z = -14 + step * 0.4
    draw_wireframe(scene, chain(projection(70), translation(0, -1, -z)))


FuncAnimation(figure, draw_step, frames=40, interval=80)
```

With the pyramids, the last few frames are empty. Some lines
pass out of the frame. Others disappear as soon as one end gets
too close to the camera. Where would you stop the flight for a
last look at the middle pyramid?

As a further challenge, could you keep the left pyramid in view
by turning the camera? A turn of the camera means an opposite
turn of the scene, after `translation` and before `projection`.

</details>

<details class="dl-hint"><summary>Near lines in front</summary>

We can suggest distance by drawing nearby lines thicker and
darker. For each edge, the code averages the depths ($w$) of
its two ends. It draws the edges with the largest averages first.

Try this with the original row of pyramids at 60°. Compare the
front and back edges of one base with the ordinary wireframe.

```python
def draw_by_depth(shape, camera, near=0.1):
    points, edges = shape
    xs, ys, zs, ws = multiply(camera, with_ones(points))
    visible = [(start, end) for start, end in edges if ws[start] >= near and ws[end] >= near]
    visible.sort(key=lambda edge: -(ws[edge[0]] + ws[edge[1]]) / 2)
    nearest = min(ws[start] for start, end in visible)
    for start, end in visible:
        depth = (ws[start] + ws[end]) / 2
        strength = nearest / depth
        plt.plot([xs[start] / ws[start], xs[end] / ws[end]],
                 [ys[start] / ws[start], ys[end] / ws[end]],
                 color=(0, 0, 0, strength), linewidth=3 * strength)
    plt.xlim(-1, 1)
    plt.ylim(-1, 1)
    plt.gca().set_aspect("equal")


plt.figure(figsize=(4, 4))
draw_by_depth(scene, camera)
```

Drawing from far to near is called the *painter's algorithm*.
Here every line is black, so the thickness and shading give us
clues to depth. The lines at the back still show through.
An average for a whole edge can also be misleading at a crossing.

This example has two limits. With no edges left to draw, `min`
has no value to choose. It also checks only the start of each
edge for `nearest`. On a different shape that can make `strength`
greater than 1, outside the range allowed for opacity.

</details>

```python exec
id: something-more-1
```

## On your own, or in a group

**On your own**, you might show the same shape from two angles
and choose the view that best brings out a feature of your design.

**In a group**, you could each design one part of a scene. It
helps to agree what one unit represents and where the ground is,
say $y = 0$. Once the shapes have different names and their cells
have run on the same page, `combine` can bring them together.
A shared view will show whether the parts fit.

## Looking back

If you were showing someone your drawing, which decision would
you point out? You could trace a line back to its two points,
show how a change of view revealed a detail, or explain a
surprise when you changed the order of two moves.
