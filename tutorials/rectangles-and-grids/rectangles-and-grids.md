---
title: "Rectangles and grids: painting a whole region"
year: "2026-2027"
version: 2026.12.01.1
---

# Rectangles and grids: painting a whole region

In [A canvas of numbers](tutorial:a-canvas-of-numbers), we
developed a function that paints a horizontal line. Imagine
placing several such lines immediately above one another.
What shape would appear on the canvas?

```python exec
id: a-stack-of-lines-1
canvas = make_canvas(40, 60)
for row in range(10, 30):
    paint_horizontal(canvas, row, 15, 44)
show_picture(canvas)
```

The canvas is 40 rows high and 60 columns wide, and our loop
paints twenty adjacent horizontal lines of thirty squares each.
By turning that operation into a function for painting rectangles,
we can describe a picture in terms of its shapes rather than its
individual squares. We will also investigate what happens when shapes
overlap and when they occur at regular intervals.

## A rectangle

Four coordinates can describe a filled rectangle: the
smallest and largest row numbers, and the smallest and
largest column numbers.

For example, the rectangle extending from row 1 to row 2
and column 1 to column 3 contains six squares. Our function
`paint_rectangle()` should add one layer of ink to each of
them, including those along all four edges.

The opening example already gives us an algorithm for one
particular rectangle. How might we express it for any
rectangle whose coordinates lie within the canvas?

```python exec
id: a-rectangle-1
toolkit: yes
expect: (lambda c: (paint_rectangle(c, 1, 1, 2, 3), c == [[0, 0, 0, 0, 0], [0, 1, 1, 1, 0], [0, 1, 1, 1, 0], [0, 0, 0, 0, 0]])[1])(make_canvas(4, 5))
def paint_rectangle(canvas, first_row, first_column, last_row, last_column):
    """Paint every square inside a box with these four edges."""
    # A rectangle is made of rows. Which earlier function paints a row?
    # How many rows are there, and how do you count through them?
    ...
```

```python toolkit-reference
for: a-rectangle-1
def paint_rectangle(canvas, first_row, first_column, last_row, last_column):
    """Paint every square inside a box with these four edges."""
    for row in range(first_row, last_row + 1):
        paint_horizontal(canvas, row, first_column, last_column)
```

```hint
after: 3 errors
Which function from the last page paints one row of squares? How many
rows does a rectangle have, and how does your loop count through them?
```

```solution
def paint_rectangle(canvas, first_row, first_column, last_row, last_column):
    """Paint every square inside a box with these four edges."""
    for row in range(first_row, last_row + 1):
        paint_horizontal(canvas, row, first_column, last_column)
---
A rectangle consists of horizontal lines in successive rows, so
we can express the new operation using the function we already
have. Another approach would use nested loops to paint individual
points. Would both give the same total amount of ink?
```

We could also build a rectangle by painting vertical lines.
Would the two approaches produce identical canvases? A
rectangle wider than it is tall is a useful example for
comparing them.

A square is a rectangle whose height and width are equal.
Rather than asking for all four coordinates, we can describe
it using one corner and the length of its side.

Our function `paint_square(canvas, row, column, size)` should
paint a square with the specified positive integer side
length. A square of size 3 contains nine squares. If its
first row is 2, which is its last row? The same relationship
holds for the columns.

```python exec
id: a-rectangle-2
toolkit: yes
expect: (lambda c: (paint_square(c, 1, 1, 3), sum(map(sum, c)) == 9 and c[3][3] == 1 and c[4][4] == 0)[1])(make_canvas(6, 6))
def paint_square(canvas, row, column, size):
    """Paint a square. The corner with the smallest row and column is at row and column. size is the length of each side."""
    # Which earlier function paints a box? What do you give it for last_row and last_column?
    # A square of size 3 that starts at row 2 ends at which row?
    ...
```

```python toolkit-reference
for: a-rectangle-2
def paint_square(canvas, row, column, size):
    """Paint a square. The corner with the smallest row and column is at row and column. size is the length of each side."""
    paint_rectangle(canvas, row, column, row + size - 1, column + size - 1)
```

