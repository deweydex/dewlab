---
title: "3D animation: a camera and a ball in orbit"
year: "2026-2027"
version: 2026.12.21.1
worlds:
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
covers:
  where-the-camera-stands:
    covers: [CMPS-LO4]
  a-ball-in-orbit:
    covers: [CMPS-LO4]
    touches: [MIT-4.6]
  through-the-camera:
    touches: [CMPS-LO4]
---

# 3D animation: a camera and a ball in orbit

A ball goes round a flat hoop below eye level. Its height never
changes. Why does it seem to rise and fall on screen?

Let's follow the ball through one turn. We'll draw a few still
pictures, turn them into an animation and see what happens when
part of the orbit goes behind the camera.

## Where the camera stands

First, let's go back to the road in
[Perspective projection: dividing by depth](tutorial:a-point-on-the-screen).
Imagine stepping backwards while looking straight along the road.
The posts stay where they are. What changes in the picture?

Our camera always faces along the positive $z$ axis. To work out
where the top of a post appears, we can do two things.

1. Subtract the camera's coordinates from the point's coordinates.
   That tells us how far across, how far up and how far ahead the
   point is from the camera.
2. Divide the first two results by the third, the ***depth***.

The function `project` uses a camera at $(0, 0, 0)$. With
`project_from` we can put the camera elsewhere. Both calls below
use the same post. Which pair of numbers will be closer to zero?

```python exec
id: where-the-camera-stands-1
import matplotlib.pyplot as plt

def project(x, y, z):
    return x / z, y / z

def project_from(point, camera):
    x, y, z = point
    camera_x, camera_y, camera_z = camera
    depth = z - camera_z
    return (x - camera_x) / depth, (y - camera_y) / depth

print(project_from((1.5, 1, 4), camera=(0, 0, 0)))
print(project_from((1.5, 1, 4), camera=(0, 0, -4)))
```

The first call prints `(0.375, 0.25)`. Stepping back four units
gives us `(0.1875, 0.125)`.

The top is still 1.5 units to our right and one unit above us.
Its depth has doubled, from 4 to `4 - (-4)`, or 8. Dividing by 8
instead of 4 puts the top halfway from its old screen position
to the centre.

The next cell draws the whole road with the camera three units
back. In the loop, `depth` holds the post's position along the
road. Inside `project_from`, the local variable `depth` measures
how far ahead of the camera it is.

```python exec
id: where-the-camera-stands-2
def draw_posts(camera):
    plt.figure(figsize=(4, 4))
    for depth in [2, 3, 4, 6, 9, 14]:
        for side in [-1.5, 1.5]:
            foot = project_from((side, -1, depth), camera)
            top = project_from((side, 1, depth), camera)
            plt.plot([foot[0], top[0]], [foot[1], top[1]], color="C0", linewidth=3)
    plt.xlim(-1, 1)
    plt.ylim(-1, 1)
    plt.gca().set_aspect("equal")

draw_posts(camera=(0, 0, -3))
```

### Your turn

The empty cell uses `draw_posts` from above. You could try either
of these views. Before running it, pick one row of posts and
picture where its tops will appear.

- **Above the posts.** At `(0, 1.5, 0)` the camera is higher than
  every post. It still points straight ahead.
- **In line with the right-hand row.** At `(1.5, 0, 0)` the camera
  shares an $x$ coordinate with six posts. How many separate lines
  will you see for that row?

```python exec
id: where-the-camera-stands-3
hint: Try draw_posts(camera=(0, 1.5, 0)) or draw_posts(camera=(1.5, 0, 0)). For the second view, what is x - camera_x on the right?
```

<details class="dl-answer"><summary>Where the two views put the posts</summary>

In the higher view, every top is half a unit below the camera.
All the tops appear below the middle of the picture.

In the second view the six posts on the right all have a screen
$x$ coordinate of zero. They overlap. Each of the shorter lines lies
entirely within the longest one.

</details>

## A ball in orbit

Back at $(0, 0, 0)$, imagine a hoop lying flat on a table. Its
centre is five units ahead and 0.8 units below eye level. A ball
travels round the hoop, starting on the right and moving away
from us.

Seen from above, the ball moves sideways and in depth. We can
use the angle $\theta$ (theta) round the hoop to find both changes.
For a hoop of radius $r$,

- $x = r\cos\theta$ gives the sideways position.
- $z = 5 + r\sin\theta$ adds the change in depth to the centre's depth.
- $y = -0.8$ keeps the ball at the same height throughout.

At the start, cosine is 1 and sine is 0. A quarter turn later,
cosine is 0 and sine is 1. For a hoop of radius 2, what depth
would you expect then?

