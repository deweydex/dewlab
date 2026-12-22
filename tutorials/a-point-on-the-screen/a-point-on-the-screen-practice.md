---
title: "Perspective projection: dividing by depth — Practice"
practice_for: a-point-on-the-screen
year: "2026-2027"
version: 2026.12.20.1
---

# Perspective projection: dividing by depth — Practice

A flat picture can tell us where a point appears. Can it also tell
us how far away the point is?

You can sketch the scene, work with the numbers or try changes in
Python. We'll use a screen one unit in front of the camera except
in problem 4.

## Dividing by depth

**1.** A point is three units to the right, one and a half up
and six ahead. Which pair of numbers do you expect the cell to
print for $(3, 1.5, 6)$?

This cell also defines `project` for the rest of the page.

```python exec
id: dividing-1
def project(x, y, z):
    return x / z, y / z


print(project(3, 1.5, 6))
```

<details class="dl-answer"><summary>answer</summary>

The cell prints `(0.5, 0.25)`. Dividing by 6 gives $3/6 = 0.5$
and $1.5/6 = 0.25$. The point appears to the right of the centre
and a little above it.

</details>

**2.** Two posts run from $y = -1$ to $y = 1$. One stands at
depth 4 and the other at depth 12. How tall is each on screen?
You could compare the depths first to predict how the heights
will compare.

<details class="dl-answer"><summary>answer</summary>

The near post runs from $-1/4$ to $1/4$ on the screen. Its
height is $2/4 = 0.5$. The far post runs from $-1/12$ to $1/12$,
so its height is $2/12$, about 0.167.

The far post is at three times the depth, so it appears one third
as tall. Measuring just the top's distance from the centre line
would give only half of each height.

</details>

**3.** A point appears at $(0.2, 0.1)$ on the screen. Where could
it be in the scene if its depth is 10?

Now try a depth of 3 for the same screen position. What could
we tell from the picture alone?

<details class="dl-hint"><summary>Working backwards from the screen</summary>

At depth 10 we know $x/10 = 0.2$. Which operation undoes that
division? The same idea works for $y$.

</details>

<details class="dl-answer"><summary>answer</summary>

At depth 10 we get $x = 0.2 \times 10 = 2$ and $y = 0.1 \times 10 = 1$.
The point is $(2, 1, 10)$. At depth 3 we get $(0.6, 0.3, 3)$.

Both points lie on the same line of sight. Any positive depth
would give us another possible point, so the two screen coordinates
alone can't tell us which one we saw.

</details>

**4.** Imagine the screen as a sheet of glass. We move the glass
from one unit to two units in front of the eye, keeping the eye
and the point $(3, 1.5, 6)$ still. Where on the glass would the
point appear now?

<details class="dl-hint"><summary>Using the side view</summary>

A sketch from the side gives us two similar triangles. The full
triangle has base 6 and height 1.5. At the glass, the smaller
triangle now has base 2. What height gives the same ratio?

The function `project` assumes the glass is one unit away.
How could you scale its answer for this sketch?

</details>

<details class="dl-answer"><summary>answer</summary>

The height on the glass is $2 \times 1.5/6 = 0.5$.
Looking from above gives the horizontal coordinate
$2 \times 3/6 = 1$. The point appears at $(1, 0.5)$.

Both coordinates have doubled compared with problem 1. Moving the
glass further from the eye has the opposite effect to moving the
point further ahead while keeping its $x$ and $y$ fixed.

</details>

## Very near

**5.** The glass is back at one unit. This time a post stands
straight ahead at $x = 0$, between the eye and the glass. Its
depth is 0.5. The foot is at $y = -1$ and the top at $y = 1$.

Imagine extending the line of sight through each end until it
meets the glass. Where will the two ends land? The cell uses
`project` from problem 1.

```python exec
id: very-near-1
print(project(0, -1, 0.5), project(0, 1, 0.5))
```

```predict
Where do the post's ends land?

- Between -1 and 1, like the other posts
  - Compare the depth of this post with the depth of the glass.
- Beyond -1 and 1, off the edge of a screen that runs from -1 to 1
  - Dividing by 0.5 doubles the distance from the centre here.
- At 0
  - The horizontal coordinate is zero. What happens to the vertical ones?
```

<details class="dl-answer"><summary>answer</summary>

The cell prints `(0.0, -2.0) (0.0, 2.0)`. Both ends are outside
the picture, one below it and one above it.

Would the whole post disappear? On a screen running from −1 to 1
in each direction, a line joining those points would still cross
the middle. The roadside posts in the lesson were off to the sides.
This one is directly ahead.

</details>

## From earlier

**6.** What will Python do with `project(1, 1, 0)`? You can add
that call on a new line in the cell above. In the traceback, the
list of calls leading to the error, look for the line that supplied
the zero and the line where the calculation stopped.

<details class="dl-answer"><summary>answer</summary>

The last line says `ZeroDivisionError: division by zero`.
Inside `project`, Python reaches `return x / z, y / z` and stops
at the first division. The call `project(1, 1, 0)` further up the
traceback shows where the zero came from.

For a comparison, try `print(project(1, 1, -1))` in place of
the line that raised the error. Python prints `(-1.0, -1.0)`.
The division works even though the point is behind the camera.

</details>
