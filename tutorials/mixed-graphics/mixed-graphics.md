---
title: "Mixed problems: computer graphics"
practice_across:
  - a-point-on-the-screen
  - a-ball-in-orbit
  - turning-a-cube
  - the-fourth-number
  - your-own-scene
year: "2026-2027"
version: 2026.12.28.1
worlds:
  starships: Which corners set the width of a ship as it moves away?
  space-scenes: Four moons in orbit. How many dots will we see?
  pixel-art: Compare the two edges of a sprite as one moves away.
---

# Mixed problems: computer graphics

Could two stars look like one? A single view can hide the distance
between them. We’ll use a second view to see what the first one missed.

The first cell sets up the tools from [Make it: your own scene](tutorial:your-own-scene)
and adds `project`. Once you’ve run the cell, you can follow the stars,
repair a broken turn or explore the width of a shape in your world.

Our camera looks along the positive $z$ axis. The centre of the picture
is $(0,0)$. For a point in front of the camera, `project` gives two
screen coordinates. You can use `print` in a blank cell to see the
numbers without drawing a picture.

```python exec
id: mixed-graphics-tools
{{include: setup/graphics/scene.py}}


def project(x, y, z):
    return x / z, y / z
```

## 1.

With the camera at the origin, a star in our model is at $(4,2,8)$.
Where will the star appear on screen?

Now compare two other positions, $(4,2,16)$ and $(8,4,16)$. Both
have twice the original depth. Which would put a second star in
exactly the same spot on screen as the first?

```python exec
id: mixed-graphics-star
```

<details class="dl-hint"><summary>Following a line of sight</summary>

You could start with `print(project(4, 2, 8))`. What happens to
$x/z$ and $y/z$ if all three coordinates double?

</details>

<details class="dl-answer"><summary>Comparing the three positions</summary>

The first star appears at $(4/8,2/8)=(0.5,0.25)$.

- At $(4,2,16)$, only the depth doubles. The screen coordinates
  halve to $(0.25,0.125)$.
- At $(8,4,16)$, all three coordinates double. The star is twice
  as far from the camera along the same line of sight. Both ratios
  stay the same, so the two stars line up at $(0.5,0.25)$.

</details>

## 2.

Let’s try a single point at $(2,1,2)$ while the camera steps
backwards. Each line of output gives the camera’s $z$ coordinate
followed by the point’s horizontal position on screen.

```python exec
id: mixed-graphics-stepping-back
def project_from(point, camera):
    x, y, z = point
    camera_x, camera_y, camera_z = camera
    depth = z - camera_z
    return (x - camera_x) / depth, (y - camera_y) / depth


for camera_z in [0, -2, -6]:
    print(camera_z, project_from((2, 1, 2), (0, 0, camera_z))[0])
```

```predict
type: number

The point is at $(2, 1, 2)$. What is its screen $x$ when the camera
stands at $z = -6$?
```

How does the point’s distance from the centre of the picture change
as the camera steps back?

<details class="dl-answer"><summary>Reading the last line</summary>

The last line reads `-6 0.25`. The point is now $2-(-6)=8$ units
ahead, so its horizontal position is $2/8=0.25$. The horizontal offset
from the centre has fallen to a quarter of its original value.
The vertical offset shrinks in the same proportion, so the distance
from the centre falls to a quarter too.

</details>

**A second view.** Let’s go back to the two stars that lined up in
problem 1. Suppose the camera moves two units to the right instead.
Which star will appear to shift further? After running the loop,
you can try `print(project_from((4, 2, 8), (2, 0, 0)))` in the
blank cell in problem 1, then
try the same camera position with `(8, 4, 16)`.

<details class="dl-answer"><summary>What the sideways step reveals</summary>

The nearer star moves from screen $x=0.5$ to $0.25$. The farther
star moves from $0.5$ to $0.375$. Both appear to shift left,
but the nearer star shifts twice as far. This apparent change of
position as we move is called **parallax**.

</details>

## 3.

A turn should preserve the distance between two corners. In
`corners`, each column holds one point. The first two points are
$(1,0,0)$ and $(0,0,1)$. Both have $y=0$, and turning about the
vertical axis leaves $y$ alone.