Python's `math.cos` and `math.sin` take the angle in ***radians***.
A full turn is $2\pi$ radians, so a quarter turn is
`0.25 * 2 * math.pi`. For a picture of how the two coordinates
change together, see [The unit circle](tutorial:the-unit-circle).

```python exec
id: a-ball-in-orbit-1
import math

def ball_position(angle, radius=2, centre_depth=5, height=-0.8):
    return radius * math.cos(angle), height, centre_depth + radius * math.sin(angle)

for turn in [0, 0.25, 0.5, 0.75]:
    x, y, z = ball_position(turn * 2 * math.pi)
    print(f"{turn} of a turn: depth {z:.1f}")
```

The four depths are `5.0`, `7.0`, `5.0` and `3.0`. The ball is
furthest ahead at a quarter turn and nearest at three quarters.

Now let's draw 60 positions together using `project` and `plt`
from the first cell. Each step covers the same angle. Where on the path do you expect the biggest dots?

```python exec
id: a-ball-in-orbit-2
steps = 60
screen_xs, screen_ys, sizes = [], [], []
for step in range(steps):
    x, y, z = ball_position(step * 2 * math.pi / steps)
    screen_x, screen_y = project(x, y, z)
    screen_xs.append(screen_x)
    screen_ys.append(screen_y)
    sizes.append(600 / z ** 2)

plt.figure(figsize=(6, 3))
plt.scatter(screen_xs, screen_ys, s=sizes, alpha=0.5)
plt.xlim(-0.6, 0.6)
plt.ylim(-0.35, 0)
plt.gca().set_aspect("equal")
```

The biggest dots are at the bottom of the oval. At the front,
the ball appears at $-0.8/3$, about $-0.27$ on the vertical axis.
At the back it's at $-0.8/7$, about $-0.11$. That's closer to zero,
so the ball appears higher even though it hasn't risen.

The call to `scatter` uses `s` to set the size of each dot.
This size measures area. Doubling the depth halves the width we
want and halves the height, so we need a quarter of the area.
That's why the code uses `600 / z ** 2`.

### How a picture moves

What if each picture showed just one position? In a flip-book,
turning the pages quickly makes a sequence of drawings look like
movement. Each picture is a ***frame***. The number we show each
second is the ***frame rate***.

Here are ten frames of one turn. This time we draw a circle
with radius `0.3 / z`. The 0.3 is the radius of the ball. The 2
in `ball_position` is the radius of its path.

```python exec
id: a-ball-in-orbit-3
figure, frames = plt.subplots(2, 5, figsize=(10, 4))
for index, frame in enumerate(frames.flat):
    x, y, z = ball_position(index * 2 * math.pi / 10)
    screen_x, screen_y = project(x, y, z)
    frame.add_patch(plt.Circle((screen_x, screen_y), 0.3 / z, color="C0"))
    frame.set_xlim(-0.8, 0.8)
    frame.set_ylim(-0.6, 0.6)
    frame.set_aspect("equal")
    frame.set_xticks([])
    frame.set_yticks([])
    frame.set_title(f"frame {index + 1}")
```

Following the top row from left to right, then the bottom row,
we see the ball start on the right, shrink as it goes round the
back and grow again as it crosses the front.

Python counts from zero, so frame 1 uses `index = 0`. Frame 6
uses `index = 5`, half a turn later. The two circles have the same
radius. Their positions on the screen tell us which is which.

### Your turn

How could two balls travelling in opposite directions share the
same hoop? You can copy the flip-book code into the empty cell
and add a second circle in another colour. Which frames would show only one circle
if the two started together?

For a different experiment, give the second ball a smaller hoop
using `radius=1`. See whether the same frames still show an overlap.

```python exec
id: a-ball-in-orbit-4
hint: Inside the loop, try the negative of the first angle in a second call to ball_position. Project that point too and add another circle to the same frame.
```

### Turning the pages

Let's animate one ball. The figure now holds a single circle.
For each step, `draw_step` changes its centre and radius.

The last line gives `FuncAnimation` the figure, the function
that updates it and two settings.

- `frames=48` gives us steps 0 to 47. Dividing the step by 48
  gives the fraction of a turn so far.
- `interval=60` asks for 60 milliseconds between frames.
  That's about 17 frames a second.

Dewlab displays the animation as a moving image when it's the
last expression in the cell. After the last frame it returns
to the first. One trip through the frames is a ***loop***.

```python exec
id: a-ball-in-orbit-5
from matplotlib.animation import FuncAnimation

figure, stage = plt.subplots(figsize=(3.5, 2.6))
ball = plt.Circle((0, 0), 0.1, color="C0")
stage.add_patch(ball)
stage.set_xlim(-0.8, 0.8)
stage.set_ylim(-0.6, 0.6)
stage.set_aspect("equal")

def draw_step(step):
    x, y, z = ball_position(step * 2 * math.pi / 48)
    ball.center = project(x, y, z)
    ball.radius = 0.3 / z

FuncAnimation(figure, draw_step, frames=48, interval=60)
```

