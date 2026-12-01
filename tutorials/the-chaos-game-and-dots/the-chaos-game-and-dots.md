---
title: "The chaos game and dots: order from chance"
year: "2026-2027"
version: 2026.12.01.1
---

# The chaos game and dots: order from chance

What kinds of structure can emerge from a sequence of random
choices? The two pictures below were made using chance in quite
different ways. In the first, repeated moves reveal a geometric
pattern, while in the second, the density of black dots gives the
appearance of a gradually changing shade of grey.

![A black triangle outline made of smaller triangle outlines, which are made of smaller ones again, on a white canvas.](the-chaos-game.png)

![A picture that fades from black at the top to white at the bottom, made of tiny black dots.](a-dithered-gradient.png)

We will investigate both pictures by looking at the rules that
produce them and the properties that remain when we change the
random seed.

## The chaos game

Suppose we begin at one corner of a triangle. At each step, we
choose one of the three corners at random, move halfway towards
it and paint our new position. What shape might appear after a
few thousand moves? Before developing the function, we could
sketch our expectations and consider whether there are places
inside the triangle that the walker might never reach.

Python's `random.choice(corners)` selects an item from a list.
Since each corner is a pair of coordinates, we can unpack that
pair into two names and calculate the midpoint using the same
idea we explored when drawing fans of threads.

For `chaos_game(canvas, corners, steps, seed)`, we assume that
the corners lie within the canvas. We keep the calculated
position as a pair of numbers, rounding only when choosing the
square to paint. Why might rounding the actual position after
each move lead to a different pattern?

```python exec
id: chaos-game-1
toolkit: yes
expect: (lambda c: (chaos_game(c, [(2, 2), (30, 2), (16, 28)], 500, 1), sum(map(sum, c)) == 500)[1])(make_canvas(32, 32))
import random
def chaos_game(canvas, corners, steps, seed):
    """Start at the first corner. For each step, choose a corner at random, move halfway towards it, and paint where you land."""
    # Inputs: corners is a list of points. What type is each point?
    # In words: start at the first corner. For each step, choose a corner at random, move halfway
    # towards it, and paint where you land.
    # The halfway point of x and corner_x is (x + corner_x) / 2. A square needs a whole number. What gives one?
    ...
```

```python toolkit-reference
for: chaos-game-1
import random
def chaos_game(canvas, corners, steps, seed):
    random.seed(seed)
    x, y = corners[0]
    for step in range(steps):
        corner_x, corner_y = random.choice(corners)
        x = (x + corner_x) / 2                  # move halfway towards a corner
        y = (y + corner_y) / 2
        paint_xy(canvas, round(x), round(y))
```

```hint
after: 3 errors
Each step paints one square, so 500 steps on an empty canvas leave 500
ink in total. Does yours? Where does the pair from `random.choice` get
taken apart?
```

```solution
import random
def chaos_game(canvas, corners, steps, seed):
    random.seed(seed)
    x, y = corners[0]
    for step in range(steps):
        corner_x, corner_y = random.choice(corners)
        x = (x + corner_x) / 2                  # move halfway towards a corner
        y = (y + corner_y) / 2
        paint_xy(canvas, round(x), round(y))
---
Each move replaces both coordinates with their averages with the
chosen corner. The three possible moves map the triangle into three
smaller corner triangles, leaving the central triangle unvisited.
Repeating that relationship at smaller scales produces the
Sierpinski triangle. Chance determines the order in which the
algorithm visits the pattern.
```

Here is one possible result of the three-corner game. The pattern
is known as the *Sierpinski triangle*, and its smaller triangles
resemble the larger shape in which they appear. We can investigate
how that structure becomes visible by comparing drawings made
with increasing numbers of steps.

![A black triangle outline made of smaller triangle outlines, which are made of smaller ones again, on a white canvas.](the-chaos-game.png)

```python exec
id: chaos-game-2
# Your chaos game
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(130, 150)
chaos_game(canvas, [(5, 5), (145, 5), (75, 126)], 8000, 2)
show_picture(canvas, darkest=3)
---
The three chosen points form a triangle on a rectangular canvas.
The 8000 moves give us enough samples to begin to see its repeating
structure. Changing the seed varies the visited points without changing
the underlying geometric rule.
```

Does the same halfway rule produce a similar pattern when we use
the four corners of a square? Our existing function can accept
a different list of corners, so we can investigate that question
without changing the calculation of each move.

```python exec
id: chaos-game-3
canvas = make_canvas(150, 150)
chaos_game(canvas, [(5, 5), (145, 5), (145, 145), (5, 145)], 8000, 2)    # four corners: no pattern appears
show_picture(canvas, darkest=3)
```

```predict
type: choice

What will four corners and halfway moves paint?

- A square made of squares
  - The same trick for the triangle does not carry over to four corners.
- An even spread over the whole square
- A cross in the middle
```

