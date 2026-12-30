---
title: "How far apart? Distance, midpoint and Pythagoras"
year: "2026-2027"
version: 2026.12.30.1
covers:
  straight-across-and-straight-up:
    covers: [MIT-4.3]
    touches: [MIT-4.4]
  squares-on-the-sides-pythagoras:
    covers: [MIT-4.4]
    touches: [MIT-1.2, PDP-LO10]
  the-distance-between-two-points:
    covers: [MIT-4.3, MIT-4.4]
    touches: [PDP-LO8, PDP-LO10]
  halfway-the-midpoint:
    covers: [MIT-4.3]
    touches: [MIT-4.2, PDP-LO10]
  did-the-ball-hit-the-player:
    covers: [MIT-4.3]
    touches: [PDP-LO6, MIT-6.2]
---

# How far apart? Distance, midpoint and Pythagoras

A ball travels straight through the centre of a player in a game.
The game records no hit. Could the distance calculation be right?

A *frame* is one picture in the game. We’ll build a test for a hit
in a single frame, then see what the test can miss between frames.
In the animation you can change the speed by just one pixel per
frame and see whether the game changes its decision.

Along the way we’ll use four triangles to explain Pythagoras’ theorem
and add two tools to the toolkit. `distance` measures the straight
line between two points. `midpoint` finds the spot halfway along it.

> **Reading the screen.** We’ll use the flat grid from
> [Straight lines](tutorial:straight-lines). One step right or up is
> one *pixel*{.term}. A point such as $(100, 50)$ is 100 pixels to the
> right of the origin and 50 pixels above it.

## Warm-up