After the attempted 45° turn, can you still tell those corners apart
from the printed coordinates? Can you complete `rotate_y(angle)` so
the positive $z$ axis turns towards positive $x$?

The print statements use `rotate_y_broken` even after you write your
function. **Compare with a solution** tests your 3 × 3 matrix at
two angles. The scene tool `rotation_y` has a similar name but
returns a 4 × 4 matrix.

```python exec
id: mixed-graphics-flattened
def rotate_y_broken(angle):
    c, s = math.cos(angle), math.sin(angle)
    return [[c, 0, s], [0, 1, 0], [s, 0, c]]


corners = [[1, 0, 1],    # x of each corner
           [0, 0, 1],    # y
           [0, 1, 2]]    # z
turned = multiply(rotate_y_broken(math.radians(45)), corners)
print("new x:", [round(v, 2) for v in turned[0]])
print("new z:", [round(v, 2) for v in turned[2]])


def rotate_y(angle):
    """A 3x3 turn about the vertical axis."""
    # Your code here.
```

```hint
At 90°, the point $(0,0,1)$ should go to $(1,0,0)$.
Where should $(1,0,0)$ go? Look at the first and third columns
of the broken matrix. Which sign would you change?
```

```inputs
rotate_y(math.radians(90))
rotate_y(math.radians(45))
```

```solution
def rotate_y(angle):
    """A 3x3 turn about the vertical axis."""
    c, s = math.cos(angle), math.sin(angle)
    return [[c, 0, s], [0, 1, 0], [-s, 0, c]]
---
At 45° the sine and cosine are equal in exact arithmetic. The
broken turn gives the same formula for the new $x$ and $z$, so
every point lands in the plane $x=z$. The printed rows agree to
two decimal places. The first two corners both appear at
$(0.71,0,0.71)$ after rounding.

With `-s` in the bottom left, the first corner has a negative
$z$ after the turn and the second has a positive one. You can
check the new coordinates by adding
`print(multiply(rotate_y(math.radians(45)), corners))` below your
function. Each inner list gives one coordinate for all three corners.
```

## 4.

Suppose we draw a solid dot at $(1,0,2)$ and another at $(2,0,4)$.
Both project to the same spot. If each dot covers the previous one,
which should we draw last to show the nearer dot?

Can you write `far_to_near(points)` to return a new list of
$(x,y,z)$ tuples in order of decreasing depth? The camera is at
the origin. As an extra test, can you keep points at the same
depth in their original order?

```python exec
id: mixed-graphics-far-to-near
def far_to_near(points):
    """The points from the farthest to the nearest."""
    # Your code here.
```

```hint
The depth is `point[2]`. You could keep taking the first point
with the greatest remaining depth, or use `sorted` with a `key`
to tell Python which coordinate to compare.
```

```inputs
far_to_near([(0, 0, 3), (1, 1, 9), (2, 0, 5)])
far_to_near([(5, 5, 1)])
far_to_near([(0, 1, 2), (0, 2, 4), (0, 3, 8), (0, 4, 6)])
```

```solution
title: Choosing one point at a time
def far_to_near(points):
    """The points from the farthest to the nearest."""
    remaining = list(points)
    ordered = []
    while remaining:
        farthest = remaining[0]
        for point in remaining:
            if point[2] > farthest[2]:
                farthest = point
        ordered.append(farthest)
        remaining.remove(farthest)
    return ordered
---
The dot at depth 4 goes first. The dot at depth 2 covers it.
Drawing from far to near is called the *painter’s algorithm*.

The loop replaces `farthest` only for a strictly greater depth,
so the first of two tied points comes first. Sorting points this
way works for our dots. Two surfaces that cross each other may
each be nearer in a different part of the picture.
```

```solution
title: Sorting by depth
def far_to_near(points):
    """The points from the farthest to the nearest."""
    return sorted(points, key=lambda point: point[2], reverse=True)
---
The function after `key=` returns the depth. With `reverse=True`,
larger depths come first. Python keeps the order of tied points.
For a test, try two points with the same $z$ but different $x$
coordinates.
```

