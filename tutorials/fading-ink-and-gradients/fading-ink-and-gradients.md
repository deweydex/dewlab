---
title: "Fading ink and gradients: painting with different amounts"
year: "2026-2027"
version: 2026.12.01.1
---

# Fading ink and gradients: painting with different amounts

In our earlier pictures, each operation added one layer of ink.
Imagine making a row of eight squares in which the first receives
one layer, the second receives two, and so on. How will that row
appear when we display the canvas?

```python exec
id: layers-of-ink-1
canvas = make_canvas(3, 8)
for column in range(8):
    for layer in range(column + 1):
        paint_point(canvas, 1, column)
print(canvas[1])
show_picture(canvas, darkest=8)
```

With `darkest=8`, the numbers 1 through 8 correspond to eight
shades of increasing darkness.

Suppose we display the same canvas with `darkest=4`. Which
squares would become indistinguishable from one another? The
numbers in the canvas would remain unchanged: the display
scale determines how we interpret them as shades of grey.
For an eight-bit grayscale image, we have 256 possible values,
so a scale from 0 to 255 is a useful choice.

A gradual change in shade or colour is called a *gradient*.
Our next two functions will give us control over how ink varies
with position. We can use them to create shading, backgrounds
and pictures in which several gradients overlap.

## A line that fades

We want a horizontal line that begins with its greatest amount
of ink and loses one layer at each successive square.

For a line of length four, the amounts of ink are 4, 3, 2 and 1,
while the offsets from its starting column are 0, 1, 2 and 3.
What relationship connects those two sequences?

Our function `paint_fade(canvas, row, column, length)` should
add those amounts to the existing squares, beginning at the
specified column. We assume that the length is a positive
integer and that the entire line fits on the canvas.

```python exec
id: a-line-that-fades-1
toolkit: yes
expect: (lambda c: (paint_fade(c, 0, 1, 3), c[0] == [0, 3, 2, 1, 0])[1])(make_canvas(1, 5))
def paint_fade(canvas, row, column, length):
    """Paint a horizontal line of length squares, starting at this column. The first square gets length ink, each square after it gets 1 less, and the last gets 1."""
    # How much ink does the square at step 0 get? At step 1?
    # Is there one rule that gives both numbers?
    ...
```

```python toolkit-reference
for: a-line-that-fades-1
def paint_fade(canvas, row, column, length):
    """Paint a horizontal line of length squares, starting at this column. The first square gets length ink, each square after it gets 1 less, and the last gets 1."""
    for step in range(length):
        canvas[row][column + step] = canvas[row][column + step] + (length - step)
```

```hint
after: 3 errors
For the square at step 0 of the line, how much ink do you add? And for
the square at step 1? What formula gives both numbers?
```

```solution
title: add the number to the square
def paint_fade(canvas, row, column, length):
    """Paint a horizontal line of length squares, starting at this column. The first square gets length ink, each square after it gets 1 less, and the last gets 1."""
    for step in range(length):
        canvas[row][column + step] = canvas[row][column + step] + (length - step)
---
The index `step` starts at zero and increases by one each time,
so subtracting that index from `length` gives the desired sequence
of amounts, ending at one. Each position receives its entire
amount in a single addition.
```

```solution
title: paint a square several times
def paint_fade(canvas, row, column, length):
    """Paint a horizontal line of length squares, starting at this column. The first square gets length ink, each square after it gets 1 less, and the last gets 1."""
    for step in range(length):
        for layer in range(length - step):
            paint_point(canvas, row, column + step)
---
This version reuses `paint_point()` to build up the amount of ink
one layer at a time. Both implementations produce the same values,
but the nested loops perform more additions as the length increases.
```

The two solutions give us a useful comparison. We could add
the desired number directly, or reuse `paint_point()` to
apply one layer at a time. Both produce the same result.
For a line of length $n$, how many additions does each
approach perform?

The following cell uses the function to draw a line of
length 64. Before running it, we can predict the greatest
amount of ink and the column in which it occurs.

```python exec
id: a-line-that-fades-2
canvas = make_canvas(20, 80)
paint_fade(canvas, 10, 8, 64)
print(max(canvas[10]))
show_picture(canvas, darkest=64)
```

```predict
type: number

What is the largest number of ink on the row? The cell prints it.
```

## A block that fades

In [Rectangles and grids](tutorial:rectangles-and-grids),
we made a filled rectangle by repeating horizontal lines.
What if every square in a row received the same amount of
ink, but that amount changed from one row to the next?

Our function `paint_gradient()` uses the same four
coordinates as `paint_rectangle()`. The first row receives
one layer, the next receives two, and the last receives
as many layers as there are rows in the block.

For a rectangle beginning at row 10, how can we calculate
the amount to add in row 12? The ink depends on the distance
from the first row, rather than the absolute row number.

