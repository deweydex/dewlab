---
title: "3D animation: a camera and a ball in orbit — Practice"
practice_for: a-ball-in-orbit
year: "2026-2027"
version: 2026.12.21.1
worlds:
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
---

# 3D animation: a camera and a ball in orbit — Practice

A ball can look bigger because it has moved, because the camera
has moved or because we've changed how we draw it. Let's use the
numbers behind the picture to tell those changes apart.

## Moving the camera

**1.** A point stays at $(1, 1, 2)$. Where will it appear on screen
from a camera at $(0, 0, -2)$? What changes if we put the camera
at $(1, 0, 0)$ instead? Both cameras face along the positive $z$ axis.

You can sketch the two views or work out the coordinates. The
cell defines the functions for this page. To check a view in
Python, you can add a line such as
`print(project_from((1, 1, 2), (0, 0, -2)))`.

```python exec
id: camera-setup-1
def project(x, y, z):
    return x / z, y / z


def project_from(point, camera):
    x, y, z = point
    camera_x, camera_y, camera_z = camera
    depth = z - camera_z
    return (x - camera_x) / depth, (y - camera_y) / depth
```

<details class="dl-answer"><summary>answer</summary>

From $(0, 0, -2)$ the point is four units ahead. We divide each of
the first two coordinates by 4. The first call below prints `(0.25, 0.25)`.

From $(1, 0, 0)$ the point is two units ahead. The point and
camera have the same $x$ coordinate, so the sideways difference
is zero. The second call prints `(0.0, 0.5)`. The point appears
half a unit above the centre.

```python
print(project_from((1, 1, 2), camera=(0, 0, -2)))
print(project_from((1, 1, 2), camera=(1, 0, 0)))
```

</details>

## The orbit

**2.** A ball travels round a hoop of radius 2 with its centre
five units ahead. At what fraction of a turn will the ball look
biggest? How many times as large is its drawn radius then as
when it looks smallest?

The cell prints four depths. To interpret them, recall that we
draw the ball with its own radius divided by its depth.

```python exec
id: orbit-1
import math


def ball_position(angle, radius=2, centre_depth=5, height=-0.8):
    return radius * math.cos(angle), height, centre_depth + radius * math.sin(angle)


for turn in [0, 0.25, 0.5, 0.75]:
    x, y, z = ball_position(turn * 2 * math.pi)
    print(f"{turn} of a turn: depth {z:.1f}")
```

<details class="dl-answer"><summary>answer</summary>

At three quarters of a turn the depth is 3, so we get the
largest radius. At a quarter turn the depth is 7 and we get
the smallest radius.

For a ball of radius 0.3 the two screen radii are $0.3/3$ and
$0.3/7$. Their ratio is $7/3$, about 2.33. The 0.3 cancels, so
the same comparison holds for any fixed ball radius.

</details>

**3.** Can we work backwards from a drawing to find the depth?
Both objects below are in front of the camera.

- A ball of radius 0.3 has a radius of 0.1 on screen.
- A dot drawn with `scatter` has size 24 using `600 / z ** 2`.

What depth does each measurement give?

<details class="dl-hint"><summary>Radius and area</summary>

For the ball, which number divides 0.3 to give 0.1?
For the dot, $600/z^2 = 24$ gives us $z^2$ first. Which square
root puts the point in front of the camera?

</details>

<details class="dl-answer"><summary>answer</summary>

The ball is at depth $0.3/0.1 = 3$.

For the dot, $z^2 = 600/24 = 25$. The positive solution is $z = 5$.
If we double that depth to 10 the size drops from 24 to 6.
Halving a dot's radius leaves a quarter of its area.

</details>

## Frames

**4.** Suppose we give `FuncAnimation` the settings `frames=50`
and `interval=40`. The interval is in milliseconds. What frame
rate are we asking for, and how long should one loop take?

<details class="dl-answer"><summary>answer</summary>

A second has 1,000 milliseconds. That gives $1000/40 = 25$
frames per second. At that rate the 50 frames take 2 seconds.

