---
title: "A canvas of numbers: painting points and lines"
year: "2026-2027"
version: 2026.12.01.1
---

# A canvas of numbers: painting points and lines

How much of a picture can we make with a list of numbers and a few
functions? The three pictures below began with the same kind of
blank grid. Over the course of this series, we will develop tools
for filling regions, varying the amount of ink and drawing shapes
described by equations.

![A night skyline. Overlapping grey buildings stand under a sky that fades from black to white, above a black road.](a-night-skyline.png)

![A cube on a table drawn in perspective. The cube has a grey front face, a white top and a darker side, and casts a grey shadow on the table top.](a-cube-on-a-table.png)

![Nested squares that grow darker towards the centre, like a stepped pyramid seen from above.](nested-squares.png)

Our first toolkit will contain four operations: making a canvas,
painting a point and drawing horizontal and vertical lines. As we
develop them, we can begin making pictures of our own. The same
functions will become the building blocks for more elaborate images.

## A letter in numbers

The next cell displays seven lists of numbers. Imagine colouring
each 1 black and leaving each 0 white. Can you recognise a letter
in the resulting arrangement?

```python exec
id: a-letter-in-numbers-1
letter = [
    [1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0],
    [1, 1, 1, 1, 0],
    [1, 0, 0, 0, 0],
    [1, 0, 0, 0, 0],
    [1, 0, 0, 0, 0],
    [1, 0, 0, 0, 0],
]
for row in letter:
    print(row)
```

We will think of each number as the amount of *ink* on a square of
paper. A 0 represents no ink and a 1 represents one layer. The whole
grid is a *canvas*: a list of rows, each of which is itself a list.
The expression `canvas[row][column]` selects one square. Columns
are numbered from the left, beginning at 0. We still have a choice
to make about where the first row appears in the picture.

To see the numbers as an image, we need a way to associate each
number with a shade of grey and display the squares in their
corresponding positions. The next cell defines a function,
`show_picture()`, that does this for us.

```python exec
id: a-letter-in-numbers-2
toolkit: yes
def show_picture(canvas, darkest=1, origin="bottom"):
    """Draw a canvas. A square with 0 ink is white. A square with `darkest` ink or more is black.
    origin="bottom" puts row 0 at the bottom of the picture. origin="top" puts it at the top."""
    import matplotlib.pyplot as plt

    rows = len(canvas)
    columns = len(canvas[0])
    longest = max(rows, columns)
    size = min(7, max(3, longest / 5))
    # Scale the figure to the canvas so that every square stays square.
    plt.figure(figsize=(size * columns / longest, size * rows / longest))
    # "gray_r" draws 0 as white. vmin and vmax set which numbers are white and black.
    plt.imshow(canvas, cmap="gray_r", vmin=0, vmax=darkest, interpolation="nearest",
               origin="lower" if origin == "bottom" else "upper")
    # About ten labels along each edge, so a big canvas stays readable.
    plt.xticks(range(0, columns, max(1, columns // 10)))
    plt.yticks(range(0, rows, max(1, rows // 10)))
```

The function uses a Python library called *matplotlib*. Its
`imshow()` operation creates a picture from the lists. There are
three decisions in that call that will matter in our investigations:

- **Colour:** `cmap="gray_r"` selects a greyscale that begins at
  white and ends at black.
- **Amount of ink:** `vmin=0` and `vmax=darkest` establish the
  amounts of ink that correspond to white and black. Intermediate
  amounts give intermediate shades; anything at or above
  `darkest` appears black.
- **Position:** `origin` determines whether row 0 appears at the
  top or the bottom of the picture.

Our canvas can store more than two amounts of ink, including
fractions. An eight-bit grayscale image, by comparison, has
256 possible integer values for each pixel, from 0 to 255.
Our choice of how to interpret the values in a canvas is part
of the design of our drawing tool.

The preceding cell defined a function; the following cell calls it
twice. What difference will the two choices of origin make to
the appearance of the letter?

```python exec
id: a-letter-in-numbers-3
show_picture(letter, origin="top")
show_picture(letter, origin="bottom")
```

```predict
type: choice

Both pictures show the same list. How will the second picture look?

- The letter F, the right way up
  - The list is the same, so the picture is the same.
- The letter F, upside down
  - With origin="bottom", the first row of the list is at the bottom.
```