```python exec
id: a-block-that-fades-1
toolkit: yes
expect: (lambda c: (paint_gradient(c, 0, 0, 2, 1), c == [[1, 1], [2, 2], [3, 3], [0, 0]])[1])(make_canvas(4, 2))
def paint_gradient(canvas, first_row, first_column, last_row, last_column):
    """Paint a block whose first row gets 1 ink. Each row after it gets 1 more, so the last row gets as much ink as the block has rows."""
    # How much ink does the first row get? The second? Is there one rule for both?
    # How many rows does the block have?
    ...
```

```python toolkit-reference
for: a-block-that-fades-1
def paint_gradient(canvas, first_row, first_column, last_row, last_column):
    """Paint a block whose first row gets 1 ink. Each row after it gets 1 more, so the last row gets as much ink as the block has rows."""
    for step in range(last_row - first_row + 1):
        for column in range(first_column, last_column + 1):
            canvas[first_row + step][column] = canvas[first_row + step][column] + (step + 1)
```

```hint
after: 3 errors
How much ink does the first row get, and the second? What number goes up
by 1 for every row, and where does your loop count it?
```

```solution
def paint_gradient(canvas, first_row, first_column, last_row, last_column):
    """Paint a block whose first row gets 1 ink. Each row after it gets 1 more, so the last row gets as much ink as the block has rows."""
    for step in range(last_row - first_row + 1):
        for column in range(first_column, last_column + 1):
            canvas[first_row + step][column] = canvas[first_row + step][column] + (step + 1)
---
The outer loop visits every row in the region, using `step + 1`
as the amount of ink for that row. The inner loop adds that amount
to each column of the block. The number of rows includes both
endpoints, which accounts for the `+ 1` in the range.
```

We can now reproduce the picture below, combining a
horizontal fade and a vertically shaded rectangle.

![A white 280 by 270 grid. A line near the top fades from black on its left to white on its right. Below it a block fades from black at its top to white at its bottom.](a-fade-and-a-gradient.png)

Both the fading line and the gradient contain 255 different amounts
of ink. How could we choose the coordinates and the display scale
so that all those shades are visible?

```python exec
id: a-block-that-fades-2
# Your fade and your gradient
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(280, 270)
paint_gradient(canvas, 10, 7, 264, 261)
paint_fade(canvas, 272, 7, 255)
show_picture(canvas, darkest=255)
---
The gradient block has 255 rows and the fading line contains
255 squares. Their largest values are both 255, so choosing that
value as the display scale allows us to see the full range of
shades without clipping the darker positions.
```

A different effect might use a gradient that changes
from left to right across a block. Could we adapt our
algorithm to make that happen? We could also consider
a gradient that depends on both row and column, and
investigate the direction in which it becomes darkest.

## Your turn: a sky

Imagine the sky just before dawn, becoming lighter
near the horizon, with a building silhouetted against it.
We can begin with a gradient for the sky, then add a
rectangle of ink for the building.

Because our canvas uses the bottom origin, larger row
numbers correspond to higher positions in the picture.

What shades would you like the sky and the building to
have? Where they overlap, their amounts of ink add
together. We can use that fact to predict where the
building will be darker than the surrounding sky, and
whether any areas will reach the display's maximum
darkness.

```python exec
id: your-turn-1
# Your sky and building
```

```hint
The sky is a gradient across the whole width. The building is a
rectangle painted on top, so its squares hold the sky's ink plus its
own. How much `darkest` do you need to see both?
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(100, 120)
paint_gradient(canvas, 60, 0, 99, 119)
for layer in range(20):
    paint_rectangle(canvas, 0, 30, 74, 70)
show_picture(canvas, darkest=40)
---
Rows below the sky receive twenty layers of ink within the
building. Where the building extends into the gradient, its ink
adds to the existing sky values. Choosing a display scale of forty
allows us to distinguish those darker regions from the mid-grey
part of the building.
```

The example solution adds twenty layers to every square
of the building. In the region where the sky and the
building overlap, the resulting values range from 21 to
35. We could compare that with a different design in
which the building has a uniform shade, independently
of what was painted behind it.

What would our painting operation need to do differently
to create that second kind of image?

## Looking back

We have separated the amount of ink stored at a position
from the shade that appears on the screen. We can also
distinguish two kinds of drawing operation: adding to a
previous value and replacing it.

Our challenge is to draw a bright sun against a dark sky.
A disc is a different kind of region from the rectangles
we have drawn so far. Which squares belong to it, and
how could we make those squares lighter than their
surroundings?

```python challenge
# A sun against a dark sky.
canvas = make_canvas(100, 120)
```

The next page, [Lines from equations](tutorial:lines-from-equations),
will develop another way to decide which squares to paint:
using a mathematical relationship between their coordinates.

## Where to read more

Wikipedia. *Color gradient.*
<https://en.wikipedia.org/wiki/Color_gradient>. Examples of
gradual changes in colour and their use in graphic design.

Downey, A. B. (2015). *Think Python: How to Think Like a Computer
Scientist* (2nd ed.). Green Tea Press.
<https://greenteapress.com/wp/think-python-2e/>. Chapter 7
explores iteration, which we used to calculate the varying
amounts of ink.
