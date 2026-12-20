---
title: "Make it: a photo filter, or a sprite that moves"
year: "2026-2027"
version: 2026.12.20.1
worlds:
  photos: Photographs, and the filters that change them.
  pixel-art: Pictures made of small squares, the way a screen draws them.
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
datasets: [grace-hopper]
---

# Make it: a photo filter, or a sprite that moves

Can we change a picture with a matrix and then get the original back?

Choose a project that interests you. It might be a new tint for a
portrait, a jumping sprite, a ship coming in to dock or a moon in
orbit. The numbers behind the picture will help us test the undo.

## A first step

Let's start with an arrow pointing up. Each step turns it 45°
anticlockwise. The loop draws the arrow **before** it turns it.

Which way will the eighth arrow point? You could sketch the first
few directions before running the cell.

```python exec
id: a-first-step-1
import math

import matplotlib.pyplot as plt
import numpy as np

arrow = np.array([(0, 1), (0.6, 0), (0.2, 0), (0.2, -1), (-0.2, -1), (-0.2, 0), (-0.6, 0)])
angle = math.radians(45)
step = np.array([[math.cos(angle), -math.sin(angle)],
                 [math.sin(angle), math.cos(angle)]])

plt.figure(figsize=(9, 2))
plt.axis("off")
frame = arrow
for k in range(8):
    shape = frame + np.array([3 * k, 0])
    plt.fill(shape[:, 0], shape[:, 1])
    frame = frame @ step.T
plt.gca().set_aspect("equal")
```

The first drawing shows the starting position. By the eighth
drawing the arrow has turned seven times, so it points up and to
the right. What would you expect to see if you changed `range(8)`
to `range(9)`?

Each row of `frame` holds the coordinates of one corner.
`frame @ step.T` turns all the corners together. Since the points are
rows, we use the transpose `step.T` on the right.
Adding `[3 * k, 0]` spaces out the drawings. Only `shape` gets
that shift, so it has no effect on the next turn.

## Make it yours

In your chosen world, start with an effect you'd like to see.
You can adapt an example or design your own matrix.

- **Show the change.** Put the original and your version side by
  side, or show several stages of a movement.
- **Explain one matrix.** For a matrix called `step`, you can
  find the determinant with `np.linalg.det(step)`. What does it
  tell you about your design? For a 2D move, a determinant of
  2 or −2 means the area doubles. For a colour filter, the matrix
  acts on the colours and leaves the picture's dimensions alone.
- **Test the undo.** Keep the original numbers. If the determinant
  is non-zero, try reversing one step with `np.linalg.inv`.
  You can compare the result with your starting values using
  `np.allclose`. It allows for small rounding differences.
  If the determinant is zero, there's no inverse that works for
  every input. Can you find two different inputs that give the
  same output?

<div class="dl-world" data-world="photos">

The picture on the left is a greyscale version of James S. Davis's
portrait of Grace Hopper. Each pixel starts with the same value for
red, green and blue. On the right, a sepia filter gives the portrait
a warm brown tint.

Each row of `sepia` mixes the three input values to make one output
value. The first row makes red, the second green and the third blue.
For a cooler tint, which row would you change first? You could also
try a filter that leaves the portrait grey but changes its brightness.

```python exec
id: make-it-yours-1--photos
import matplotlib.pyplot as plt
import numpy as np

text = await load_text("grace-hopper.csv")
grey = np.array([[int(value) for value in line.split(",")] for line in text.splitlines()])
photo = np.stack([grey, grey, grey], axis=-1)

sepia = np.array([[0.393, 0.769, 0.189],
                  [0.349, 0.686, 0.168],
                  [0.272, 0.534, 0.131]])
toned = photo @ sepia.T
print("determinant:", np.linalg.det(sepia))

plt.figure(figsize=(6, 4))
plt.axis("off")
plt.imshow(np.clip(np.hstack([photo, toned]) / 255, 0, 1))
```

The starter prints a determinant of about `1.21e-7`, or 0.000000121.
The filter has an inverse, but its rows are almost scaled copies of
one another. The inverse can magnify small changes in the colours.

The largest red value in `toned` is about 345 with this filter.
The last line divides by 255 and limits the result to the range
0 to 1 for display.
`toned` keeps the full values. Does it matter which version we
use to undo the filter?

<details class="dl-hint"><summary>Comparing two versions of the portrait</summary>

The filter acts on the right, so you can apply its inverse with
`toned @ np.linalg.inv(sepia).T`. Compare the result with `photo`.

Now try the same check with `np.clip(toned, 0, 255)` in place of
`toned`. That keeps the original scale but cuts off values outside
the display range. A pixel with a red value above 255 is a good
place to look for a difference.

</details>

</div>

<div class="dl-world" data-world="pixel-art">

A sprite is a small picture we can move around a scene. Here each
`X` marks the centre of a square. The minus sign in `(x, -y)` puts
each new row below the last one.

The cell draws one pose. You could make the sprite spin, stretch
as it jumps or squash as it lands. For a mirror flip, try removing
one `X` on the left first. The original sprite is symmetrical.