We might also explore a variation in which we move two thirds of
the way towards a corner instead of halfway. Which parts of the
triangle or square could be reached under this new rule? A small
diagram of the possible moves may help us explain the difference.

## Dots from greys

A photograph printed with black ink on white paper can give the
impression of many shades of grey, even though each individual
dot is black. Darker regions contain a greater proportion of ink,
while lighter regions contain fewer or smaller dots. A related
technique for representing shades with a limited set of colours
is called *dithering*.

Our version of dithering will use a random choice for every
square. If a square contains a quarter of the amount of ink
that represents black, we want a one-in-four chance of painting
the corresponding square in the new image. Across a region
containing many such squares, we would expect roughly a quarter
of the region to become black.

The function `dither(canvas, darkest, seed)` should return a
new canvas containing only zeros and ones. We use a positive
`darkest` as our scale, treating amounts at or above that value
as black and amounts at or below zero as white. The original
canvas should remain available for comparison.

```python exec
id: dither-1
toolkit: yes
expect: dither([[4, 0]], 4, 1) == [[1, 0]] and len(dither(make_canvas(5, 7), 1, 1)) == 5
import random
def dither(canvas, darkest, seed):
    """A new canvas of 0 and 1. Each square becomes 1 with the chance (its ink) / darkest."""
    # Returns: a new canvas of 0 and 1. Which of your functions makes a blank canvas?
    # In words: each square becomes 1 with the chance (its ink) / darkest.
    # Which function compares a random decimal with a chance?
    ...
```

```python toolkit-reference
for: dither-1
import random
def dither(canvas, darkest, seed):
    random.seed(seed)
    result = make_canvas(len(canvas), len(canvas[0]))
    for row in range(len(canvas)):
        for column in range(len(canvas[0])):
            chance = canvas[row][column] / darkest
            if random.random() < chance:
                result[row][column] = 1
    return result
```

```hint
after: 3 errors
A square with the most ink should always become 1, and an empty square
never. What is the chance for each, and what does `random.random() <
chance` give?
```

```solution
import random
def dither(canvas, darkest, seed):
    random.seed(seed)
    result = make_canvas(len(canvas), len(canvas[0]))
    for row in range(len(canvas)):
        for column in range(len(canvas[0])):
            chance = canvas[row][column] / darkest
            if random.random() < chance:
                result[row][column] = 1
    return result
---
When the amount of ink lies between zero and `darkest`, dividing
by `darkest` gives the probability that the square becomes black.
Across a large region of equal shade, the expected proportion of
black squares matches the original relative amount of ink. Individual
regions will vary because of the random choices.
```

We can apply the function to the gradient from the first series,
then to our procedurally generated city. How would the distribution
of dots differ between the sky, the buildings and the road?

![A picture that fades from black at the top to white at the bottom, made of tiny black dots.](a-dithered-gradient.png)

![The city skyline drawn only in black dots. The road is solid, the buildings are speckled, and the sky fades.](a-dithered-city.png)

```python exec
id: dither-2
# Your dithered gradient, and your dithered city
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(80, 160)
paint_gradient(canvas, 0, 0, 79, 159)
show_picture(dither(canvas, 80, 2))

canvas = make_canvas(100, 150)
paint_city(canvas, 7)
show_picture(dither(canvas, 20, 1))
---
The gradient adds amounts from 1 through 80, so a display scale of
80 gives the intended probabilities. For the city, we use the same
scale of 20 as in the original drawing: any amount at or above 20
becomes black with certainty.
```

Our choice of scale determines the probability associated with
every amount of ink. Before running the next cell, consider
which part of the gradient will become completely black if
we choose 40 as the scale, and what the darkest region will
look like if we choose 160 instead.

```python exec
id: dither-3
canvas = make_canvas(80, 160)
paint_gradient(canvas, 0, 0, 79, 159)
show_picture(dither(canvas, 160, 2))             # a darkest that is too large: the picture comes out pale
show_picture(dither(canvas, 40, 2))              # too small: the top half is solid black
```

## Looking back

In the chaos game, random choices determine which part of a
geometric pattern we visit next. In dithering, the choices
determine the positions of individual dots while preserving
the intended shade on average. A different seed changes the
details, but the rules explain the larger structures.

This distinction will become useful again when we investigate
learning a kernel, where different random starting weights may
lead to different results. Comparing several seeds can help us
understand which properties of a result depend on the particular
random choices.

For another exploration of the chaos game, we could use five
corners arranged around a circle and move three fifths of the
way towards each selected corner. How would the resulting
pattern differ from one made with halfway moves?

```python challenge
# The chaos game with more corners. Your toolkit has chaos_game and polygon_points.
canvas = make_canvas(150, 150)
```

## Where to read more

Wikipedia. *Chaos game.* <https://en.wikipedia.org/wiki/Chaos_game>.
An exploration of fractals generated by repeated geometric
transformations, including the Sierpinski triangle.
