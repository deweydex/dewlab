---
title: "How far apart? Distance, midpoint and Pythagoras — Practice"
practice_for: how-far-apart
year: "2026-2027"
version: 2026.12.30.1
---

# How far apart? Distance, midpoint and Pythagoras — Practice

Could a camera miss an entire eclipse between photographs?
Problem 15 uses the game’s collision test to explore the question.

You could start with a prediction in the warm-up, investigate two
functions that pass their first test in problems 6 and 12, or take
the frame-by-frame puzzles in 13 and 15 together.

The toolkit brings in `distance` and `midpoint` from the lesson and
`slope` from [Straight lines](tutorial:straight-lines). The working
cells import `math` separately. You can paste a short example into
the working cell for its section and change the numbers there.

## Warm-up

The warm-up cell has room for your own tests too.

```python exec
id: how-far-practice-warm-up
import math
# Try things here
```

**1. Predict.** What does each line print?

```python
print(distance((1, 1), (4, 5)))
print(midpoint((0, 0), (8, 2)))
print(distance((-2, 0), (3, 0)))
```

<details class="dl-answer"><summary>answer</summary>

The three lines print `5.0`, `(4.0, 1.0)` and `5.0`.

Two journeys have the same length. The first goes 3 across and 4 up.
The last stays on one row, from $-2$ to 3. Squaring the difference
and taking the *square root*{.term} gives 5 in either direction.
The middle line gives a position, halfway along the segment.

</details>

**2. Make.** A rectangular image from a telescope is 105 pixels wide
and 68 pixels high. Could a straight streak 126 pixels long fit
entirely inside the image? Treat the image as a rectangle with
continuous coordinates, measured from its edges.

<details class="dl-answer"><summary>answer</summary>

```python
print(distance((0, 0), (105, 68)))
```

The longest straight line we can fit runs between opposite corners.
The sides meet at a *right angle*{.term}, so the diagonal is the
*hypotenuse*{.term}. Its length is $\sqrt{105^2 + 68^2} = \sqrt{15649}$,
about 125.1 pixels. Even on the diagonal we’d lose part of the streak.

</details>

**3. Explain.** To check a corner of a room, mark a point 3 m
from the corner along one wall and another 4 m along the other.
Both marks are at floor level. Why would 5 m between the marks
indicate a right angle? What would 4.8 m suggest?

<details class="dl-answer"><summary>answer</summary>

With a right angle, the marks would be $\sqrt{3^2 + 4^2} = 5$ metres
apart. Now imagine the walls as two arms of a hinge. Keep the marks
fixed on the arms. Opening the hinge wider moves the marks further
apart. Closing the hinge brings them closer.

So 5 m picks out the right angle, while 4.8 m suggests an angle
smaller than $90^\circ$.

</details>

**4. Predict.** A circle has centre $(0, 0)$ and *radius*{.term} 5.
Which two values will Python print? Then decide whether the first
point lies inside the circle or exactly on its edge. What extra
information do you need beyond the first printed value?

```python
print(distance((0, 0), (3, 4)) <= 5)
print(distance((0, 0), (3, 4.1)) <= 5)
```

<details class="dl-answer"><summary>answer</summary>

`True` and then `False`.

`True` could mean inside or on the edge. The distance from the
centre to $(3, 4)$ is exactly 5, so the point lies on the edge.
$(3, 4.1)$ is about 5.08 from the centre, just
outside.

</details>

## Core

You can use this cell for the examples below. Problems 6 and 12
have their own editable functions.

```python exec
id: how-far-practice-core
import math
# Your working for problems 5 to 12
```

**5. Make.** A 55-inch screen has a diagonal of 55 inches.
Its width and height are in the ratio 16 to 9. Would the screen
itself fit in a space 120 cm wide? Find the width and height in
inches and centimetres. One inch is 2.54 cm.

<details class="dl-hint"><summary>Scaling a smaller rectangle</summary>

Start with a rectangle 16 inches wide and 9 inches high. You can
find the diagonal with `distance((0, 0), (16, 9))`. What factor
would stretch the diagonal to 55 inches? To keep the shape, the
width and height need the same factor.

</details>

<details class="dl-answer"><summary>Checking the fit</summary>