The first question is from
[Straight lines](tutorial:straight-lines#slope-between-any-two-points),
and the second from
[Measuring rooms and tins](tutorial:measuring-rooms-and-tins#triangles-half-a-rectangle).

```question
id: how-far-warm-up-1
type: fill-in-the-blank

From (1, 2) to (3, 8) the rise is 6 and the run is 2. Written as a
whole number, the slope is {3}.
```

```question
id: how-far-warm-up-2
type: multiple-choice
answer: 1

A triangle has a square corner. The two sides that meet at that corner
are 3 m and 4 m long. What is its area?

- 6 m²
  - Two copies of the triangle fill a 3 m by 4 m rectangle.
- 7 m²
  - Adding 3 m and 4 m gives a length. How could we use both lengths to find an area?
- 12 m²
  - This is the whole 3 m by 4 m rectangle, and the triangle is half of it.
- 5 m²
  - 5 m is the third side, the long one across from the square corner.
```

## Straight across and straight up

On the same row, $(2, 5)$ and $(9, 5)$ are 7 pixels apart.
Going right gives a change of $9 - 2 = 7$ in $x$. Going left gives
$2 - 9 = -7$. The sign tells us the direction. For distance we want
the size of the change, so we can use `abs(-7)` from
[How likely is it?](tutorial:how-likely-is-it). In a column we’d use
the change in $y$.

The player’s centre is at $(100, 50)$ and the ball’s centre is at
$(130, 90)$. Moving 30 pixels right and 40 up takes us from one to
the other in 70 pixels. How much shorter could the direct route be?

The next cell draws both arrangements for $a = 3$ and $b = 4$.
It uses `plt` from the first cell. As you compare the pictures,
look for a way to find the unshaded *area*{.term} without measuring
the tilted square.

```python exec
id: how-far-across-1
import matplotlib.pyplot as plt

player = (100, 50)
ball = (130, 90)
corner = (130, 50)
plt.plot([player[0], corner[0]], [player[1], corner[1]], color="orange", label="across: 30")
plt.plot([corner[0], ball[0]], [corner[1], ball[1]], color="green", label="up: 40")
plt.plot([player[0], ball[0]], [player[1], ball[1]], marker="o", label="straight: ?")
plt.axis("equal")
plt.legend()
```

The three lines make a triangle with a square corner where across meets
up. A square corner is a *right angle*, 90 degrees, and a triangle with
one is a *right-angled triangle*. Its longest side, the one opposite the
right angle, is the *hypotenuse*. The straight line we want is the
hypotenuse.

## Squares on the sides: Pythagoras

In [Measuring rooms and tins](tutorial:measuring-rooms-and-tins#wrapping-it-surface-area)
we found the sloping length of a *cone*{.term}. The same rule will
give us the length of the diagonal on screen. Let’s see why the rule
works.

Take a right-angled triangle with short sides $a$ and $b$, and
hypotenuse $c$. Make four copies of it, and a square frame with sides
$a + b$. There are two ways to lay the four triangles in the frame:

1. **One in each corner**, turned so that their long sides make a tilted
   square in the middle. The space left over is one square, with side
   $c$.
2. **In two pairs**, each pair making an $a$ by $b$ rectangle, in two
   opposite corners. The space left over is two squares, one with side
   $a$ and one with side $b$.

The cell draws both, with $a = 3$ and $b = 4$. Before you run it, can
you say why the white space in the two pictures must have the same
*area*{.term}?

```python exec
id: how-far-squares-1
first_way = [[(0, 0), (3, 0), (0, 4)], [(3, 0), (7, 0), (7, 3)],
             [(7, 3), (7, 7), (4, 7)], [(4, 7), (0, 7), (0, 4)]]
second_way = [[(4, 0), (7, 0), (7, 4)], [(4, 0), (4, 4), (7, 4)],
              [(0, 4), (4, 4), (4, 7)], [(0, 4), (0, 7), (4, 7)]]

figure, (left, right) = plt.subplots(1, 2, figsize=(8, 4))
for panel, triangles in [(left, first_way), (right, second_way)]:
    panel.plot([0, 7, 7, 0, 0], [0, 0, 7, 7, 0], color="black")
    for corners in triangles:
        panel.add_patch(plt.Polygon(corners, facecolor="lightblue", edgecolor="black"))
    panel.set_aspect("equal")
    panel.axis("off")
```

`plt.Polygon` joins the corners of each triangle and `add_patch`
places the triangle in the frame. Both frames have area $7^2 = 49$.
Four triangles cover $4 \times 6 = 24$ square units in each, leaving
25 square units.

There’s a detail worth checking on the left. A shape with four
equal sides could still have two sharp corners. Why must the middle shape be
a square?

At each corner of the middle shape, two blue triangles meet along
the edge of the frame. They bring the two smaller angles of the
original triangle. Together those angles make $90^\circ$, since the
three angles of a triangle add to $180^\circ$ and the right angle
already accounts for $90^\circ$. The straight edge leaves another
$90^\circ$ for the corner between them. So all four corners are
right angles and all four sides have length $c$.

Now we can name the unshaded areas. On the left we have $c^2$.
On the right the two squares give $a^2 + b^2$. Moving the same four
triangles inside the same frame leaves the same area uncovered.

$$c^2 = a^2 + b^2$$

This is *Pythagoras' theorem*. We could change the lengths $a$ and
$b$ and still fit the pieces together. The argument works for every
right-angled triangle, which makes it a *proof*.

The cell prints the two side lengths, the area left after removing
four triangles and the sum of the two smaller squares. For $(5, 12)$,
what numbers do you expect in the last two columns? The calculation
uses `triangle_area` from the toolkit.

```python exec
id: how-far-squares-2
for a, b in [(3, 4), (5, 12), (1, 1), (2.5, 7)]:
    left_over = (a + b) ** 2 - 4 * triangle_area(a, b)
    print(a, b, left_over, a ** 2 + b ** 2)
```

The second row ends in `169.0` and `169`. Python displays the
same area in two forms. For sides 1 and 1 we get an area of 2, so the
hypotenuse has length $\sqrt{2}$.

What breaks if we lose the right angle? For sides 4, 5 and 6, the two
smaller squares have total area $16 + 25 = 41$. The largest square
has area 36. We couldn’t fit those triangles into the corners of our
frame in the same way.

## The distance between two points

For the player and the ball we now know the square of the distance,
$30^2 + 40^2$. To get the length we need the *square root*{.term}.

For points $(x_1, y_1)$ and $(x_2, y_2)$, the changes are $x_2 - x_1$
and $y_2 - y_1$. Squaring removes the signs, so swapping the points
leaves the distance unchanged.

$$d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

This is the *distance formula*. Try turning the formula into Python
in place of `...`. Each point is a *pair*{.term} of coordinates.
`math.sqrt` takes the square root of the number inside its brackets.

```python exec
id: how-far-toolkit-distance
toolkit: yes
import math

def distance(p, q):
    """Return the straight-line distance between the points p and q.

    p and q are (x, y) pairs. distance((0, 0), (3, 4)) is 5.0.
    """
    ...
```

```python toolkit-reference
for: how-far-toolkit-distance
import math

def distance(p, q):
    """Return the straight-line distance between the points p and q.

    p and q are (x, y) pairs. distance((0, 0), (3, 4)) is 5.0.
    """
    x1, y1 = p
    x2, y2 = q
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
```

Before comparing, work out the centre distance you expect for
`distance(player, ball)`. The table runs the same calls with your
function and a worked solution. With the starter unchanged,
`distance` returns `None`. The rows using Python’s own `math.dist`
can still give you numbers to check against.

```inputs
for: how-far-toolkit-distance
distance((0, 0), (3, 4))          # the 3, 4, 5 triangle
distance((3, 4), (0, 0))          # either order
distance((2, 5), (9, 5))          # on one row
distance((6, 6), (6, 6))          # a point is 0 from itself
distance((1, 2), (5, 4))
math.dist((1, 2), (5, 4))         # ...Python's own version
distance((-3, 7), (2, -1.5))
math.dist((-3, 7), (2, -1.5))     # ...Python's own version
distance(player, ball)            # player to ball
math.dist(player, ball)           # ...Python's own version
```

```solution
for: how-far-toolkit-distance
import math

def distance(p, q):
    """Return the straight-line distance between the points p and q.

    p and q are (x, y) pairs. distance((0, 0), (3, 4)) is 5.0.
    """
    x1, y1 = p
    x2, y2 = q
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
```

```hint
for: how-far-toolkit-distance
after: 3 runs
For `distance((0, 0), (3, 4))`, try printing the two differences
inside the function. Their squares add to 25. Which value should
the function return?
```

The centres are 50 pixels apart, a saving of 20 pixels over the
route around the corner.

For another comparison, try a variation on the hall ramp in
[Straight lines](tutorial:straight-lines#the-rule-for-a-ramp).
Keep the rise at 0.3 m and choose a horizontal run of 4.5 m.
`distance((0, 0), (4.5, 0.3))` gives about 4.51 m. The sloping
surface is only about a centimetre longer than the run.

<aside class="dl-note" id="how-far-note-plimpton">

**A puzzle from a clay tablet.** One row of the Babylonian tablet
[Plimpton 322](https://magazine.columbia.edu/article/babylon-revisited)
includes 119 and 169. If 169 is the hypotenuse and 119 is one shorter
side, can you recover the other side? Call the missing length $b$.
As a check, the distance from the origin to $(119, b)$ should be 169.

</aside>

## Halfway: the midpoint

A game camera follows two players at $(2, 1)$ and $(10, 7)$, now
measured in metres. Suppose the camera points at $(3, 8)$. Try
`distance` from each player to this point. Both distances match.
Would you put the camera there to centre the players in the picture?

The *midpoint* lies on the straight path between the players. We
can travel half the horizontal change and half the vertical change.
That gives the mean of the two $x$ values and the mean of the two
$y$ values, just as we shared a total equally in
[What is typical?](tutorial:what-is-typical#share-it-out-equally-the-mean).

$$\left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}\right)$$

Where would you point the camera now? In place of `...`, return
the two coordinates together as a pair.

```python exec
id: how-far-toolkit-midpoint
toolkit: yes
def midpoint(p, q):
    """Return the point halfway between the points p and q, as an (x, y) pair.

    midpoint((2, 1), (10, 7)) is (6.0, 4.0).
    """
    ...
```

```python toolkit-reference
for: how-far-toolkit-midpoint
def midpoint(p, q):
    """Return the point halfway between the points p and q, as an (x, y) pair.

    midpoint((2, 1), (10, 7)) is (6.0, 4.0).
    """
    x1, y1 = p
    x2, y2 = q
    return ((x1 + x2) / 2, (y1 + y2) / 2)
```

The table compares your midpoint with a worked solution. Run your
completed `distance` first. While `midpoint` returns `None`, rows
that need a pair of coordinates can show `TypeError`.

Compare each half of the journey with half the full distance. For
these players we can also check the *slope*{.term} from the start to
the midpoint against the slope from start to finish. On a vertical
line the slope would be undefined, but the midpoint formula still works.

```inputs
for: how-far-toolkit-midpoint
midpoint((2, 1), (10, 7))                        # the camera
distance((2, 1), midpoint((2, 1), (10, 7)))      # from the first player...
distance(midpoint((2, 1), (10, 7)), (10, 7))     # ...and from the second: the same
distance((2, 1), (10, 7)) / 2                    # half the whole way
slope((2, 1), midpoint((2, 1), (10, 7)))         # the slope to the camera...
slope((2, 1), (10, 7))                           # ...and of the whole line: the same
```

```solution
for: how-far-toolkit-midpoint
def midpoint(p, q):
    """Return the point halfway between the points p and q, as an (x, y) pair.

    midpoint((2, 1), (10, 7)) is (6.0, 4.0).
    """
    x1, y1 = p
    x2, y2 = q
    return ((x1 + x2) / 2, (y1 + y2) / 2)
```

The midpoint is $(6, 4)$, 5 m from each player. The full journey
changes $x$ by 8 and $y$ by 6, so the diagonal is 10 m. Our first
choice, $(3, 8)$, lies off the line. Each player is about 7.07 m
away. Equal distances alone leave us with many possible camera positions.

### Your turn

1. How far is $(-2, 3)$ from $(4, -5)$? You could sketch the
   triangle first or use `distance` and look for the triangle afterwards.
2. Find the midpoint of the same two points. Can you find another
   point equally far from both ends?
3. A rover can move along the grid from $(0, 0)$ to $(9, 12)$ or
   take the diagonal. How many units would the direct route save
   over moving right and then up?

## Did the ball hit the player?

Back on the screen, we’ll treat each object as a filled circle.
A *radius*{.term} runs from the centre to the edge. Along the line
joining the centres, the player covers 25 pixels and the ball covers
10. Of the 50 pixels between the centres, 15 are clear.

We’ll count a hit when the edges just meet or the filled circles
overlap. If $d$ is the distance between the centres, our test is

$$d \le r_1 + r_2$$

<img src="gap-between-circles.svg" alt="Two circles: a large one for the player, and a small one for the ball, up and to the right. A straight line joins their centres. Along it, the first 25 is inside the player, the next 15 is a gap between the two edges, drawn dashed, and the last 10 is inside the ball. Beside them: the centres are 50 apart, the two radii add to 25 + 10 = 35, and 50 − 35 = 15 is a gap between the edges, so they do not touch.">

Frame 0 shows the starting position. Each step takes the ball
3 pixels left and 4 down, straight towards the player. Which frame
will give us the first `True`?

The loop uses your completed `distance` and the original `player`.
Each row gives the frame, the ball’s centre, the distance between
centres (called `gap` in the code) and the result of the test.

```python exec
id: how-far-hit-1
def circles_touch(centre_a, radius_a, centre_b, radius_b):
    """Return True when two circles touch or overlap."""
    return distance(centre_a, centre_b) <= radius_a + radius_b

ball_radius = 10
player_radius = 25
for frame in range(6):
    ball_now = (130 - 3 * frame, 90 - 4 * frame)
    gap = distance(ball_now, player)
    print(frame, ball_now, gap, circles_touch(ball_now, ball_radius, player, player_radius))
```

Each step closes the distance by 5 pixels. At frame 3, `gap` is
`35.0` and the space between the edges has fallen to zero. The test
uses `<=`, so contact counts. If you wanted to count only an overlap,
which comparison would you use? Look for the first row that would
change.

Here is frame 3 as a picture. `plt.Circle` makes a circle from a centre
and a radius, and `add_patch` puts it on the drawing.

```python exec
id: how-far-hit-2
frame_3 = (121, 78)
figure, axes = plt.subplots()
axes.add_patch(plt.Circle(player, player_radius, color="lightblue"))
axes.add_patch(plt.Circle(frame_3, ball_radius, color="orange"))
axes.plot([player[0], frame_3[0]], [player[1], frame_3[1]], color="black", marker=".")
axes.set_xlim(60, 150)
axes.set_ylim(10, 110)
axes.set_aspect("equal")
```

In this frame the two circles meet at one point on the line between
the centres.
`set_aspect("equal")` keeps a pixel the same length along both axes
so the circles stay round.

### Watching it frame by frame

The animation uses `ball` and `player` from the first drawing and
the radii and hit test from the loop.
Red means a hit and orange means no hit. The replay loops, showing
each frame for 200 milliseconds. Keep `step` positive. Values from
5 to 100 give us short runs to compare.

Start with `step = 5`. Then try `step = 90`, keeping the same starting
point and direction. Before the second run, predict whether you’ll
see any red. You can also follow the centres on paper. The ball starts
50 pixels from the player’s centre and moves 90 pixels in one step.

```python exec
id: how-far-hit-3
from matplotlib.animation import FuncAnimation

step = 5     # pixels the ball moves each frame: change it, then run the cell again

figure, axes = plt.subplots(figsize=(3.2, 3.2))
axes.add_patch(plt.Circle(player, player_radius, color="lightblue"))
ball_shape = plt.Circle(ball, ball_radius, color="orange")
axes.add_patch(ball_shape)
axes.set_xlim(40, 160)
axes.set_ylim(-20, 120)
axes.set_aspect("equal")


def draw_frame(frame):
    # Each frame, the ball moves step pixels along the 3, 4, 5 direction.
    ball_now = (130 - 0.6 * step * frame, 90 - 0.8 * step * frame)
    ball_shape.center = ball_now
    if circles_touch(ball_now, ball_radius, player, player_radius):
        ball_shape.set_color("red")
    else:
        ball_shape.set_color("orange")


FuncAnimation(figure, draw_frame, frames=int(110 / step) + 1, interval=200)
```

At 5 pixels per frame the ball is red from frame 3 to frame 17
inclusive. At 90 the replay has only two frames. The ball starts
50 pixels from the player’s centre and ends 40 pixels beyond it.
Both distances exceed 35, so both frames show orange.

Between the two pictures the ball’s centre passed straight through
the player’s centre. The game checked each picture accurately and
still missed the hit. Game developers call this *tunnelling*.

Can you find two consecutive whole numbers for `step` where one run
shows a hit and the other misses? Try working backwards from a ball
that just touches the far side of the player in frame 1.

<details class="dl-answer"><summary>One pixel makes the difference</summary>

The ball travels 50 pixels to the player’s centre and another 35
to touch the far side. With `step = 85`, frame 1 shows red.
With `step = 86` the centres are 36 pixels apart and the ball stays
orange. The extra pixel changes what we see in the frame.

</details>

### Your turn

For each trial, start from the original loop that prints six rows.
The radii are 10 and 25 and the move is 3 left and 4 down. You can work
from the printed rows or change the loop and run it again.

1. With a ball radius of 5, which frame first records a hit?
2. A second player stands at $(160, 40)$ with a radius of 20.
   Does the ball touch this player at frame 0?
3. Double the move to 6 left and 8 down. Which frame first records
   a hit? Does any frame catch the instant the edges first meet?

<details class="dl-why"><summary>Why this way?</summary>

There are two different reasons to try more examples here.
One missed hit can disprove the claim that checking every frame
always catches a collision. Even a thousand matching rows in the area
table couldn’t prove Pythagoras’ theorem for every right-angled triangle.

The picture gives us a reason we can use again for any two side
lengths. The key step is explaining why the tilted shape has four
right angles. If you’d like to try the same argument in algebra,
start with $(a+b)^2$ and subtract the areas of the four triangles.

</details>

## Four questions, looking back

| The question | On this page |
|---|---|
| What is named here? | the sides $a$, $b$ and $c$, the centres of the circles and their radii |
| What is promised? | `circles_touch` tests the two positions we give it. It makes no claim about the journey between frames. |
| What happens when? | frame 0 tests the starting position. Each later frame tests a new position. |
| What does this space let us do? | on a flat grid with equal units we can measure a diagonal using the horizontal and vertical changes |

## What we have now

| Term or tool | What it means |
|---|---|
| right angle, right-angled triangle | a square corner of 90 degrees and a triangle with such a corner |
| hypotenuse | the longest side of a right-angled triangle, opposite the right angle |
| Pythagoras' theorem, $c^2 = a^2 + b^2$ | the area of the square on the hypotenuse equals the sum of the areas of the other two squares |
| proof | a reason that holds for every case, not only the ones tried |
| distance formula | $d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$ |
| `math.dist(p, q)` | Python's own straight-line distance between two points |
| midpoint | the point halfway along a line segment, found by averaging each coordinate separately |
| circles touch | when the distance between centres is at most the two radii added |
| tunnelling | a fast object passing through another between two frames, with no hit seen |
| `plt.Polygon`, `plt.Circle`, `add_patch` | draw a shape from its corners, or a circle from its centre and radius |
| `distance(p, q)` | straight-line distance from `p` to `q` |
| `midpoint(p, q)` | the coordinates halfway from `p` to `q` |

On the practice page you can test whether a camera could miss an
eclipse for the same reason the game missed a hit.

## Where to read more

The dewlab page
[Distance and Pythagoras: how far apart two points are](tutorial:distance-and-pythagoras#how-far-apart)
reaches the same theorem from a different direction.

Sebastian Lague (2017). *Gamedev Maths: distance from point to line.*
<https://www.youtube.com/watch?v=KHuI9bXZS74>. The video explores how to measure
the distance from a point to a line. How could we use the closest
point on the ball’s path to check for a missed hit?