</details>

**5.** Imagine holding a hoop level with your eye. The cell
plots 60 positions with `height=0`. Before running it, you
could sketch the path you expect.

This plot uses `project` from problem 1 and `ball_position`
and `math` from problem 2. If you haven't run those cells yet,
you'll need them here.

```python exec
id: orbit-eye-level
import matplotlib.pyplot as plt

screen_xs, screen_ys = [], []
for step in range(60):
    x, y, z = ball_position(step * 2 * math.pi / 60, height=0)
    screen_x, screen_y = project(x, y, z)
    screen_xs.append(screen_x)
    screen_ys.append(screen_y)

plt.figure(figsize=(6, 3))
plt.scatter(screen_xs, screen_ys)
plt.xlim(-0.6, 0.6)
plt.ylim(-0.35, 0.35)
plt.gca().set_aspect("equal")
```

```predict
What shape will the 60 dots make?

- An oval, like before
  - The earlier oval came from a hoop below eye level. What has changed about its height?
- A straight line
  - Which coordinate stays at zero all the way round?
- A circle
  - Imagine looking at the hoop from above. How does that view differ from this one?
```

<details class="dl-answer"><summary>answer</summary>

The dots lie on a horizontal line through the centre. All 60
depths are positive and every height is zero, so $y/z$ is
always zero. We're seeing the hoop edge on.

</details>

**6.** Keeping the hoop's radius at 2, let's move its centre
from depth 5 to depth 10. How does the ratio of the front and
back screen radii compare with the 2.33 we found in problem 2?

For a numerical check you can add `centre_depth=10` to the
`ball_position` call in problem 2. The dots in problem 5 all
use the same marker size, so their widths won't tell us.

<details class="dl-answer"><summary>answer</summary>

The front is at depth 8 and the back at depth 12. The radius
at the front is now $12/8 = 1.5$ times the radius at the back.

The difference in depth is still four units. Four is a smaller
fraction of 8 than of 3, so the change in apparent size is less
pronounced.

</details>

## The near plane

**7.** Back at `centre_depth=5`, a larger hoop of radius 6 takes
the ball behind the camera. Our near plane is at depth 0.1.
How many of the 60 positions would we skip before projecting them?

You can adapt the loop from problem 5. This time we're counting
positions, so there's no need to plot them. For a second test,
try a near plane at 0.2. Would the picture alone let you spot
the difference?

```python exec
id: orbit-near-plane
```

```hint
title: Counting positions
A counter can start at zero before the loop. Each time round,
use `radius=6` in the call to `ball_position`. When `z < 0.1`,
add one to the counter. Where could you print the final count?
```

```solution
import math


def ball_position(angle, radius=2, centre_depth=5, height=-0.8):
    return radius * math.cos(angle), height, centre_depth + radius * math.sin(angle)


clipped = 0
for step in range(60):
    x, y, z = ball_position(step * 2 * math.pi / 60, radius=6)
    if z < 0.1:
        clipped = clipped + 1
print(clipped, "of 60")
---
The cell prints `11 of 60`. Steps 40 to 50 inclusive all have
negative depth. The rule would also skip a point just in front
of us at depth 0.05, but none of these steps lands there.

Steps 39 and 51 have depth about 0.146. Moving the near plane
to 0.2 skips those too, giving `13 of 60`. Both were already
outside the plot limits in the lesson. The count changes even
though the picture looks the same.

```

## Your world

**8.** You can compare the apparent size of a shuttle at two
points or find the position of a comet when it looks largest.
Either path can start with the loop in problem 5.

<div class="dl-world" data-world="starships">

A shuttle circles a space station on a hoop of radius 3. The
station is 8 units ahead and the hoop is 1.5 units below eye
level.

Try plotting the shuttle's path. Which part of the picture shows
the shuttle closest to us? Use the depths to calculate the ratio
of its drawn radius at the front to its drawn radius at the back.

```python exec
id: orbit-world--starships
```