## 5.

We can move a point five units along positive $z$ and turn it a
quarter turn about the $y$ axis through the origin. The fourth
entry, 1, marks a position in space.

The cell prints both final positions, rounded for display. The
last line compares the two lists before rounding.

```python exec
id: mixed-graphics-order
move = translation(0, 0, 5)
turn = rotation_y(math.radians(90))
point = [[1], [0], [0], [1]]
turn_first = multiply(chain(move, turn), point)
move_first = multiply(chain(turn, move), point)
print([round(row[0], 3) for row in turn_first])
print([round(row[0], 3) for row in move_first])
print(turn_first == move_first)
```

```predict
type: choice

What will the last line print?

- True
  - Both calculations use the same move and turn. Where is the
    point when the turn begins in each case?
- False
  - The turn swings the point round the origin. Moving first changes how far the point is from the axis.
```

Which order leaves the point in front of the camera? Look for the
depth in each list.

<details class="dl-answer"><summary>Following the point through both moves</summary>

The last line prints `False`. In `chain(move, turn)` the rightmost
matrix acts first. The turn takes $(1,0,0)$ to $(0,0,-1)$, then
the move brings the point to $(0,0,4)$.

In the other order, the point reaches $(1,0,5)$ before the turn.
It swings round to $(5,0,-1)$. Only the first result is in front
of our camera. The second has negative depth. Dividing by a
negative number would still give coordinates, so a pair of numbers
alone can’t tell us whether the camera should show the point.

</details>

## 6.

The **field of view** is the angle the camera takes in from one edge
of the picture to the opposite edge. In our square view the screen
runs from $-1$ to $1$ in each direction.

With the projection matrix, the final screen coordinates are
$f x/z$ and $f y/z$. The simpler `project` uses $f=1$.
If $f=2$, what is the field of view in degrees? Would we see more
or less of the scene than with a 60° view?

```python exec
id: mixed-graphics-field-of-view
```

<details class="dl-hint"><summary>From the centre to one edge</summary>

At the right edge, $f x/z=1$. The ratio $x/z$ is the tangent of
half the field of view. `math.atan` gives the angle in radians
and `math.degrees` converts radians to degrees.

</details>

<details class="dl-answer"><summary>Checking the angle</summary>

At the edge, $x/z=1/2$. The full angle is
`2 * math.degrees(math.atan(0.5))`, about 53.13°. We take in less
of the scene than at 60°.

For a point at $(0.55,0,1)$, doubling 0.55 puts the point beyond
the right edge. With a 60° view, $f$ is about 1.73, so the same
point appears just inside the edge at about 0.95.

</details>

## 7.

Could a single 3 × 3 matrix move every corner of a cube five units
along positive $z$ by multiplication alone? Suppose one corner
starts at the origin. Where would that corner have to end up?

```python exec
id: mixed-graphics-origin
```

<details class="dl-answer"><summary>Testing one corner</summary>

We need $(0,0,0)$ to become $(0,0,5)$. Multiplying a column of
three zeros by any 3 × 3 matrix gives three zeros. One corner
rules out the whole idea.

With a fourth entry of 1, the last column of a 4 × 4 matrix can
add a fixed amount. You can try
`print(multiply(translation(0, 0, 5), [[0], [0], [0], [1]]))`.
For a direction, try `[[1], [0], [0], [0]]` instead. The last
entry is 0, so the translation leaves the direction unchanged.

</details>

## 8.

The camera maps depth to a new scale. The near plane maps to
$-1$ and the far plane to $1$. Where would you expect zero to fall
if those planes were 1 and 20 units ahead?

Can you write `screen_depth(depth, near, far)` for a point straight
ahead? Assume `0 < near < far` and a depth between the two planes,
including the ends. We want the third coordinate after projection
divided by the fourth, $w$.

```python exec
id: mixed-graphics-screen-depth
def screen_depth(depth, near, far):
    """The depth after projection and the divide by w, from -1 to 1."""
    # Your code here.
```

```hint
Try `multiply(projection(60, near, far), [[0], [0], [depth], [1]])`.
The result has four rows, each holding one number. Which two rows
give you $z$ and $w$? Changing the field of view affects only the
first two rows of this projection matrix.
```

