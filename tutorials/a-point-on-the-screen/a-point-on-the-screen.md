---
title: "Perspective projection: dividing by depth"
year: "2026-2027"
version: 2026.12.20.1
worlds:
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
  photos: Photographs, and the filters that change them.
covers:
  a-road-of-posts:
    covers: [CMPS-LO4]
  why-dividing-works:
    covers: [CMPS-LO4]
---

# Perspective projection: dividing by depth

Two rows of fence posts run along a straight road. The posts are
all the same height and the road stays the same width. How could
we draw it so that it looks as if it stretches into the distance?

Let's try it with a camera that stays in one place. We'll use the
same rule to compare a starship with a model, estimate how large
the Sun and Moon look or draw a photograph on a wall.

## A road of posts

Imagine looking straight down the road. We'll put the camera at
$(0, 0, 0)$ and describe each point with three numbers.

- $x$ tells us how far right or left it is. Positive is right.
- $y$ tells us how far up or down it is. Positive is up.
- $z$ is the ***depth***, how far ahead it is along the road.

The cell draws six pairs of posts. Before you run it, where would
you expect the tallest pair in the picture to be?

```python exec
id: a-road-of-posts-1
import matplotlib.pyplot as plt

def project(x, y, z):
    return x / z, y / z

plt.figure(figsize=(5, 5))
for depth in [2, 3, 4, 6, 9, 14]:
    for side in [-1.5, 1.5]:
        foot_x, foot_y = project(side, -1, depth)
        top_x, top_y = project(side, 1, depth)
        plt.plot([foot_x, top_x], [foot_y, top_y], color="C0", linewidth=3)
plt.xlim(-1, 1)
plt.ylim(-1, 1)
plt.gca().set_aspect("equal")
```

The tallest posts in the picture are out at the sides. Towards the
middle, the tops get lower and the feet get higher.

In the outer loop, `depth` sets how far along the road we are.
For each depth the inner loop draws a post on the left at $x = -1.5$
and one on the right at $x = 1.5$. Every post runs from $y = -1$
to $y = 1$, so each is two units tall.

The change in the picture comes from `project`. It turns three
coordinates into two screen coordinates by dividing both $x$ and
$y$ by the same depth.

$$x' = \frac{x}{z}, \qquad y' = \frac{y}{z}$$

We read $x'$ as “x prime”. It tells us where the point lands
horizontally on the screen. The centre of the picture is $(0, 0)$.

Let's follow the top of the nearest post on the right. It starts
at $(1.5, 1, 2)$, so `project` gives us

$$x' = \frac{1.5}{2} = 0.75, \qquad y' = \frac{1}{2} = 0.5$$

The foot is at $(0.75, -0.5)$ on the screen. That makes the
drawn post one unit tall.

On the same side of the road, the furthest post has its top at
$(1.5, 1, 14)$. On screen that's about $(0.11, 0.07)$. At seven
times the depth, the post is one seventh as tall in the picture.

### Your turn

For a comparison, you can copy the drawing code from `plt.figure`
through to `set_aspect` into the empty cell. The first cell needs
to have run so that `project` and `plt` are available. Keep both
axes fixed from −1 to 1 so the scale stays the same.

Choose a change to investigate.

- **Further away.** Double every depth in the list. Where should
  the top of the nearest right-hand post land now?
- **Closer.** Add depths `1` and `0.5` to the list. If the new
  posts seem to be missing, try printing `project(1.5, 1, 1)`
  and comparing its first number with the limits of the picture.

```python exec
id: a-road-of-posts-2
hint: Keep the lines that set xlim and ylim. For a check on the right, the new x coordinate is 1.5 divided by the depth.
```

<details class="dl-answer"><summary>Checking the edges of the picture</summary>

Doubling the depth from 2 to 4 halves both screen coordinates.
The top moves to $(0.375, 0.25)$.

At depth 1 the two posts land at $x' = -1.5$ and $x' = 1.5$.
At depth 0.5 they're even further out, at $-3$ and $3$.
Both pairs are outside the picture. If you widen the horizontal
limits to −4 and 4, which parts of the posts can you see?

</details>

For a separate test, you can add `print(project(1, 1, 0))` to
the end of the cell. At zero depth Python raises `ZeroDivisionError`.
What happens if you replace the zero with `-1`?

Python can still calculate a pair of numbers for a point behind
the camera. We have to decide which points to draw.

## Why dividing works

Why does dividing by depth put the posts in the right places?
Imagine a sheet of glass one unit in front of your eye. If you
traced the scene on the glass, where would you put a dot for a
point four units ahead and two units up?

This time we're looking at the scene from the side. The horizontal
axis now shows depth, so `point = (4, 2)` means $(z, y)$. The dashed
line is the glass. The cell uses `plt` from the road example.

