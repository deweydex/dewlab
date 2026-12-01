---
title: "A window on a picture: convolution"
year: "2026-2027"
version: 2026.12.01.1
---

# A window on a picture: convolution

When we look at a picture, the relationship between neighbouring
pixels can be as interesting as the individual pixel values.
An area where the values are similar might belong to the same
surface, whereas a sudden change could indicate the edge of an
object. How could we investigate those relationships computationally?

In [The dot product](tutorial:the-dot-product), we explored how
a list of weights determines the contribution of each value to a
sum. Here we will arrange those weights in a small grid called
a *kernel*, often three rows by three columns. Placing the kernel
over a block of the picture allows us to calculate a weighted sum
of the corresponding pixels.

By moving the kernel across the picture, we can construct a new
image in which each value describes a neighbourhood in the
original. We will develop the operations for selecting a block,
arranging its numbers in a list and applying the weighted sum
before putting the whole process together.

## A block of the picture

Suppose we want a square block beginning at row 1 and column 1 of
a three-by-three grid:

| | Column 0 | Column 1 | Column 2 |
|---|---:|---:|---:|
| Row 0 | 1 | 2 | 3 |
| Row 1 | 4 | 5 | 6 |
| Row 2 | 7 | 8 | 9 |

The two-by-two block contains the values 5 and 6 in its first row
and 8 and 9 in its second. In Python, a slice such as `numbers[2:5]`
takes the elements at indexes 2, 3 and 4, excluding the upper
boundary. Could we use a slice for each row to retrieve the block?

Our function `get_patch(canvas, row, column, size)` should return
a new list of rows containing the requested square block. For now,
we assume that the size is positive and the whole block lies
within the original canvas.

```python exec
id: get-patch-1
toolkit: yes
expect: get_patch([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1, 1, 2) == [[5, 6], [8, 9]]
def get_patch(canvas, row, column, size):
    """The size-by-size block of the canvas whose smallest row and column are row and column."""
    # Returns: a block, which is a list of lists. How many rows does it have?
    # How do you take size numbers from one row? (A slice takes the numbers from a up to, not including, b.)
    ...
```

```python toolkit-reference
for: get-patch-1
def get_patch(canvas, row, column, size):
    patch = []
    for r in range(row, row + size):
        patch.append(canvas[r][column:column + size])    # a slice takes size numbers from one row
    return patch
```

```hint
after: 3 errors
Print `get_patch(canvas, 1, 1, 2)` for a small canvas. Is the block 2
rows tall? Does each row have 2 numbers?
```

```solution
def get_patch(canvas, row, column, size):
    patch = []
    for r in range(row, row + size):
        patch.append(canvas[r][column:column + size])    # a slice takes size numbers from one row
    return patch
---
The outer loop visits the rows from `row` through `row + size - 1`.
Taking a slice of each row produces a separate list of the corresponding
columns, so we can return the patch without changing the original
picture.
```

To use our existing dot product function, we need to arrange the
values of a grid in one list. The function `flatten(grid)` should
visit each row in order, preserving the order of its entries.

The patch in our earlier example would therefore become
`[5, 6, 8, 9]`. Can we develop the same operation for a grid
with any number of rows, including an empty grid?

```python exec
id: flatten-1
toolkit: yes
expect: flatten([[1, 2], [3, 4]]) == [1, 2, 3, 4] and flatten([]) == []
def flatten(grid):
    """One list holding the numbers of a list of lists, row after row."""
    # What do you start with? What does each row add?
    ...
```

```python toolkit-reference
for: flatten-1
def flatten(grid):
    flat = []
    for row in grid:
        for value in row:
            flat.append(value)
    return flat
```

```hint
after: 3 errors
Work through `flatten([[1, 2], [3, 4]])` by hand. What does the list
hold after the first row, and after the second?
```

```solution
def flatten(grid):
    flat = []
    for row in grid:
        for value in row:
            flat.append(value)
    return flat
---
The nested loops visit the entries in row order, appending each to
one new list. If the grid has no rows, there are no iterations and the
function returns an empty list.
```

We can now develop `apply_kernel(canvas, kernel, row, column)`,
which selects a patch of the same size as the square kernel and
returns their dot product. Flattening both grids in the same order
ensures that each weight is paired with the intended pixel.

```python exec
id: apply-kernel-1
toolkit: yes
expect: apply_kernel([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[0, 0], [0, 1]], 1, 1) == 9 and apply_kernel([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[1, 0], [0, 0]], 1, 1) == 5
def apply_kernel(canvas, kernel, row, column):
    """The dot product of the block that starts at (row, column) with the kernel."""
    # How big is the block? Which of your functions does each part of the job?
    ...
```

```python toolkit-reference
for: apply-kernel-1
def apply_kernel(canvas, kernel, row, column):
    patch = get_patch(canvas, row, column, len(kernel))
    return dot(flatten(patch), flatten(kernel))
```

```hint
after: 3 errors
The block has the same size as the kernel, and `len(kernel)` gives it.
Which two lists does `dot` need, and which function turns a block into a
list?
```

```solution
def apply_kernel(canvas, kernel, row, column):
    patch = get_patch(canvas, row, column, len(kernel))
    return dot(flatten(patch), flatten(kernel))
---
We can compose our three functions: `get_patch` selects the block,
`flatten` puts its values and the weights into the same row-by-row
order, and `dot` calculates their weighted sum. The starting row
and column identify the smallest indexes of the patch, rather than
its centre.
```