```python exec
id: make-it-yours-1--pixel-art
import matplotlib.pyplot as plt
import numpy as np

rows = ["..X...X..",
        "...X.X...",
        "..XXXXX..",
        ".XX.X.XX.",
        "XXXXXXXXX",
        "X.XXXXX.X",
        "X.X...X.X",
        "...X.X..."]
sprite = np.array([(x, -y) for y, row in enumerate(rows)
                   for x, square in enumerate(row) if square == "X"], dtype=float)

plt.figure(figsize=(3, 3))
plt.axis("off")
plt.scatter(sprite[:, 0], sprite[:, 1], marker="s", s=150)
plt.gca().set_aspect("equal")
```

For a landing, one possibility is `np.array([[1.2, 0], [0, 0.8]])`.
Imagine a rectangle joining four of the square centres. Would making it 20%
wider and 20% shorter leave its area unchanged?

<details class="dl-hint"><summary>Drawing a sequence of poses</summary>

You could borrow the arrow loop, starting with `frame = sprite`.
Use `plt.scatter` inside the loop to draw each pose. This sprite
is nine columns wide, so try a wider gap than the arrow's three
units. A wider figure can help too.

The matrix moves the centres. The squares themselves keep the size
set by `s=150`, so they may overlap or move apart.

</details>

</div>

<div class="dl-world" data-world="starships">

The code shifts the ship ten units to the right. Each step
turns the whole drawing 15° anticlockwise about the origin and
multiplies every distance from the origin by 0.9. The ship gets
smaller as it spirals in.

How would you change the approach? You could make the ship circle
at a constant distance or change how tightly it spirals.

```python exec
id: make-it-yours-1--starships
import math

import matplotlib.pyplot as plt
import numpy as np

ship = np.array([(0, 4), (1, 1), (2, -1), (1, -0.5), (-1, -0.5), (-2, -1), (-1, 1)])
angle = math.radians(15)
step = 0.9 * np.array([[math.cos(angle), -math.sin(angle)],
                       [math.sin(angle), math.cos(angle)]])

plt.figure(figsize=(5, 5))
for k in range(0, 24, 3):
    frame = (ship + np.array([10, 0])) @ np.linalg.matrix_power(step, k).T
    plt.fill(frame[:, 0], frame[:, 1], alpha=0.6)
plt.gca().set_aspect("equal")
```

The loop draws steps 0, 3, 6 and so on up to 21. The determinant
of `step` tells you what to multiply the area by for **one** step.
What fraction of the ship's area remains from one drawing to the next?

<details class="dl-hint"><summary>Flying back to the previous drawing</summary>

`np.linalg.matrix_power(step, k)` combines `k` steps. To go back
from step 6 to step 3, how many times would you need to apply
the inverse? At step 0 the coordinates to compare with are
`ship + np.array([10, 0])`.

</details>

</div>

<div class="dl-world" data-world="space-scenes">

The dot marks the star. The line traces the path of a planet that
turns 3° about the star at each step. Let's add a moon that travels
around the moving planet.

You can choose how far the moon is from the planet and how fast
it goes round. For a target, suppose the moon makes 12 full turns
in the planet's 120 steps. How many degrees does it turn per step?

```python exec
id: make-it-yours-1--space-scenes
import math

import matplotlib.pyplot as plt
import numpy as np


def turn_by(degrees):
    angle = math.radians(degrees)
    return np.array([[math.cos(angle), -math.sin(angle)],
                     [math.sin(angle), math.cos(angle)]])


planet = np.array([np.linalg.matrix_power(turn_by(3), k) @ np.array([5, 0]) for k in range(120)])

plt.figure(figsize=(5, 5))
plt.plot(planet[:, 0], planet[:, 1])
plt.plot([0], [0], "o", markersize=12)
plt.gca().set_aspect("equal")
```

The first point is the starting position. The last is at step 119,
one step short of a full turn. You can include step 120 to see
whether both paths close.

<details class="dl-hint"><summary>Keeping the moon beside the planet</summary>

An **offset** tells us where the moon is relative to the planet.
For example, `[1, 0]` starts it one unit to the right. You can adapt
the calculation for `planet` to turn this shorter vector. Here the
matrix goes on the left of a single vector.

At each step `k`, add the rotated offset to `planet[k]` to get the
moon's position. To check the undo, subtract `planet[k]` first,
then reverse the turn on the offset. Which distance should stay
constant as the moon moves?

</details>

</div>

## If you want more

- Do two changes in succession. Can you combine their matrices
  with `@` to get the same result? Try reversing the order.
- The arrow returns to its starting direction after eight turns.
  Can you find a different matrix whose eighth power is the identity?
  Check whether it brings every point back any sooner.
- Try giving two rows of a matrix the same values. What information
  does the new matrix lose? You could test it on a pair of points
  or colours of your own.

## Show somebody

You could show someone your picture or keep a note for yourself.
To save the whole figure, you can use your browser's image menu
or take a screenshot.

A single detail can help explain your design. You might follow one
pixel as it changes colour or one corner as it turns. How did the
result compare with what you expected? The numbers from your test
can help you explain which changes you could undo.