```python exec
id: why-dividing-works-1
eye = (0, 0)
point = (4, 2)  # four units ahead, two units up
screen_z = 1

plt.figure(figsize=(6, 3))
plt.plot([eye[0], point[0]], [eye[1], point[1]], color="C1", label="line of sight")
plt.axvline(screen_z, color="grey", linestyle="--", label="the glass")
plt.plot(*point, "o", color="C0", label="the point")
plt.plot(*eye, "o", color="black", label="your eye")
plt.plot(screen_z, point[1] / point[0], "o", color="C3", label="where it appears")
plt.xlabel("z (ahead)")
plt.ylabel("y (up)")
plt.legend()
```

The line of sight rises two units in four units across. At the
glass we've gone a quarter of the way across, so we've also gone
a quarter of the way up. The dot is at height 0.5.

To see the two triangles, imagine dropping a vertical line from
the point to the horizontal axis. That gives a right-angled
triangle with base 4 and height 2. The glass cuts off a smaller
triangle with base 1 and height $y'$.

These are ***similar triangles***. They have the same angles, so
the ratio of height to base is the same in both.

$$\frac{y'}{1} = \frac{y}{z} = \frac{2}{4}$$

A view from above gives the same argument for $x'$. Finding the
screen position of a point in space is called ***projecting*** it.
In this camera model, dividing both coordinates by the depth is
the ***perspective divide***.

The code for the dot on the glass assumes the glass is one unit away.
On paper, imagine moving the glass twice as far from the eye.
The small triangle now has twice the base and twice the height,
so the dot would be at height 1.

The practice page explores this change, and [Field of view](tutorial:the-fourth-number#field-of-view)
looks at how much of a scene fits in the picture.

For the question below, the glass is back at **one unit**.

```question
id: why-dividing-works-2
type: multiple-choice
answer: 2

A post 2 units tall stands at depth 8. How tall is it on the screen?

- 2 units
  - This keeps the post's own height, as if depth made no difference on the screen.
- 0.25 units
  - Height divided by depth: 2 divided by 8.
- 4 units
  - This divides the depth by the height, the other way round.
```

<details class="dl-answer"><summary>the same in NumPy</summary>

With [NumPy](tutorial:matrices-in-numpy) we can put the foot and top
of each post in separate rows of an array. This version projects
all 24 points together.

```python
import numpy as np

ends = np.array([[side, height, depth] for depth in [2, 3, 4, 6, 9, 14]
                 for side in [-1.5, 1.5] for height in [-1, 1]])
screen = ends[:, :2] / ends[:, 2:3]
print(screen[:4])
```

`ends[:, :2]` gives the $x$ and $y$ columns. The slice `ends[:, 2:3]`
keeps the depths in a single column so each row is divided by its
own depth.

The first two rows printed are the foot and top of the nearest
left-hand post. The next two describe the right-hand post. Both
tops have $y' = 0.5$. Only the sign of $x'$ changes across the road.

</details>

## Your world

Which comparison would you like to try? Each world uses a screen
one unit from the camera.

<div class="dl-world" data-world="starships">

A model starship has a wingspan of 1 metre. The full-sized ship
has a wingspan of 100 metres. We see both ships head-on, with
each pair of wingtips at the same depth.

The model is 0.6 metres in front of the camera. How far ahead
would the full-sized ship need to be for the two wingspans to
look the same on screen?

The cell prints the model's width on screen. You can try another
call to `drawn_length` for the ship or work backwards from the
model's result.

```python exec
id: point-your-world--starships
def drawn_length(length, depth):
    return length / depth


print(drawn_length(1, 0.6))
```

```hint
The ship is 100 times as wide. If we multiply the width by 100,
what change to the depth would keep the result of the division
the same?
```

```solution
def drawn_length(length, depth):
    return length / depth


print(drawn_length(1, 0.6))
for depth in range(10, 101, 10):
    print(depth, round(drawn_length(100, depth), 3))
---
The model's width on screen is about 1.667 units. In the loop the
line `60 1.667` gives us a match to three decimal places. We can
check it without rounding. Both the width and depth have been
multiplied by 100, so $100 / 60 = 1 / 0.6$.

The full-sized ship needs to be 60 metres ahead. From the width
on screen alone, we couldn't tell which ship we were looking at.
```

</div>

<div class="dl-world" data-world="space-scenes">

The Sun is much larger than the Moon and much further away.
How do those two effects combine?

For a first estimate, imagine each as a flat disc facing us.
We'll compare their radii on screen. The cell gives approximate
radii and distances from Earth, all in kilometres.

Once you've made a prediction, add two `print` lines to the cell.
For each disc, divide its radius by its distance. Which result
is larger, and by how much?

```python exec
id: point-your-world--space-scenes
moon_radius, moon_distance = 1737, 384400
sun_radius, sun_distance = 696000, 149600000
```

```predict
Which looks bigger from the Earth?

- The Sun, by a lot
  - The Sun is about 400 times as wide. What part does distance play?
- About the same
  - A larger radius and a greater distance pull the result in opposite directions.
- The Moon, by a lot
  - The Moon is closer. How does its radius compare with the Sun's?
```

```hint
For the Moon, try `print(moon_radius / moon_distance)`.
Keep at least five decimal places when comparing the results.
```

```solution
moon_radius, moon_distance = 1737, 384400
sun_radius, sun_distance = 696000, 149600000
print(round(moon_radius / moon_distance, 5))
print(round(sun_radius / sun_distance, 5))
---
The first line gives `0.00452` for the Moon and the second gives
`0.00465` for the Sun. With these distances the Sun's disc looks
about 3% wider. Both discs take up almost the same width in the sky.

For a closer look, try reducing `moon_distance` by 5% while keeping
the radii fixed. Would the larger number still belong to the Sun?
```

</div>

<div class="dl-world" data-world="photos">

A rectangular photograph hangs on a wall to your right. Its two
vertical edges are the same height. One is twice as far along
the wall as the other.

Both edges are at $x = 1.5$ and run from $y = -0.5$ to $y = 0.5$.
The near edge is at depth 2 and the far edge at depth 4.

The cell lists the four corners in order. After predicting the
shape, you can add a loop to print the result of `project(x, y, z)`
for each corner. Try sketching those four points or joining them
in Python. Which edge is nearer the centre of the picture?

```python exec
id: point-your-world--photos
import matplotlib.pyplot as plt


def project(x, y, z):
    return x / z, y / z


corners = [(1.5, -0.5, 2), (1.5, 0.5, 2), (1.5, 0.5, 4), (1.5, -0.5, 4)]
```

```predict
What shape does the photo make on the screen?

- A rectangle, as on the wall
  - Both edges have the same height on the wall. Their depths are different.
- A shape with a short far edge
  - Compare the heights after dividing by 2 and by 4.
- A shape with a short near edge
  - The near edge has the smaller depth. What does dividing by that depth do?
```

```hint
A loop can start with `for x, y, z in corners:`. Each call to
`project` gives a pair of screen coordinates. For a filled shape,
`plt.fill` takes a list of the horizontal coordinates and a list
of the vertical ones, both in the same corner order.
```

```solution
import matplotlib.pyplot as plt


def project(x, y, z):
    return x / z, y / z


corners = [(1.5, -0.5, 2), (1.5, 0.5, 2), (1.5, 0.5, 4), (1.5, -0.5, 4)]
screen = [project(x, y, z) for x, y, z in corners]
print(screen)
plt.figure(figsize=(4, 4))
plt.fill([p[0] for p in screen], [p[1] for p in screen], alpha=0.5)
plt.xlim(-1, 1)
plt.ylim(-1, 1)
plt.gca().set_aspect("equal")
---
The near edge is on the right at $x' = 0.75$. It runs from
$-0.25$ to $0.25$, so its height is 0.5. The far edge is closer to
the centre at $x' = 0.375$. It runs from $-0.125$ to $0.125$, so
it's half as tall.

The two vertical edges stay parallel. The top and bottom slope
towards one another as the photograph recedes.
```

</div>

## Reflection

Suppose a post looks half as tall as another one. It might be
twice as far along the road. What else could explain the picture?
You could try to make two different posts land on exactly the
same pair of screen points.

In [3D animation: a camera and a ball in orbit](tutorial:a-ball-in-orbit)
we'll move the camera. Then we'll need to work out each point's
depth from the camera's new position.

## Where to read more

NASA's [Moon facts](https://science.nasa.gov/moon/facts/) and
[Sun facts](https://science.nasa.gov/sun/facts/) give sizes and
distances for comparison. The figures there are rounded a little
differently from the ones in the cell.

O'Flaherty-Chan, G. (2026). *Divide by depth for instant 3D.*
<https://gabrieloc.com/2026/09/15/perspective.html>. This series grew
from this blog post. It has the same divide, a camera you can move, and
the same ball in orbit, in a few dozen lines of code. It ends at the
projection matrix the fourth tutorial builds.

Scratchapixel. *Computing the Pixel Coordinates of a 3D Point.*
<https://www.scratchapixel.com/lessons/3d-basic-rendering/computing-pixel-coordinates-of-3d-point/>.
This lesson draws the same similar-triangles picture carefully. Then it
shows the extra steps that turn a point on the glass into a pixel on a real
screen.

CrashCourse (2017). *3D Graphics: Crash Course Computer Science #27.*
<https://www.youtube.com/watch?v=TEAtmCYYKZA>. This video shows how a 3D
scene becomes a flat picture: projecting points onto the screen, colouring the triangles,
and deciding which ones are in front. Twelve minutes.