In the following experiment, a three-by-three square of ink sits
within a six-by-six canvas. The kernel consists of nine equal
weights of $1/9$, so its dot product with a patch calculates the
mean amount of ink in that patch.

At which of the three starting positions in the next cell will
the window lie entirely within the painted square? What fraction
of the window receives ink at each of the other positions?

```python exec
id: apply-kernel-2
canvas = make_canvas(6, 6)
paint_square(canvas, 1, 1, 3)
average = [[1 / 9, 1 / 9, 1 / 9], [1 / 9, 1 / 9, 1 / 9], [1 / 9, 1 / 9, 1 / 9]]
print(apply_kernel(canvas, average, 0, 0))     # the window starts at a corner of the square
print(apply_kernel(canvas, average, 1, 1))     # the window is full of ink
print(apply_kernel(canvas, average, 3, 3))
```

```predict
type: number
tolerance: 0.01

What is the last number the cell prints, for the window at (3, 3)?
```

Because $1/9$ cannot be represented exactly as a finite binary
fraction, we may see small differences between the computed
values and the fractions we calculated by hand. Those differences
reflect the representation of the numbers rather than a change
in the underlying mathematical calculation.

## Slide the window

Our next function will apply the kernel at every position where
the window fits entirely within the original canvas. Each weighted
sum becomes one value in a new canvas, leaving the original
picture available for comparison.

Consider a picture that has five rows and a kernel that has three
rows. The window can begin at rows 0, 1 or 2, so the resulting
picture has just three rows. Can we express the same calculation
for an arbitrary canvas and square kernel?

Our function `convolve(canvas, kernel)` assumes that the kernel
is non-empty and fits within both dimensions of the canvas.
The two grids may have different shapes: a rectangular picture
still works with a square kernel.

```python exec
id: convolve-1
toolkit: yes
expect: convolve([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[0, 0], [0, 1]]) == [[5, 6], [8, 9]]
def convolve(canvas, kernel):
    """A new canvas, where each square is apply_kernel at that position of the old one."""
    # How many rows and columns does the new canvas have, for a kernel of size 3? For size 5?
    # Which of your functions makes a blank canvas of that size?
    ...
```

```python toolkit-reference
for: convolve-1
def convolve(canvas, kernel):
    size = len(kernel)
    result = make_canvas(len(canvas) - size + 1, len(canvas[0]) - size + 1)
    for row in range(len(result)):
        for column in range(len(result[0])):
            result[row][column] = apply_kernel(canvas, kernel, row, column)
    return result
```

```hint
after: 3 errors
For a canvas of 3 rows and a kernel of size 2, the window can start at
row 0 and row 1, and no later, because it must stay on the canvas. How
many rows does the new canvas have? Does `make_canvas` get that size?
```

```solution
def convolve(canvas, kernel):
    size = len(kernel)
    result = make_canvas(len(canvas) - size + 1, len(canvas[0]) - size + 1)
    for row in range(len(result)):
        for column in range(len(result[0])):
            result[row][column] = apply_kernel(canvas, kernel, row, column)
    return result
---
For a kernel of size $k$, the final possible starting row is
`len(canvas) - k`. Since the starting indexes include zero, there
are `len(canvas) - k + 1` output rows. The same calculation gives
the number of output columns, and the loops visit every valid
starting position exactly once.
```

A kernel with a 1 in the middle and zeros elsewhere selects just
the central pixel of each patch. We call this the *identity
kernel* because it leaves the selected pixel values unchanged.
Our implementation does not calculate results for windows that
extend past the canvas, however, so we expect the new picture to
contain only the interior of the original.

In the next cell, we paint a square on an eight-by-eight canvas
and apply the three-by-three identity kernel. Before running the
cell, we can work out the dimensions of the resulting image and
consider which rows and columns of the original will remain.

```python exec
id: convolve-2
canvas = make_canvas(8, 8)
paint_square(canvas, 2, 2, 4)
identity = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
same = convolve(canvas, identity)
print(len(same), len(same[0]))                  # smaller than the canvas
print(same[0] == canvas[1][1:7])                # the identity kernel keeps the picture, one square in
show_picture(canvas, darkest=1)
show_picture(same, darkest=1)
```

```predict
type: number

How many columns will the new canvas have? The first printed line gives
its number of rows followed by its number of columns.
```

The second printed line compares the first row of the result with
the corresponding interior portion of the original. Could we
extend that test to every row? A picture with different values
at every position would give us a way to detect a shift of even
one pixel.

## Looking back

The operation we have developed is commonly called a convolution
in image processing and neural networks. More precisely, we have
implemented *cross-correlation*: mathematical convolution reverses
the kernel along both axes before sliding it across the image.
The two calculations agree when the weights are unchanged by a
180-degree rotation, as in the identity and averaging kernels.

Our next challenge is to reduce the dimensions of a picture by
averaging non-overlapping two-by-two blocks. How does that differ
from moving our averaging kernel one square at a time?
We could develop a `shrink(canvas)` function for pictures with an
even number of rows and columns, reusing the tools from this page.

```python challenge
# Half-size pictures. Your toolkit has get_patch, flatten and convolve.
canvas = make_canvas(8, 8)
paint_square(canvas, 2, 2, 4)
```

In [Kernels at work](tutorial:kernels-at-work), we will explore
what happens when we choose weights to highlight differences
rather than simply average neighbouring values.

## Where to read more

Wikipedia. *Kernel (image processing).*
<https://en.wikipedia.org/wiki/Kernel_(image_processing)>. Examples
of the different effects we can achieve by applying kernels to
pictures.
