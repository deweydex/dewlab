---
title: "A random city: buildings, sky and windows"
year: "2026-2027"
version: 2026.12.01.1
---

# A random city: buildings, sky and windows

How much of a city skyline could we describe with a few rules?
We might specify a range of possible building heights and widths,
the space between buildings and the chance of finding a window
in a particular position. With those decisions in place, a
program could generate many different cities without our having
to choose the dimensions of each building ourselves.

![A city skyline on a 150 by 100 grid. Grey buildings of different heights stand on a black road. The sky fades from white to black at the top. A few small dark windows sit on the buildings.](a-random-city.png)

Our next function, `paint_city(canvas, seed)`, brings together
the drawing tools from the earlier series and the random choices
we introduced in [Random points and noise](tutorial:random-points-and-noise).

## Ink that builds up

We can think of the drawing as a collection of layers on a
blank canvas of 100 rows. The sky occupies the upper part of
the picture, the buildings begin at the bottom, and the road
runs across the foreground. Rather than deciding in advance
how many buildings to draw, we could continue adding them until
we reach the right-hand edge.

A building's width determines where the next one begins.
With a `while` loop, we can use that changing position as
part of the stopping condition. If a randomly chosen width
would take the last building beyond the edge, what could
we do to keep the rectangle inside the canvas?

The windows introduce another kind of decision: we want to
visit a regular grid of possible positions, but only draw
some of them. Since the buildings receive at least six layers
of ink and the background at those heights receives none, the
existing value gives us a way to identify a possible window
position. We can then use a random number to decide whether
to paint a window there.

```python exec
id: random-city-1
toolkit: yes
expect: (lambda a, b: (paint_city(a, 7), paint_city(b, 7), a == b and a[0][0] >= 20 and a[99][0] == 20)[2])(make_canvas(100, 150), make_canvas(100, 150))
import random
def paint_city(canvas, seed):
    """Paint a sky, two rows of random buildings, a road and some lit windows. The same seed gives the same city."""
    # In words: a sky gradient, two rows of random buildings, a road, and some lit windows.
    # Which of your functions paints a gradient? A rectangle? A square?
    # Which loop lets you keep adding buildings until you run out of canvas?
    # How do you tell a building from the sky, so that windows only appear on buildings?
    ...
```

```python toolkit-reference
for: random-city-1
import random
def paint_city(canvas, seed):
    random.seed(seed)       # the same seed gives the same city every time
    columns = len(canvas[0])
    paint_gradient(canvas, 80, 0, 99, columns - 1)
    for tallest in [45, 65]:                    # far buildings first, then near ones on top
        left = 0
        while left < columns:
            width = random.randint(8, 20)
            height = random.randint(20, tallest)
            right = min(left + width - 1, columns - 1)
            for layer in range(6):
                paint_rectangle(canvas, 0, left, height - 1, right)
            left = left + width + random.randint(0, 3)
    for layer in range(20):
        paint_rectangle(canvas, 0, 0, 9, columns - 1)       # the road
    for row in range(14, 60, 8):
        for column in range(2, columns - 4, 7):
            on_a_building = canvas[row][column] >= 6      # the sky has less than 6 ink here
            if on_a_building and random.random() < 0.3:    # about 3 windows in 10 are lit
                for layer in range(14):
                    paint_square(canvas, row, column, 3)
```

```hint
after: 3 errors
Make a city on a canvas of 100 rows by 150 columns. The bottom rows are
the road, and the top row is the darkest of the sky. Which of the two is
missing or wrong?
```

```hint
after: 6 errors
title: some steps
1. Paint the sky first, with `paint_gradient` over rows 80 to 99.
2. Go round the two heights of building. For each, start at column 0 and
keep adding buildings of a random width and height until you run out of
canvas.
3. Paint the road with many layers, so it is black.
4. Visit a grid of window positions. Paint a window where the ink is 6
or more, and only some of the time.
```

```solution
import random
def paint_city(canvas, seed):
    random.seed(seed)       # the same seed gives the same city every time
    columns = len(canvas[0])
    paint_gradient(canvas, 80, 0, 99, columns - 1)
    for tallest in [45, 65]:                    # far buildings first, then near ones on top
        left = 0
        while left < columns:
            width = random.randint(8, 20)
            height = random.randint(20, tallest)
            right = min(left + width - 1, columns - 1)
            for layer in range(6):
                paint_rectangle(canvas, 0, left, height - 1, right)
            left = left + width + random.randint(0, 3)
    for layer in range(20):
        paint_rectangle(canvas, 0, 0, 9, columns - 1)       # the road
    for row in range(14, 60, 8):
        for column in range(2, columns - 4, 7):
            on_a_building = canvas[row][column] >= 6      # the sky has less than 6 ink here
            if on_a_building and random.random() < 0.3:    # about 3 windows in 10 are lit
                for layer in range(14):
                    paint_square(canvas, row, column, 3)
---
The loop constructs two layers of buildings, using a different range
of heights for each. Where the layers overlap, their ink adds up.
The window decision depends on the existing ink at the proposed
corner, so the buildings need to be painted before that decision.
Testing just the corner does not guarantee that the whole three-by-three
window lies inside a building; that is one possible refinement.
```

The following cell gives us an opportunity to develop our own
skyline. We could begin with the supplied dimensions and then
vary the width and seed, keeping the height at 100 for this
version of the function.

![A city skyline on a 150 by 100 grid. Grey buildings of different heights stand on a black road. The sky fades from white to black at the top. A few small dark windows sit on the buildings.](a-random-city.png)

```python exec
id: random-city-2
# Your city
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(100, 150)
paint_city(canvas, 7)
show_picture(canvas, darkest=20)
---
With a seed of 7, the same choices of building dimensions, gaps and
windows produce a reproducible city. The display scale of 20 makes the
road black and allows the different building layers to appear in shades
of grey.
```

What happens when the same seed is used on two new canvases?
The next cell gives us two pictures to compare, and we could
change the seed of the second city to investigate which parts
of the picture vary.

```python exec
id: random-city-3
canvas = make_canvas(100, 150)
paint_city(canvas, 3)
show_picture(canvas, darkest=20)
canvas = make_canvas(100, 150)
paint_city(canvas, 3)
show_picture(canvas, darkest=20)     # the same seed gives the same city
```

Once we have a working city, there are several ways we might
develop the model. Perhaps every window should fit entirely
within the building rather than simply begin on it, or we
might want pale windows against dark walls. Those changes
would give us a reason to consider the difference between
adding ink and replacing the existing values.

## Looking back

Painting a collection of predetermined shapes with additive
ink gives the same result regardless of their order. In our
city, however, the window rule examines the picture as it
exists at that point in the program. How would painting
the windows before the buildings affect that decision?

For a night scene, we could add a moon and scatter stars
across the sky. Could we restrict the positions of those
stars to the sky, leaving the buildings and road unchanged?
Our earlier experiments with rules and random points offer
two possible ways to approach the problem.

```python challenge
# A night city. Your toolkit has paint_city, paint_random_points and paint_where.
canvas = make_canvas(100, 150)
paint_city(canvas, 7)
```

## Where to read more

Wikipedia. *Procedural generation.*
<https://en.wikipedia.org/wiki/Procedural_generation>. An introduction
to generating pictures, maps and other content from algorithms,
including the techniques used to build worlds in games.
