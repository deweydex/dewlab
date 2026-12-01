---
title: "Kernels at work: blur, edges and sharpen"
year: "2026-2027"
version: 2026.12.01.1
---

# Kernels at work: blur, edges and sharpen

What kinds of information can we obtain from the neighbourhood
of a pixel? In the previous tutorial, we used a kernel to
calculate the mean amount of ink within a small window. By
choosing different weights, we can instead emphasise changes
between neighbouring values, perhaps revealing the outlines
of objects in a picture.

![The cube on a table, drawn sharp.](the-cube.png)

![The same cube, softly blurred.](a-blurred-cube.png)

![The same cube with both sides of each edge, as thick black outlines.](the-edges.png)

We will compare the effects of several kernels on the same
drawing, looking for mathematical properties of the weights
that explain the resulting pictures.

## A picture to work on

In [Lines from equations](tutorial:lines-from-equations),
we drew a cube on a table, using different amounts of ink
to distinguish its faces and edges. The following provided
function collects those drawing operations into a reusable
tool, so that each experiment can begin with the same picture.

The first cell defines the function; the second calls it
and displays the returned canvas.

```python exec
id: the-cube-1
toolkit: yes
expect: len(cube_picture()) == 120
# PROVIDED. The cube on a table, from the page on lines.
def cube_picture():
    """A cube on a table in perspective. Edges hold 3 ink, so show it with darkest=3."""
    canvas = make_canvas(120, 120)

    for row in range(28, 41):                    # the shadow on the table, to the right of the cube
        left = round(60 + (row - 28) / 3)
        paint_horizontal(canvas, row, left, left + 16)
    paint_rectangle(canvas, 28, 30, 58, 60)      # the front face
    for x in range(60, 65):                      # the shaded side, one column at a time
        for layer in range(2):
            paint_vertical(canvas, x, round(3 * x - 152), round(1.5 * x - 32))

    for layer in range(3):
        paint_horizontal(canvas, 14, 6, 100)     # the table: front edge and back edge
        paint_horizontal(canvas, 51, 65, 90)     # the cube hides the rest of the back edge
        paint_line(canvas, 1, 8, 6, 29)          # its two sides run towards the vanishing point
        paint_line(canvas, -3.7, 384, 90, 100)   # the cube hides the left side from x = 30
        paint_horizontal(canvas, 6, 6, 100)      # the table's edge, and its legs
        paint_vertical(canvas, 6, 6, 14)
        paint_vertical(canvas, 100, 6, 14)
        paint_rectangle(canvas, 0, 8, 5, 10)
        paint_rectangle(canvas, 0, 96, 5, 98)
        paint_horizontal(canvas, 28, 30, 60)     # the front face of the cube
        paint_horizontal(canvas, 58, 30, 60)
        paint_vertical(canvas, 30, 28, 58)
        paint_vertical(canvas, 60, 28, 58)
        paint_horizontal(canvas, 64, 40, 64)     # the back edges, seen above and beside it
        paint_vertical(canvas, 64, 40, 64)
        paint_line(canvas, 0.6, 40, 30, 40)      # three edges that run back to the vanishing point
        paint_line(canvas, 1.5, -32, 60, 64)
        paint_line(canvas, 3, -152, 60, 64)
    return canvas
```

```python exec
id: the-cube-2
picture = cube_picture()
show_picture(picture, darkest=3)
```

## Blur

Imagine a window that overlaps a dark edge of the cube and
the much lighter area beside it. If each weight in a
three-by-three kernel is $1/9$, the result will be an
average of both areas. The variation in shade is consequently
spread across several positions, rather than occurring at
a sharp boundary.

What would we expect to see in the interior of a face, where
all nine pixels have the same value? We can compare our
predictions with the original and blurred pictures in the
next cell.

```python exec
id: blur-1
blur = [[1 / 9, 1 / 9, 1 / 9],
        [1 / 9, 1 / 9, 1 / 9],
        [1 / 9, 1 / 9, 1 / 9]]
show_picture(picture, darkest=3)
show_picture(convolve(picture, blur), darkest=3)
```

```predict
type: choice

How will the blurred cube look next to the original?

- Sharper, with darker edges
  - Averaging does the opposite: it spreads each square into its
    neighbours.
- Softer, with fuzzy edges
- The same
  - The kernel is not the identity, so something changes.
```

A larger averaging kernel, such as five by five with weights
of $1/25$, includes pixels further from the centre of its
window. How would that change the width of the blurred
edges? We could use a loop or a comprehension to construct
the weights, then compare the results while keeping the
display scale unchanged.

## Edges

Instead of averaging the values in a window, suppose we
compare its central pixel with the eight surrounding pixels.
The kernel in the next cell multiplies the centre by eight
and subtracts each neighbour. Its weights add up to zero,
so a region of constant ink produces a result of zero,
regardless of the original shade.

Where the ink changes, the response may be positive or
negative, depending on whether the central value is greater
or smaller than its neighbours. Our display function maps
numbers below zero to white, meaning that the picture may
conceal some of the information in the result.

```python exec
id: edges-1
edges = [[-1, -1, -1],
         [-1,  8, -1],
         [-1, -1, -1]]
show_picture(convolve(picture, edges), darkest=3)
```

One way to display both kinds of change is to use the
absolute value of each response. Our function
`absolute(canvas)` should return a new grid of magnitudes,
with the original signed values unchanged.