```hint
title: Locating the shuttle
The arguments `radius=3`, `centre_depth=8` and `height=-1.5`
set up the hoop in `ball_position`. How much does one radius
add to or take away from the station's depth?
```

```solution
import math

import matplotlib.pyplot as plt


def ball_position(angle, radius=2, centre_depth=5, height=-0.8):
    return radius * math.cos(angle), height, centre_depth + radius * math.sin(angle)


xs, ys = [], []
for step in range(60):
    x, y, z = ball_position(step * 2 * math.pi / 60, radius=3, centre_depth=8, height=-1.5)
    xs.append(x / z)
    ys.append(y / z)
print((8 + 3) / (8 - 3))
plt.figure(figsize=(6, 3))
plt.scatter(xs, ys)
plt.gca().set_aspect("equal")
---
The lower part of the oval shows the shuttle at the front. Its
height of −1.5 gives a screen height of −0.3 at depth 5 and
about −0.136 at depth 11.

The cell prints `2.2` because $11/5 = 2.2$. That's the ratio
of the drawn radii if we scale the shuttle by depth. The dots in
this plot mark positions and all have the same size.

```

</div>

<div class="dl-world" data-world="space-scenes">

In this model a comet follows an ellipse, a circle stretched
along one axis. Its position at angle
$\theta$ is given by

$$x = 4\cos\theta,\quad y = -1,\quad z = 6 + 1.5\sin\theta.$$

Try plotting the path with bigger dots for nearer positions.
Where on screen is the centre of the biggest dot? Can you find
both coordinates from the angle and depth?

```python exec
id: orbit-world--space-scenes
```

```hint
title: Finding the biggest dot
You could adapt `ball_position` into `comet_position(angle)`,
using 4 across and 1.5 in depth. The smallest depth gives the
largest value of `600 / z ** 2`. What are `x / z` and `y / z`
at that step?
```

```solution
import math

import matplotlib.pyplot as plt


def comet_position(angle):
    return 4 * math.cos(angle), -1, 6 + 1.5 * math.sin(angle)


xs, ys, depths = [], [], []
for step in range(60):
    x, y, z = comet_position(step * 2 * math.pi / 60)
    xs.append(x / z)
    ys.append(y / z)
    depths.append(z)
plt.figure(figsize=(6, 3))
plt.scatter(xs, ys, s=[600 / z ** 2 for z in depths])
plt.gca().set_aspect("equal")
print(min(depths))
---
The cell prints `4.5`, the minimum depth. At three quarters of
a turn, sine is $-1$ and cosine is zero. That puts the centre
at $(0, -1, 4.5)$ in the scene.

Dividing by 4.5 gives $(0, -2/9)$ on screen, about 0.222 units
below the centre. In Python the first coordinate may be very
close to zero because the angle is rounded.

```

</div>

## From earlier

**9.** In *What a matrix does to a picture* we used matrices
to move points. Looking down on the hoop, take the centre as
the origin and write the sideways coordinate first and the
depth offset second.

Which rotation matrix takes the column vector $(r, 0)$ to
$(r\cos\theta, r\sin\theta)$? Here $r$ is the hoop's radius.

<details class="dl-answer"><summary>answer</summary>

For a turn through $\theta$ we can use

$$\begin{bmatrix}\cos\theta & -\sin\theta \\ \sin\theta & \cos\theta\end{bmatrix}.$$

Multiplying by the column vector $(r, 0)$ gives us $r$ times
the first column. That's $(r\cos\theta, r\sin\theta)$, the
two offsets used in `ball_position`.

</details>

**10.** The flip-book uses a loop to draw 10 frames over one
turn. How far does the angle advance per frame in degrees and
in radians? You could check the step from frame 10 back to
frame 1 as well.

<details class="dl-answer"><summary>answer</summary>

36°, since $360 / 10 = 36$. In radians it is $2\pi / 10 \approx 0.628$,
the step in `index * 2 * math.pi / 10`. Frame 10 uses index 9,
so its angle is 324°. One more step brings us to 360°, back
where frame 1 started.

</details>