```solution
def paint_square(canvas, row, column, size):
    """Paint a square. The corner with the smallest row and column is at row and column. size is the length of each side."""
    paint_rectangle(canvas, row, column, row + size - 1, column + size - 1)
---
The first row counts as one of the `size` rows in the square, so
the last row is `row + size - 1`. The same reasoning gives the
last column. Omitting either subtraction would make the square
too large in that direction.
```

We now have two levels of composition: a square can be drawn
with our rectangle function, and a rectangle can be drawn
with our line function. The earlier operations are still
available to us when we need them.

## Two squares that overlap

Imagine making a print by placing one square stamp on a
sheet of paper and then placing another stamp partly over
the first. Some of the paper receives two layers of ink.

The next example uses a canvas of 64 by 64 and two squares
whose sides are both 24 squares long. The second begins
twelve rows above and twelve columns to the right of the
first. We can work out the dimensions of their shared
region before comparing that calculation with the count
in the cell.

```python exec
id: two-squares-that-overlap-1
canvas = make_canvas(64, 64)
paint_square(canvas, 8, 8, 24)
paint_square(canvas, 20, 20, 24)
print(sum(row.count(2) for row in canvas))
show_picture(canvas, darkest=2)
```

```predict
type: number

Each square is 24 by 24, and the corner of the second is 12 squares
up and across from the first. How many squares hold 2 ink?
```

The shared region has twelve rows and twelve columns,
so 144 squares receive two layers of ink. The colour
scale with `darkest=2` lets us distinguish that region
from the parts that receive one layer.

![Two overlapping squares on a white 64 by 64 grid. Each square is grey where it stands alone and black where the two overlap.](two-overlapping-squares.png)

What if we displayed this same canvas with the default
`darkest=1`? The overlap would no longer be visible, but
its values would still be there.

We could also investigate the total amount of ink. Does
adding the two squares in the opposite order change the
result? What happens to the number of squares covered when
we move the second square further away?

## A grid

Graph paper has horizontal and vertical lines at regular
intervals. To draw something similar, we need a way to
visit positions separated by a chosen distance.

We have used `range()` to visit consecutive integers.
The optional third argument specifies the *step* between
successive values. Which of the two sequences below reaches
16 exactly?

```python exec
id: a-grid-1
print(list(range(0, 17, 4)))
print(list(range(0, 17, 3)))
```

The first sequence contains 0, 4, 8, 12 and 16, while the second
contains 0, 3, 6, 9, 12 and 15. Both exclude the stopping value
17, even though their last values differ.

Our function `paint_grid(canvas, spacing)` should use a
positive integer spacing to draw lines across the whole
canvas. A horizontal line begins in row 0, and further
ones appear at each multiple of the spacing. The same
rule determines the positions of the vertical lines.

How can the function discover the dimensions of the
canvas it receives? We want it to work just as well for
a rectangular sheet as for a square one.

```python exec
id: a-grid-2
toolkit: yes
expect: (lambda c: (paint_grid(c, 2), c[0] == [2, 1, 2, 1, 2] and c[1] == [1, 0, 1, 0, 1])[1])(make_canvas(3, 5))
def paint_grid(canvas, spacing):
    """Paint a line along row 0 and every spacing-th row after it, and along column 0 and every spacing-th column after it."""
    # Each line reaches across the whole canvas.
    # How can you find the number of rows and columns of a canvas you are given?
    # How can a loop move in steps bigger than 1?
    ...
```

```python toolkit-reference
for: a-grid-2
def paint_grid(canvas, spacing):
    """Paint a line along row 0 and every spacing-th row after it, and along column 0 and every spacing-th column after it."""
    rows = len(canvas)
    columns = len(canvas[0])
    for row in range(0, rows, spacing):
        paint_horizontal(canvas, row, 0, columns - 1)
    for column in range(0, columns, spacing):
        paint_vertical(canvas, column, 0, rows - 1)
```

```hint
after: 3 errors
Which `range` counts along the rows in steps of `spacing`? Which
function paints a whole row once you know the row number?
```