## Where is row 0?

The same collection of numbers has produced two different
pictures. With the origin at the top, the rows appear in the
order in which we wrote them. With the origin at the bottom,
the first row is at the bottom, and increasing a row number
moves upwards.

We will use the second convention throughout this series so
that row and column coordinates correspond to the vertical
and horizontal axes of a mathematical graph. We can still
choose the top origin for an individual picture by supplying
`origin="top"` to `show_picture()`. Changing the default in
the definition would make that choice apply to subsequent
calls that omit the argument. Later, when we introduce
`paint_xy()`, we will consider how its coordinate convention
relates to the origin.

There is another interesting experiment with our letter.
What if one of the zeros in its second row became a 3?
With `darkest=1`, both a 1 and a 3 appear black. How would
the picture change if we called `show_picture(letter, darkest=3)`?
We could compare the two images while keeping the underlying
list unchanged.

## Lists that share, and lists that copy

A canvas needs several independently changeable rows. We
could begin with a single row of zeros and use it to create
the others, but there are different ways of making that
collection. The following experiments explore what those
choices mean.

### Two names, one list

The assignment to `b` in the next cell takes place before
we change its first element. Will that change also appear
when we display `a`?

```python exec
id: lists-share-1
a = [0, 0, 0]
b = a
b[0] = 1
print(a)
print(a is b)
```

```predict
type: choice

What will `print(a)` show?

- [0, 0, 0]
  - A change to `b` leaves `a` alone, as if `b = a` made a copy. There
    is [a closer look at this](tutorial:two-names-one-list).
- [1, 0, 0]
  - There is one list with two names, so a change through `b` shows
    through `a`.
```

There is one list with two names. The assignment `b = a`
associates the name `b` with the list that `a` already
refers to. Changing an element through either name therefore
changes the object both names refer to.

The operator `is` tells us whether two expressions refer
to the very same object. We could use `==` to investigate
a different relationship: whether two lists have equal
contents.

```
a ──┐
    ├──▶ [1, 0, 0]
b ──┘
```

### A real copy

There are several ways of constructing a new list from an
existing one. We will compare three of them here.

The first print statement lets us investigate the effect
of changing the copy named `c`. The second lets us investigate
whether the three newly assigned names refer to the same
object as `a`.

```python exec
id: lists-copy-1
a = [0, 0, 0]
c = a[:]            # a slice of the whole list is a new list
d = list(a)         # list() builds a new list from the old one
e = a.copy()        # a list knows how to copy itself
c[0] = 1
print(a, c)
print(a is c, a is d, a is e)
```

```predict
type: choice

What do the three `is` tests print?

- True True True
  - Each line would then give the same list a second name. There is
    [a closer look at this](tutorial:two-names-one-list).
- False False False
  - Each of the three builds a new list, so none of them is `a`.
```

Each operation creates a new outer list. Since the elements
of these lists are integers, replacing an element in one
list leaves the others unchanged. A nested list introduces
another possibility: the newly created list may still refer
to objects shared with the original.

### Multiplying a list

The expression `[0] * 3` produces a row of three zeros.
Suppose we use repetition again to produce two rows.
The next cell changes what appears to be a single square.

```python exec
id: lists-multiply-1
row = [0, 0, 0]
grid = [row] * 2
grid[0][0] = 1
print(grid)
print(grid[0] is grid[1])
```

```predict
type: number

Only one square got a 1. How many 1s will the cell print in total?
```

Both rows now contain a 1 in the first position. Repeating
a list repeats the references to its elements. In this case,
the two elements of the outer list both refer to the same
row.

```
grid ──▶ [ ●, ● ]        every row is the same list
           └──┴──▶ [1, 0, 0]
```

Why can we use `[0] * 3` to make an independent row of
numbers? Integers are immutable: assigning to an element
of a list replaces its reference to an integer rather than
changing that integer. An inner list, on the other hand,
can be modified in place.

[Two names, one list](tutorial:two-names-one-list) explores
the distinction between copying a collection and sharing it.

### Your turn: two separate rows

We would like a grid of two rows and three columns, where
changing any square affects that square alone. The following
cell provides a loop in which we can construct the rows, along
with two ways to investigate our result:
the displayed grid should contain just one 1, and the
identity comparison should give `False`.