To follow individual frames, you could slow the animation down
with `interval=200`. For a different challenge, try changing only
`frames=48` to `frames=12`. Watch where the ball is just before
the loop starts again.

Can you make it complete a whole turn in those 12 frames?

<details class="dl-hint"><summary>Two places where 48 matters</summary>

The last step is now 11. What fraction of a turn does `draw_step`
use for that frame? The next frame should take us back to the
start in one more step of the same size.

</details>

## Through the camera

What if we keep the centre five units ahead and increase the
hoop's radius to 6? Part of the path now goes behind us.

The next cell still divides by every depth it finds. The ball's
height is always negative. Look for any dots above the horizontal
line at zero and see if you can account for them.

```python exec
id: through-the-camera-1
screen_xs, screen_ys, sizes = [], [], []
for step in range(60):
    x, y, z = ball_position(step * 2 * math.pi / 60, radius=6)
    screen_x, screen_y = project(x, y, z)
    screen_xs.append(screen_x)
    screen_ys.append(screen_y)
    sizes.append(600 / z ** 2)

plt.figure(figsize=(6, 4))
plt.scatter(screen_xs, screen_ys, s=sizes, alpha=0.5)
plt.xlim(-2, 2)
plt.ylim(-1.5, 1.5)
plt.gca().set_aspect("equal")
```

The small dots below zero come from points in front of the camera.
The larger dots above zero give us a puzzle. Let's follow one of
them at three quarters of a turn.

The depth is $5 - 6 = -1$. Dividing the height by that depth gives
$-0.8/(-1) = 0.8$. That's how a point **behind** us and **below**
eye level ends up above the centre of the picture.

Counting from step 0, the path first crosses zero depth between
steps 39 and 40. At step 39 the depth is about 0.146. The ball's centre projects to about
$(-24.17, -5.48)$, well outside the axes. At step 40 the depth is
already negative. None of these 60 steps lands exactly at zero.

For a comparison, what radius would bring the front of the hoop
to depth zero? You can test your idea at step 45, three quarters
of a turn. If Python raises `ZeroDivisionError`, you've found it.
We'll use `radius=6` again for the next experiment.