```python
small_diagonal = distance((0, 0), (16, 9))
times_bigger = 55 / small_diagonal
width = 16 * times_bigger
height = 9 * times_bigger
print(round(small_diagonal, 2), round(times_bigger, 3))
print(round(width, 1), round(height, 1), "inches")
print(round(width * 2.54, 1), round(height * 2.54, 1), "cm")
print(distance((0, 0), (width, height)))
```

The smaller diagonal is about 18.36 inches. Multiplying all three
lengths by about 2.996 gives a screen 47.9 inches wide and 27.0 inches
high, or about 121.8 cm by 68.5 cm. The screen is nearly 2 cm too
wide. The last line checks the diagonal using the unrounded lengths
and prints `55.0`.

</details>

**6. Fix.** A test can pass even when a formula is incomplete.
`distance_again` gives 1 for a step from $(0, 0)$ to $(0, 1)$.
For a move of 3 across and 4 up, the function gives 25. What does
25 measure? How could you change the function to return a length?

```python exec
id: how-far-practice-fix-distance
def distance_again(p, q):
    """Return the straight-line distance between the points p and q."""
    x1, y1 = p
    x2, y2 = q
    return (x2 - x1) ** 2 + (y2 - y1) ** 2
```

```inputs
distance_again((0, 0), (0, 1))    # one step up
distance_again((0, 0), (3, 4))    # the 3, 4, 5 triangle
```

```solution
import math

def distance_again(p, q):
    """Return the straight-line distance between the points p and q."""
    x1, y1 = p
    x2, y2 = q
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
---
The first version returns $c^2$, the area of a square whose side is
the distance we want. `math.sqrt` takes us from the area, 25, back
to the side length, 5.

A distance of 1 hides the missing step because $1^2 = 1$. Can you
find another distance where the two versions agree? Try using the
same point twice.
```

**7. Another way.** In the lesson’s first arrangement of triangles,
the tilted square has corners at $(3, 0)$, $(7, 3)$, $(4, 7)$ and
$(0, 4)$. Can we recover the same *area*{.term} by squaring the
length of one side? Use `distance` to measure the side. Then check
whether all four lengths agree.

<details class="dl-answer"><summary>answer</summary>

```python
tilted = [(3, 0), (7, 3), (4, 7), (0, 4)]
side = distance(tilted[0], tilted[1])
print(side, side ** 2)
for position in range(4):
    print(distance(tilted[position], tilted[(position + 1) % 4]))
```

Each side measures 5.0, so the square has area 25. The expression
`(position + 1) % 4` takes us from index 3 back to 0 for the final
side. The `%` operator gives the remainder, as in
[Numbers a computer can hold](tutorial:numbers-a-computer-can-hold).

This checks our calculation against the picture. We used Pythagoras’
theorem inside `distance`, so we can’t use this result to prove the
theorem. And four equal sides alone would still allow a shape with
sharp corners.

</details>

**8. Make.** A rover points a laser rangefinder at the spot where
a vertical wall meets the roof of a cave. The beam measures the
straight-line distance to the spot. The spot is 6 m above the
sensor, and the sensor is a quarter of the 6 m rise out from
the wall.

How far does the beam travel to reach the spot? If we used the
reading as the vertical height above the sensor, how far off
would we be?

<details class="dl-answer"><summary>answer</summary>

```python
height = 6
out_from_wall = height / 4
print(out_from_wall, distance((0, 0), (out_from_wall, height)))
```

The horizontal distance is 1.5 m. The beam travels about 6.18 m
to the roof. Using the sloping distance as the height would put
the roof about 18 cm too high.

</details>

**9. Predict.** A drone flies between two points on a flat map
marked in kilometres. One route stops at a charger. Predict the
two printed lengths. Then try moving the charger. Where could
the drone stop without adding any distance?

```python
base, charger, drop_point = (0, 0), (6, 8), (12, 0)
print(distance(base, drop_point))
print(distance(base, charger) + distance(charger, drop_point))
```

<details class="dl-answer"><summary>answer</summary>

`12.0` and `20.0`.

Each leg via the charger is 10 km. To match the direct 12 km
journey, the charger must lie on the line segment joining the
endpoints. Try $(6, 0)$ and $(18, 0)$. Both lie on the same line,
but the second stop takes the drone past its destination and back,
a total of 24 km.

</details>

**10. Explain.** Moving from $(9, 5)$ to $(2, 5)$, we used `abs()`
to turn $-7$ into 7. Why does `distance` never need
`abs()`, even when a difference is negative?