```python exec
id: separate-rows-1
grid = []
for row_number in range(2):
    # what goes here, so that every row is a new list?
    pass
grid[0][0] = 1
print(grid)                  # a 1 in the first row only
print(grid[0] is grid[1])    # False
```

```solution
grid = []
for row_number in range(2):
    grid.append([0] * 3)       # a new list every time round the loop
grid[0][0] = 1
print(grid)
print(grid[0] is grid[1])
---
The expression `[0] * 3` is evaluated again during each iteration,
creating a separate list for every row. A comprehension such as
`[[0] * 3 for row_number in range(2)]` expresses the same operation.
If we already had a row of numbers, how could we create a separate
copy during each iteration?
```

### Functions get the same list

Our drawing functions will need to work with a canvas that
exists before they are called. How does a Python function
gain access to such a list?

```python exec
id: functions-share-1
def add_one(numbers):
    numbers[0] = numbers[0] + 1

scores = [5, 5, 5]
add_one(scores)
print(scores)
```

```predict
type: choice

What will the cell print?

- [5, 5, 5]
  - The function returned nothing, so nothing changed. There is
    [a closer look at this](tutorial:two-names-one-list).
- [6, 5, 5]
  - `numbers` is another name for the list `scores`.
```

Within the call, the parameter `numbers` refers to the same
list as the caller's name `scores`. The assignment to
`numbers[0]` modifies that list, even though the function
has no return statement.

We will use this behaviour in `paint_point()`: several
calls can add ink to the same canvas. In other situations
we may want a separate result, such as a preview of a
transformation that preserves the original picture.

The next function should return a new list with its first
number increased by one. The supplied list should retain
all its original values. We can use both properties to
investigate our implementation.

```python exec
id: add-one-safely
expect: (lambda s: add_one_safely(s) == [6, 5, 5] and s == [5, 5, 5])([5, 5, 5])
def add_one_safely(numbers):
    """A new list like numbers, with 1 added to the first item. The list that was passed in stays as it was."""
    # Make a copy first, change the copy, and give the copy back.
    ...
```

```solution
def add_one_safely(numbers):
    """A new list like numbers, with 1 added to the first item. The list that was passed in stays as it was."""
    result = numbers[:]
    result[0] = result[0] + 1
    return result
---
Slicing `numbers[:]` creates a new list containing the original
integer values. Replacing the first element of that list leaves
the caller's list unchanged.
```

## A blank canvas

We have enough information to make a canvas of any chosen
positive dimensions. Our function `make_canvas(rows, columns)`
should return a list of the requested number of rows, with
each row containing the requested number of zeros.

The rows also need to be independent of one another. We
have just explored two ways of achieving that. What would
be a useful pair of dimensions for checking that our
function interprets its arguments in the right order?

```python exec
id: make-canvas
toolkit: yes
expect: make_canvas(2, 3) == [[0, 0, 0], [0, 0, 0]] and (lambda c: c[0] is not c[1])(make_canvas(2, 2))
def make_canvas(rows, columns):
    """A canvas of this size with no ink on any square."""
    # Inputs: what type is rows? What type is columns?
    # Returns: what type should come back? What does it look like when it is empty?
    # A canvas is a list of rows, and every row is a list of numbers.
    # Each row must be its own list. What did the experiments show about [row] * 2?
    # Hint: start with an empty list, loop once for every row, and append a new row each time.
    ...
```

```python toolkit-reference
for: make-canvas
def make_canvas(rows, columns):
    """A canvas of this size with no ink on any square."""
    canvas = []
    for row in range(rows):
        canvas.append([0] * columns)
    return canvas
```

```hint
after: 3 errors
Which line of the error is yours? What did you expect
`make_canvas(2, 3)` to return, and what did it return?
```

```hint
after: 6 errors
title: some steps
1. Start with an empty list called `canvas`.
2. Go round a loop once for each row. Inside it, add a new list of
   `columns` zeros to `canvas`.
3. Return `canvas` after the loop.

**Think about:** which part of `[row] * 2` made every row the same
list, and why a loop does not.
```

```solution
def make_canvas(rows, columns):
    """A canvas of this size with no ink on any square."""
    canvas = []
    for row in range(rows):
        canvas.append([0] * columns)
    return canvas
---
Each iteration constructs a new row of zeros and appends that row
to the canvas. Because every row is a separate list, changing a
square in one row cannot change another row.
```