```solution
def paint_grid(canvas, spacing):
    """Paint a line along row 0 and every spacing-th row after it, and along column 0 and every spacing-th column after it."""
    rows = len(canvas)
    columns = len(canvas[0])
    for row in range(0, rows, spacing):
        paint_horizontal(canvas, row, 0, columns - 1)
    for column in range(0, columns, spacing):
        paint_vertical(canvas, column, 0, rows - 1)
---
The first loop visits regularly spaced rows and draws a horizontal
line from column 0 to `columns - 1`. The second follows the same
pattern for vertical lines. Where these lines meet, two layers
of ink accumulate.
```

The following image uses a 129 by 129 canvas. We can
work out its spacing from the positions of the lines
and choose a display scale that makes the crossings
distinct.

![A 129 by 129 grid of thin lines, 16 squares apart. The lines are black where a horizontal and a vertical line cross.](a-grid-of-lines.png)

```python exec
id: a-grid-3
# Your grid
```

```hint
Which spacing do the lines in the picture have? Count the squares between
two lines, using the numbers along the edge. The crossings are painted
twice, so which `darkest` makes them black?
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(129, 129)
paint_grid(canvas, 16)
show_picture(canvas, darkest=2)
---
The final index of either dimension is 128, which is a multiple
of 16. The last horizontal and vertical lines therefore coincide
with the upper and right edges of the canvas.
```

Why does the last line fall exactly on the edge in
this example? Consider a canvas with 100 columns and
a spacing of 7. The rightmost column is 99, but the
last multiple of 7 in the canvas is 98.

Could we predict the number of horizontal lines, vertical
lines and crossings on a canvas of any given positive
dimensions? Those three counts provide a way to test
our function without examining every square of the image.

## Your turn: a building

A rectangle can form the wall of a building, and smaller
squares can form its windows. We can use the regular
placement of windows to describe a whole facade with a
few numbers: their size, the space between them and the
dimensions of the wall.

What kind of building would you like to draw? The cell
offers space to develop your own design.

```python exec
id: your-turn-1
# Your building
```

```hint
Windows are small squares. A loop inside a loop, with a row and a column
that grow in steps, can place a whole grid of windows.
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(80, 60)
paint_rectangle(canvas, 5, 5, 74, 54)
for row in range(12, 70, 14):
    for column in range(12, 50, 12):
        paint_square(canvas, row, column, 6)
show_picture(canvas, darkest=2)
---
The windows receive an additional layer of ink because their
positions are already part of the wall. With a display scale of
two, the wall appears grey and the windows appear black.
```

In the example solution, each window receives a second
layer of ink, giving it a different shade from the wall.
A different design might leave some windows unpainted,
vary the sizes on different floors or use several
rectangles for the outline of the building.

How would we arrange the loops if we wanted every
window to remain inside the wall, even when the
dimensions of the building changed?

## Looking back

We have used repetition in two different ways: adjacent
lines fill a region, while regularly spaced lines or
shapes form a pattern. Both rely on choosing which
positions a loop visits.

Our next challenge is to draw a chessboard made of eight
rows and eight columns of blocks, each ten squares wide.
Every other block should be painted. We can investigate
the pattern using the row and column numbers of the
blocks themselves, rather than the individual pixels.

```python challenge
# A chessboard of 8 by 8 blocks, each block 10 squares wide.
canvas = make_canvas(80, 80)
```

What calculation would let us decide whether to paint
any block? Could the same idea produce a checkerboard
with a different number or size of blocks?

On [Fading ink and gradients](tutorial:fading-ink-and-gradients),
we will develop the ink model further, giving ourselves
control over the amount added to each square.

## Where to read more

Wikipedia. *Rectangle.* <https://en.wikipedia.org/wiki/Rectangle>.
An account of the properties of rectangles, including relationships
between their dimensions, area and perimeter.

Downey, A. B. (2015). *Think Python: How to Think Like a Computer
Scientist* (2nd ed.). Green Tea Press.
<https://greenteapress.com/wp/think-python-2e/>. Chapter 4 develops
another approach to drawing shapes through repeated operations
and reusable functions.