<details class="dl-answer"><summary>answer</summary>

Squaring gives the same result for either direction,
$(-7)^2 = 7^2 = 49$. The square root returns the non-negative
length, so `math.sqrt((-7) ** 2)` gives `7.0`. If both points
coincide, the length is zero.

</details>

**11. Make.** Two routers on a campus map are at $(100, 40)$
and $(340, 220)$ in metres. A relay at $(310, 10)$ is equally
far from both. Is the relay halfway between them? Find the
midpoint and compare the distances from each proposed site
to the routers.

<details class="dl-answer"><summary>answer</summary>

```python
library_router = (100, 40)
hall_router = (340, 220)
relay = midpoint(library_router, hall_router)
print(relay, distance(relay, library_router), distance(relay, hall_router))
```

The midpoint is $(220, 130)$, 150 m from each router. At
$(310, 10)$ both distances are $\sqrt{210^2 + 30^2}$, about
212.1 m. Moving the relay off the line can keep the distances
equal while making both longer.

</details>

**12. Fix.** This version of `midpoint` gives $(2, 2)$ for $(0, 0)$ and
$(4, 4)$. For the two players, at $(2, 1)$ and $(10, 7)$, it does not
give $(6, 4)$. What does it do with the second pair of points, and
what needs to change?

```python exec
id: how-far-practice-fix-midpoint
def midpoint_again(p, q):
    """Return the point halfway between the points p and q."""
    x1, y1 = p
    x2, y2 = q
    return (x1 + x2 / 2, y1 + y2 / 2)
```

```inputs
midpoint_again((0, 0), (4, 4))     # from the origin
midpoint_again((2, 1), (10, 7))    # the two players
```

```solution
def midpoint_again(p, q):
    """Return the point halfway between the points p and q."""
    x1, y1 = p
    x2, y2 = q
    return ((x1 + x2) / 2, (y1 + y2) / 2)
---
For the two players, the first version gives `(7.0, 4.5)`. Division
comes before addition, as on
[Numbers a computer can hold](tutorial:numbers-a-computer-can-hold#which-comes-first),
so `x1 + x2 / 2` halves only `x2`. Brackets make Python add first.

When the first point is $(0, 0)$, adding zero before or after
division gives the same answer. Try swapping the players. The
midpoint should stay put. Does the first version pass that test?
```

## Stretch

Frame 0 shows the starting position in problems 13 and 15.
The stretch cell imports `random` for the comparison in problem 14.

```python exec
id: how-far-practice-stretch
import math
import random
# Your working for problems 13 to 16
```

**13. Make.** In the game, the right-hand wall of the screen is the
*vertical line*{.term} $x = 300$. A ball of radius 10 starts with its centre at
$(200, 150)$ and moves 12 pixels right each frame. The distance from
the ball's centre to the wall is `abs(300 - x)`. In which frame does
the program first record contact or overlap? How far beyond the
wall is the leading edge then? Assuming steady motion, when
does the edge first reach the wall?

<details class="dl-answer"><summary>answer</summary>

```python
ball_radius = 10
for frame in range(12):
    x = 200 + 12 * frame
    gap = abs(300 - x)
    if gap <= ball_radius:
        print("frame", frame, "centre at x =", x, "overlap", ball_radius - gap)
        break
```

The centre moves from $x = 284$ in frame 7 to $x = 296$ in
frame 8. The leading edge is 10 pixels further right, so it
moves from 294 to 306. The edge reaches 300 halfway between
the two frames. By the first recorded hit in frame 8, the
ball extends 6 pixels beyond the wall.

</details>

**14. Another way.** Can we test for a hit without taking a
square root? Try writing `touch_without_root` using

$$(x_2 - x_1)^2 + (y_2 - y_1)^2 \le (r_1 + r_2)^2.$$

Compare your function with a version using `distance` on 10,000
random pairs of circles. What could a single disagreement tell us?
What would a run with no disagreements leave open?

<details class="dl-hint"><summary>Two tests on the same circles</summary>

Use `random.randint` to choose two centres and two positive radii.
Pass the same four arguments to both functions. An `assert` can
stop the loop if the results differ.

It’s also worth choosing a pair by hand where the edges just touch.
A random sample might miss the difference between `<` and `<=`.