The following cell uses the function to make five rows of
eight squares. We can compare the printed dimensions with
the axes of the resulting image.

```python exec
id: a-blank-canvas-1
canvas = make_canvas(5, 8)
show_picture(canvas)
print(len(canvas), "rows of", len(canvas[0]))
```

## A point

Adding ink to one square is the smallest drawing operation
in our toolkit. We want `paint_point(canvas, row, column)`
to add 1 to the value at the specified position, with the
rest of the canvas unchanged. For now we assume the
coordinates are valid positions within the canvas.

How does the experiment with `add_one()` help us decide
whether this function needs to return anything?

```python exec
id: paint-point
toolkit: yes
expect: (lambda c: (paint_point(c, 1, 2), c[1][2] == 1 and sum(map(sum, c)) == 1)[1])(make_canvas(3, 4))
def paint_point(canvas, row, column):
    """Add 1 ink to the square at this row and column."""
    # Inputs: what type is each of the three inputs?
    # Returns: does this function need to return anything? Think about `add_one`.
    ...
```

```python toolkit-reference
for: paint-point
def paint_point(canvas, row, column):
    """Add 1 ink to the square at this row and column."""
    canvas[row][column] = canvas[row][column] + 1
```

```solution
def paint_point(canvas, row, column):
    """Add 1 ink to the square at this row and column."""
    canvas[row][column] = canvas[row][column] + 1
---
The assignment changes the element of the row selected by the two
indexes. Since the caller and the parameter refer to the same
canvas, the change is visible without returning a new grid.
```

We can now use our two operations to create this picture
of three points. The numbers along the axes give us the
coordinates. In which order would the function receive
those two numbers?

![A white 16 by 16 grid with three black squares: one near the bottom left, one in the middle and one near the upper right.](three-points.png)

```python exec
id: paint-a-point-1
# Your picture of three points
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(16, 16)
paint_point(canvas, 3, 4)
paint_point(canvas, 8, 8)
paint_point(canvas, 12, 13)
show_picture(canvas)
---
The arguments to `paint_point` are the row and then the column.
The point at horizontal coordinate 4 and vertical coordinate 3
therefore appears in the call as `paint_point(canvas, 3, 4)`.
```

Our ink model also allows us to paint a square more than
once. The next cell paints the same position twice. What
will its value be, and how will it appear when the default
`darkest` is 1?

```python exec
id: paint-a-point-2
canvas = make_canvas(5, 5)
paint_point(canvas, 2, 3)
paint_point(canvas, 2, 3)
print(canvas[2][3])
show_picture(canvas)
```

```predict
type: number

What will the cell print?
```

The value is 2. At the default scale it looks the same
as a square containing 1. We can reveal the difference
by choosing `darkest=2` and painting another square just
once.

There is room to investigate the coordinates, too.
A rectangular canvas makes a useful experiment: swapping
row and column might identify a different square, or a
position outside the canvas altogether. Python's negative
indexes can refer to positions at the opposite end of
a row. What behaviour would we want in a future version
of our drawing tool if a coordinate fell outside its
intended bounds?

## Lines

A horizontal line consists of a sequence of squares whose column
numbers change while the row number remains fixed. By reversing
those roles, we can use essentially the same approach to draw
a vertical line.

Our two functions should paint every square from the
starting coordinate through the ending coordinate,
including both endpoints. That convention means that a
line starting and ending at the same coordinate paints
one square.

We already have an operation that paints a single point.
How might we use it to express the repetition in each
line?

```python exec
id: lines-1
toolkit: yes
expect: (lambda c: (paint_horizontal(c, 1, 1, 3), c[1] == [0, 1, 1, 1, 0])[1])(make_canvas(3, 5))
def paint_horizontal(canvas, row, start_column, end_column):
    """Paint a run of squares along one row, from start_column to end_column."""
    # Decide: does the run include the end column? Keep your choice in every function.
    # Which earlier function paints one square? What needs to repeat?
    ...
```

```python exec
id: lines-2
toolkit: yes
expect: (lambda c: (paint_vertical(c, 2, 0, 2), [r[2] for r in c] == [1, 1, 1])[1])(make_canvas(3, 4))
def paint_vertical(canvas, column, start_row, end_row):
    """Paint a run of squares down one column, from start_row to end_row."""
    # How is this like paint_horizontal? What is different?
    ...
```