```python exec
id: absolute-1
toolkit: yes
expect: absolute([[1, -2], [-3, 4]]) == [[1, 2], [3, 4]]
def absolute(canvas):
    """A new canvas whose squares are the size of the squares of the old one, with the sign removed."""
    # Which Python function gives the size of a number? Which of your functions makes a blank canvas?
    ...
```

```python toolkit-reference
for: absolute-1
def absolute(canvas):
    result = make_canvas(len(canvas), len(canvas[0]))
    for row in range(len(canvas)):
        for column in range(len(canvas[0])):
            result[row][column] = abs(canvas[row][column])
    return result
```

```hint
after: 3 errors
Test `absolute` on a small canvas with a few negative numbers. Does your
function change the canvas it was given, or return a new one?
```

```solution
def absolute(canvas):
    result = make_canvas(len(canvas), len(canvas[0]))
    for row in range(len(canvas)):
        for column in range(len(canvas[0])):
            result[row][column] = abs(canvas[row][column])
    return result
---
The function `abs()` gives the magnitude of each number. By storing
those magnitudes in a new canvas, we preserve the signed results for
other investigations, while obtaining a picture that displays both
positive and negative responses as ink.
```

We can now apply that function to the edge response before
displaying the picture. What differences would you expect
between the resulting outlines and the earlier image?

```python exec
id: edges-2
show_picture(absolute(convolve(picture, edges)), darkest=3)    # both sides of each edge show
```

![The cube with only one side of each edge showing, as thin
outlines.](one-side-of-the-edges.png)

The illustration shows the result without the absolute-value
operation. Comparing both versions gives us a reason to
distinguish the information we want to retain in a calculation
from the way we choose to display that information.

## Sharpen

The next kernel also compares the central pixel with its
neighbours, but its weights add up to one rather than zero.
We can think of the calculation as preserving the central
value and adding a difference between that value and its
four closest neighbours.

What happens in a region where those five values are equal,
and what changes near a boundary? The prediction below
concerns one of the cube's flat faces.

```python exec
id: sharpen-1
sharpen = [[ 0, -1,  0],
           [-1,  5, -1],
           [ 0, -1,  0]]
show_picture(convolve(picture, sharpen), darkest=3)
```

```predict
type: choice

What will sharpen do to the flat grey face of the cube?

- Nothing, because the weights add up to 1
- Make it darker
  - Only the sum of the weights decides what a flat area does.
- Make it white
```

![The cube with a thin white line inside each black edge, which makes the edges look crisper.](a-sharpened-cube.png)

In the sharpened image, the differences on either side of
an edge become more pronounced. We could investigate why by
working out the responses for a small patch containing a
straight boundary between values of zero and one.

## Kernels of your own

In the identity kernel, the single weight of 1 selects the
central value of every window. Where would we place that
weight if we wanted to select one of its neighbours instead?
Remember that our convolution function crops the edges of
the original, so the identity image gives us a useful
reference for comparing shifts.

![The cube moved one square sideways.](a-shifted-cube.png)

```python exec
id: kernels-own-1
# A kernel that shifts the picture
```

```solution
needs: setup/painting/toolkit.py
picture = cube_picture()
shift_right = [[0, 0, 0], [0, 0, 1], [0, 0, 0]]       # each square copies its neighbour
show_picture(convolve(picture, shift_right), darkest=3)
---
The single 1 to the right of the centre selects the right-hand
neighbour of each central pixel. Relative to the identity kernel's
cropped image, this moves features one square to the left: the name
`shift_right` describes the direction of the selected neighbour, not
the movement of the feature.
```

We could also design kernels that respond differently to
edges running across and up the picture. A window that
straddles a horizontal boundary contains a change in ink
between its rows; one that straddles a vertical boundary
contains a change between its columns.

Which weights would give a response to the first kind of
change while ignoring a picture that varies only from
column to column?

![Only the horizontal edges of the cube, as short black strokes.](across-edges.png)

```python exec
id: kernels-own-2
# A kernel for edges that run across
```

```solution
needs: setup/painting/toolkit.py
picture = cube_picture()
vertical_only = [[-1, -2, -1], [0, 0, 0], [1, 2, 1]]  # finds edges that run across the picture
show_picture(absolute(convolve(picture, vertical_only)), darkest=3)
---
The kernel computes a weighted difference between the row above and
the row below the centre, with greater weight in their middle columns.
In a region where every row contains the same values, the two weighted
sums cancel. The response is therefore sensitive to changes in the
vertical direction, such as a horizontal edge.
```

A small canvas with one horizontal and one vertical edge
would give us a way to investigate the response of our
kernel before applying it to the more complicated drawing.
How might we adapt the weights to find the other direction?

## Looking back

We have used the same convolution function throughout
this tutorial, choosing different weights to obtain
different kinds of information. The sum of a kernel's
weights determines its response to a constant region,
while their arrangement determines how the response
varies as the neighbouring pixels change.

In a convolutional neural network, many such weights are
learned rather than chosen by hand. Later in the series
we will investigate how a program could adjust a kernel
to produce a desired result.

For now, we have a question about repeated averaging:
how would blurring an image twice with a three-by-three
kernel compare with using one five-by-five averaging
kernel? We could compare the dimensions as well as the
pixel values of the results.

```python challenge
# Blur it twice. Your toolkit has convolve, absolute and cube_picture.
picture = cube_picture()
```

## Where to read more

Grant Sanderson (3Blue1Brown) (2022). *But what is a convolution?*
<https://www.youtube.com/watch?v=KuXjwB4LzSA>. A visual exploration
of convolution in several settings, including the weighted sums
we have been applying to pictures.