</details>

<details class="dl-answer"><summary>answer</summary>

```python
def touch_with_root(centre_a, radius_a, centre_b, radius_b):
    """Return True when two circles touch or overlap."""
    return distance(centre_a, centre_b) <= radius_a + radius_b

def touch_without_root(centre_a, radius_a, centre_b, radius_b):
    """Return True when two circles touch or overlap, with no square root."""
    x1, y1 = centre_a
    x2, y2 = centre_b
    return (x2 - x1) ** 2 + (y2 - y1) ** 2 <= (radius_a + radius_b) ** 2

hits = 0
for trial in range(10000):
    centre_a = (random.randint(0, 200), random.randint(0, 200))
    centre_b = (random.randint(0, 200), random.randint(0, 200))
    radius_a = random.randint(1, 50)
    radius_b = random.randint(1, 50)
    same = touch_with_root(centre_a, radius_a, centre_b, radius_b)
    assert same == touch_without_root(centre_a, radius_a, centre_b, radius_b)
    if same:
        hits = hits + 1
print("They agree every time.", hits, "of the pairs touched.")
```

The variable `same` holds the first function’s answer to “Did the
circles touch?” The `assert` checks agreement. The final count tells
us how many pairs touched and can vary between runs.

One disagreement would give us a case to investigate. Agreement on
10,000 pairs still leaves other cases untested. The mathematical
reason the two tests agree is that the distance and the sum of the
radii are both non-negative. Squaring preserves their order.
For negative numbers we’d need more care, since $-6 < 5$ but $36 > 25$.

</details>

**15. Explain.** Could a camera miss an eclipse? In a model, a
dark disc of radius 10 pixels moves across the image of a star
of radius 25 pixels. The star’s centre is $(0, 0)$. Each photograph
captures one instant. Between photographs the disc moves 100 pixels
to the right at a steady speed. We’ll assume the star’s brightness
stays constant and the disc blocks all light behind it.

The code reuses the name `ball_now` for the dark disc’s centre.
Predict the three positions and the three `True` or `False` values.
Run the code to check. For what fraction of the time between the
first two photographs does the disc block at least some light?

```python
for frame in range(3):
    ball_now = (-60 + 100 * frame, 0)
    print(frame, ball_now, distance(ball_now, (0, 0)) <= 10 + 25)
```

<details class="dl-answer"><summary>answer</summary>

The disc’s centre moves from $(-60, 0)$ to $(40, 0)$ to $(140, 0)$. Every row
ends in `False`. Even the closest photograph puts the centres 40
pixels apart, beyond the limit of 35.

Halfway between the first two photographs the centre is at $(-10, 0)$.
The dark disc fits entirely inside the star’s image and blocks some
of the light. Overlap starts as the centre passes $x=-35$ and ends
at $x=35$. That’s 70 pixels of a 100-pixel journey. The star looks
dimmer for 70% of the interval, yet both photographs miss the dip.
In the game we called this *tunnelling*{.term}.

An extra photograph halfway through would catch this crossing.
A disc that just grazes the star could still slip between photographs.
For a straight path we could instead find the closest point on the
segment between two recorded positions and test the distance there.

</details>

**16. Explain.** Suppose the tilted shape in the lesson had four
equal sides but two sharp corners. Which part of the argument for
Pythagoras’ theorem would fail? You could explain with a sketch or
by marking angles on a copy of the picture.

<details class="dl-answer"><summary>Why the corners matter</summary>

Four equal sides of length $c$ give us a rhombus. If we push the
top of a square sideways while keeping the side lengths fixed,
the height falls below $c$. The area would then be less than $c^2$.

In the frame, each *right-angled triangle*{.term} has two smaller
angles adding to 90 degrees. At every corner of the tilted shape
those two angles and the corner fill a straight angle of 180 degrees.
The corner must therefore measure 90 degrees. Now we can use $c^2$
for the area. This step completes the *proof*{.term} for any lengths
of the two shorter sides.

</details>

<aside class="dl-note" id="how-far-practice-note-garfield">

**A different arrangement.** In 1876 James Garfield published a
[proof using a trapezium](https://old.maa.org/press/periodicals/convergence/mathematical-treasure-james-a-garfields-proof-of-the-pythagorean-theorem).
Can you spot where the two smaller angles of the original triangle
meet in his arrangement?

</aside>