```inputs
round(screen_depth(1, 1, 20), 6)
round(screen_depth(20, 1, 20), 6)
round(screen_depth(2, 1, 20), 3)
round(screen_depth(10, 1, 20), 3)
```

```solution
def screen_depth(depth, near, far):
    """The depth after projection and the divide by w, from -1 to 1."""
    x, y, z, w = [row[0] for row in multiply(projection(60, near, far), [[0], [0], [depth], [1]])]
    return z / w
---
The four checks give $-1$, $1$, $0.053$ and $0.895$ after rounding.
At depth 2, just one unit beyond the near plane, the result is
already positive. Halfway between the planes, at depth 10.5,
the result is about 0.905.

For these planes the third coordinate before division is
$(21d-40)/19$ and the fourth is $d$, the original depth.
The result is zero at $d=40/21$, about 1.905. The division gives
nearby objects more of the available depth scale.

A renderer can compare depths to decide which surface hides
another. Our `draw_wireframe` draws lines without making that
comparison.
```

## In your world

How wide does a shape look from here? Each world gives you two
views to compare. You could start by picking the two points you
expect to set the width in each view.

Can you write `width_on_screen(points)` for a non-empty list of
$(x,y,z)$ tuples with positive depth? Use `project` from the first
cell. We want the horizontal distance between the leftmost and
rightmost projected points in screen units, before any cropping.
The cell defines your function. **Compare with a solution** tries
both lists of points and shows the widths rounded to four decimal
places.

<div class="dl-world" data-world="starships">

The nearest point of the hull is the nose at $(0,0,8)$. Two
corners lie at depth 10 and two at depth 12. The second view
moves the whole ship 10 units further ahead. Will the width halve
even though the depth of the nose more than doubles?

```python exec
id: in-your-world-1--starships
hull = [(-2, 0, 10), (2, 0, 10), (-1, 1, 12), (1, 1, 12), (0, 0, 8)]
far_hull = [(x, y, z + 10) for x, y, z in hull]


def width_on_screen(points):
    """The distance from the leftmost projected point to the rightmost."""
    # Your code here.
```

```hint
Try comparing `project(2, 0, 10)[0]` with `project(1, 1, 12)[0]`.
Which is further right? Collect the horizontal coordinates for
all the points and compare the two extremes.
```

```inputs
round(width_on_screen(hull), 4)
round(width_on_screen(far_hull), 4)
```

```solution
title: Collecting the coordinates in a loop
def width_on_screen(points):
    """The distance from the leftmost projected point to the rightmost."""
    xs = []
    for x, y, z in points:
        screen_x, screen_y = project(x, y, z)
        xs.append(screen_x)
    return max(xs) - min(xs)
---
The corners at depth 10 project to $x=-0.2$ and $x=0.2$, giving
a width of 0.4. The nose stays at the centre. The same two corners
still set the width after the move. At depth 20 their screen
coordinates are $-0.1$ and $0.1$, so the width halves to 0.2.

For a different design, try moving the nose to $(1.7,0,8)$ in
`hull`. Can the nose appear further right than the corner at
$(2,0,10)$? Check again after the ship moves away.
```

```solution
title: Using a list comprehension
def width_on_screen(points):
    """The distance from the leftmost projected point to the rightmost."""
    xs = [project(x, y, z)[0] for x, y, z in points]
    return max(xs) - min(xs)
---
The `[0]` takes the horizontal coordinate from each projected
pair. You can add `print(xs)` before `return` to see whether the
nose sets either limit when you change the hull.
```

</div>

<div class="dl-world" data-world="space-scenes">

We’re looking edge-on at four moons in a ring. The planet at the
centre is 10 units ahead in the first view and 5 in the second.
Imagine marking just the four moons as dots.

How many distinct positions would you see on screen? Which moons
set the width as the ring comes closer?

```python exec
id: in-your-world-1--space-scenes
ring = [(3, 0, 10), (0, 0, 13), (-3, 0, 10), (0, 0, 7)]
near_ring = [(x, y, z - 5) for x, y, z in ring]


def width_on_screen(points):
    """The distance from the leftmost projected point to the rightmost."""
    # Your code here.
```