A ***renderer*** turns a scene into a picture. One way to decide
what to include is to set a ***near plane***, a boundary just in
front of the camera. Here we'll leave out any point with depth
below 0.1. Cutting away part of a scene is called ***clipping***.
[Field of view](tutorial:the-fourth-number#field-of-view) explores
what happens when we also set a limit at the far end.

### Your turn

Try copying the radius-6 code into the empty cell and adding a
test inside the loop. If the depth is below 0.1, we want to skip
the point before we divide by its depth. In Python, `continue`
skips the rest of the current step and moves on to the next.

Which dots disappear? To check whether the picture tells the
whole story, you could add `print(len(sizes))` at the end and
compare the result with the number of dots you can see.

```python exec
id: through-the-camera-2
hint: An if statement just after ball_position can check whether z is below 0.1 before the call to project.
```

<details class="dl-answer"><summary>the same in NumPy</summary>

Back on the hoop of radius 2, every depth is positive. With
[NumPy](tutorial:matrices-in-numpy) we can keep one array for each
coordinate and project all 60 positions together.

```python
import numpy as np

angles = np.linspace(0, 2 * np.pi, 60, endpoint=False)
xs = 2 * np.cos(angles)
ys = np.full(60, -0.8)
zs = 5 + 2 * np.sin(angles)
screen_xs, screen_ys = xs / zs, ys / zs
print(round(screen_ys.min(), 3), round(screen_ys.max(), 3))
```

`np.linspace` makes 60 evenly spaced angles, and `np.full` makes 60
copies of the height. Leaving out the endpoint avoids counting the start
twice. The two numbers give the lowest and highest positions of
the ball's centre on screen. We get $-0.267$ at the front
(depth 3) and $-0.114$ at the back (depth 7).

</details>

## Your world

Would you like to follow a moon round a moving planet or look out
from a moving ship? For either challenge you can reuse functions from this page.

<div class="dl-world" data-world="space-scenes">

A planet follows the original hoop of radius 2. A moon circles
the planet at a radius of 0.5, staying at the same height.
For every turn the planet makes, the moon makes 12 turns in the
same direction, measured against the fixed axes.

Try drawing the moon's path over one turn of the planet. How many
little loops can you find in the drawing?

```python exec
id: orbit-your-world--space-scenes
```

```hint
title: Following two circles
At angle `a`, `ball_position(a)` gives the planet's `x, y, z`.
Add `0.5 * math.cos(12 * a)` to `x` and `0.5 * math.sin(12 * a)`
to `z` before projecting the moon. With 360 steps you get 30
positions per turn of the moon.
```

```solution
import math

import matplotlib.pyplot as plt


def ball_position(angle, radius=2, centre_depth=5, height=-0.8):
    return radius * math.cos(angle), height, centre_depth + radius * math.sin(angle)


xs, ys = [], []
for step in range(360):
    a = step * 2 * math.pi / 360
    x, y, z = ball_position(a)
    moon_x, moon_z = x + 0.5 * math.cos(12 * a), z + 0.5 * math.sin(12 * a)
    xs.append(moon_x / moon_z)
    ys.append(y / moon_z)
plt.figure(figsize=(6, 3))
plt.plot(xs, ys)
plt.gca().set_aspect("equal")
---
There are **11 small loops**. Imagine a line from the centre of
the large hoop through the planet. That line turns once while
the line from the planet to the moon turns 12 times. The moon
gains 11 turns on the moving line.

The tiny gap on the right comes from stopping at step 359.
You can include step 360 to close the path, keeping 360 in the
angle calculation.
```

</div>

<div class="dl-world" data-world="starships">

From a ship flying between two rows of beacons, we want three
views side by side. The beacons stand where the posts were in
`draw_posts`. The camera moves along the centre of the road,
with `camera_z` taking the values 0, 2 and 4.

Keep the axes from −1 to 1 and skip any beacon less than 0.1
units ahead. Follow the pair at `z = 3` through the three views.
When do they leave the picture? When does the depth test skip them?

```python exec
id: orbit-your-world--starships
```

```hint
title: Measuring from the ship
`project_from` already subtracts the camera. Before projecting a
beacon, check its depth from the camera, `depth - camera_z`, and
`continue` if it is below 0.1. `plt.subplots(1, 3)` gives three
pictures side by side.
```

```solution
import matplotlib.pyplot as plt


def project_from(point, camera):
    x, y, z = point
    camera_x, camera_y, camera_z = camera
    depth = z - camera_z
    return (x - camera_x) / depth, (y - camera_y) / depth


figure, frames = plt.subplots(1, 3, figsize=(9, 3))
for frame, camera_z in zip(frames, [0, 2, 4]):
    plt.sca(frame)
    for depth in [2, 3, 4, 6, 9, 14]:
        if depth - camera_z < 0.1:
            continue
        for side in [-1.5, 1.5]:
            foot = project_from((side, -1, depth), (0, 0, camera_z))
            top = project_from((side, 1, depth), (0, 0, camera_z))
            plt.plot([foot[0], top[0]], [foot[1], top[1]], color="C0", linewidth=3)
    plt.xlim(-1, 1)
    plt.ylim(-1, 1)
    frame.set_aspect("equal")
    frame.set_title(f"camera at depth {camera_z}")
---
In the first view the pair at `z = 3` appears at $x = -0.5$ and
$x = 0.5$ on screen. In the middle view they're still one unit
ahead. They pass the depth test, but their screen positions are
now $-1.5$ and $1.5$, beyond the sides of the picture.

In the last view they're behind us. The test skips the pairs at
2 and 3 and the pair at 4, where the depth would be zero.
```

</div>

## Reflection

Suppose a ball gets bigger on screen. It could be coming towards
us, or the camera could be moving towards it. What else in the
picture might help you decide? You could sketch a view with the
posts in the background.

In [The rotation matrix: turning a cube in 3D](tutorial:turning-a-cube)
we'll join points to make edges and turn the whole shape.

## Where to read more

O'Flaherty-Chan, G. (2026). *Divide by depth for instant 3D.*
<https://gabrieloc.com/2026/09/15/perspective.html>. This series grew
from this blog post. It has the same divide, a camera you can move, and
the same ball in orbit, in a few dozen lines of code. It ends at the
projection matrix the fourth tutorial builds.

Hughes, J. F., van Dam, A., McGuire, M., Sklar, D. F., Foley, J. D.,
Feiner, S. K. and Akeley, K. (2013). *Computer Graphics: Principles and
Practice* (3rd ed.). Addison-Wesley. Its chapters on cameras cover
perspective projection as it is really used, including the near plane.

Sebastian Lague (2020). *Coding Adventure: Solar System.*
<https://www.youtube.com/watch?v=7axImc1sxa0>. Our ball goes round because
we tell it to follow a circle. Here, Sebastian Lague uses gravity
instead, and builds a small solar system that you can explore.
About twelve minutes.