```python toolkit-reference
for: lines-1
def paint_horizontal(canvas, row, start_column, end_column):
    """Paint a run of squares along one row, from start_column to end_column."""
    for column in range(start_column, end_column + 1):
        paint_point(canvas, row, column)
```

```python toolkit-reference
for: lines-2
def paint_vertical(canvas, column, start_row, end_row):
    """Paint a run of squares down one column, from start_row to end_row."""
    for row in range(start_row, end_row + 1):
        paint_point(canvas, row, column)
```

```hint
for: lines-1
after: 3 errors
`range(2, 5)` gives 2, 3 and 4. Which squares does your loop paint when
`start_column` is 1 and `end_column` is 3? Does the last square get its
ink?
```

```solution
for: lines-1
def paint_horizontal(canvas, row, start_column, end_column):
    """Paint a run of squares along one row, from start_column to end_column."""
    for column in range(start_column, end_column + 1):
        paint_point(canvas, row, column)
---
The stopping value of `range()` is excluded. Adding 1 to the last
column includes that column in the loop, so the two endpoints
both receive ink.
```

```solution
for: lines-2
def paint_vertical(canvas, column, start_row, end_row):
    """Paint a run of squares down one column, from start_row to end_row."""
    for row in range(start_row, end_row + 1):
        paint_point(canvas, row, column)
---
The same approach works for a vertical line: we visit successive
rows while keeping the column fixed.
```

A line has a beginning, an end and an orientation. We
could investigate the implementation by counting how many
squares receive ink for a line from 1 to 3, for a line
with equal endpoints, and for a line whose start is
greater than its end.

## Your turn: a letter

The following letter E is drawn on a canvas of 32 by 32.
We can reconstruct the picture by identifying the
individual lines that form it. Where do those lines share
a square?

![A black capital letter E on a white 32 by 32 grid: a vertical bar with three horizontal arms, the middle arm shorter.](a-letter-e.png)

```python exec
id: your-turn-1
# Your letter E
```

```hint
Four lines make the whole E. Which of them are horizontal and which are
vertical? What do the numbers along the edge tell you about where each
one starts and ends?
```

```solution
needs: setup/painting/toolkit.py
canvas = make_canvas(32, 32)
paint_vertical(canvas, 6, 5, 25)
paint_horizontal(canvas, 5, 6, 24)
paint_horizontal(canvas, 15, 6, 20)
paint_horizontal(canvas, 25, 6, 24)
show_picture(canvas)
---
Each of the three intersections between the vertical bar and a
horizontal arm receives two layers of ink. Displaying the canvas
with `darkest=2` distinguishes those squares from the rest of the
letter.
```

The overlapping squares are an example of a feature of
our drawing functions: a series of operations can add
different amounts of ink to different parts of a picture.
Displaying the E with `darkest=2` lets us see where
that happens.

What other shapes could we draw using the same functions?
A canvas that is wider than it is tall offers a way to
explore a different problem: painting its whole bottom
row and its last column. Their shared corner gives us
an independent check on the total amount of ink.

## Looking back

What difference did it make to separate the canvas,
the operation that modifies it and the function that
displays it? We can change the appearance of an image
without changing its data, and we can compose several
drawing operations before displaying anything.

There is a challenge to explore with the toolkit we
have created: painting the first letter of your name
using points and horizontal and vertical lines. Some
letters lend themselves to that approach; others may
suggest a new drawing operation we would like to develop.

```python challenge
# Paint the first letter of your name.
# Your toolkit has make_canvas, paint_point, paint_horizontal,
# paint_vertical and show_picture.
```

The next page, [Rectangles and grids](tutorial:rectangles-and-grids),
explores how to use these functions to paint whole regions
and create patterns.

## Where to read more

Wikipedia. *Raster graphics.*
<https://en.wikipedia.org/wiki/Raster_graphics>. An introduction
to pictures represented by a grid of pixels and their use in
screens and printers.

Downey, A. B. (2015). *Think Python: How to Think Like a Computer
Scientist* (2nd ed.). Green Tea Press.
<https://greenteapress.com/wp/think-python-2e/>. Chapter 10
explores lists and the kinds of operations we used in building
our canvas.