```hint
Which points have $x=0$? Compare their projections, then look for
the smallest and largest screen $x$ among all four moons. How far
apart are those two positions?
```

```inputs
round(width_on_screen(ring), 4)
round(width_on_screen(near_ring), 4)
```

```solution
title: Collecting the coordinates in a loop
def width_on_screen(points):
    """The distance from the leftmost projected point to the rightmost."""
    xs = []
    for x, y, z in points:
        screen_x, screen_y = project(x, y, z)
        xs.append(screen_x)
    return max(xs) - min(xs)
---
The nearest and farthest moons both appear at $(0,0)$ in each
view. Four moons give only three distinct dots.

The side moons move from screen $x=\pm 0.3$ to $x=\pm 0.6$.
Their depth halves from 10 to 5, so the width doubles from 0.6
to 1.2. Both dots still fit between $-1$ and $1$.
```

```solution
title: Using a list comprehension
def width_on_screen(points):
    """The distance from the leftmost projected point to the rightmost."""
    xs = [project(x, y, z)[0] for x, y, z in points]
    return max(xs) - min(xs)
---
The list keeps one horizontal coordinate per moon. Two entries
can be equal. Would keeping just one copy of each value change
the width?
```

**Can we see all four moons?** With `near_ring`, try moving the
camera one unit to the right, then two. Which moons do you expect
to line up in each view?

If you’ve run problem 2, you can add
`print([project_from(moon, (1, 0, 0)) for moon in near_ring])`
at the end of the moon cell. Change the camera to `(2, 0, 0)`
for the second view.

<details class="dl-answer"><summary>Counting the dots again</summary>

One unit to the right gives four different positions. Two units
to the right separate the original pair but bring a different pair
into line. The moon at $(-3,0,5)$ now has screen $x=(-3-2)/5=-1$.
The nearest moon at $(0,0,2)$ has $x=(0-2)/2=-1$ too. Both have
$y=0$, so we’re back to three dots.

</details>

</div>

<div class="dl-world" data-world="pixel-art">

The first list of points marks the corners of a square picture,
or *sprite*. In `tilted`, the left edge stays at depth 4 and the
right edge moves back to depth 8. The $x$ and $y$ values stay
the same, so the picture stretches in space as well as tilting.

Does doubling the depth of one edge halve the whole width on screen?

```python exec
id: in-your-world-1--pixel-art
sprite = [(-1, -1, 4), (1, -1, 4), (1, 1, 4), (-1, 1, 4)]
tilted = [(-1, -1, 4), (1, -1, 8), (1, 1, 8), (-1, 1, 4)]


def width_on_screen(points):
    """The distance from the leftmost projected point to the rightmost."""
    # Your code here.
```

```hint
Look at the sign of each projected $x$. To measure the full span,
subtract the smallest value from the largest. What happens when
the smallest value is negative?
```

```inputs
round(width_on_screen(sprite), 4)
round(width_on_screen(tilted), 4)
```

```solution
title: Collecting the coordinates in a loop
def width_on_screen(points):
    """The distance from the leftmost projected point to the rightmost."""
    xs = []
    for x, y, z in points:
        screen_x, screen_y = project(x, y, z)
        xs.append(screen_x)
    return max(xs) - min(xs)
---
The left edge stays at screen $x=-0.25$. The right edge moves
from $0.25$ to $0.125$. Only the right half shrinks, so the full
width changes from 0.5 to 0.375.

Both vertical edges are two units tall in the scene. You can use
the second coordinate returned by `project` to check their heights
on screen. The left edge is still 0.5 tall. The right is now 0.25.
```

```solution
title: Using a list comprehension
def width_on_screen(points):
    """The distance from the leftmost projected point to the rightmost."""
    xs = [project(x, y, z)[0] for x, y, z in points]
    return max(xs) - min(xs)
---
The `[0]` selects the horizontal coordinate. For a second
experiment, what would the same calculation with `[1]` measure?
Would the change to the right edge affect that result?
```

</div>
