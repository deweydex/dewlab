---
title: "Matrices: adding, scaling and transposing a grid of numbers"
year: "2026-2027"
version: 2026.12.17.1
worlds:
  pixel-art: Pictures made of small squares, the way a screen draws them.
  photos: Photographs, and the filters that change them.
datasets: [grace-hopper]
covers:
  a-grid-that-draws-a-picture:
    touches: [CMPS-LO1, MIT-6.3]
  darker-scaling-a-grid:
    touches: [CMPS-LO4]
  overlay-adding-two-grids:
    touches: [CMPS-LO4]
  corner-to-corner-the-transpose:
    touches: [CMPS-LO4]
---

# Matrices: adding, scaling and transposing a grid of numbers

## A grid that draws a picture

A grid of numbers can hold a drawing or a photograph. If we halve
every number, one picture can get lighter and the other darker.

Let’s start with ink, as in [A canvas of numbers](tutorial:a-canvas-of-numbers).
Here we’ll draw one character per square, from a space for no ink
(0) to an `@` for the most ink (9).

```python exec
id: nine-numbers-that-draw-a-picture-1
ramp = " .:-=+*#%@"

pixels = [
    [0, 0, 9, 0, 0],
    [0, 9, 9, 9, 0],
    [9, 9, 9, 9, 9],
    [0, 9, 9, 9, 0],
    [0, 0, 9, 0, 0],
]

for row in pixels:
    print("".join(ramp[value] for value in row))
```

```predict
What will the picture be?

- A diamond
  - The rows grow from one 9 to three, then five, and shrink again.
- A cross
  - The middle row and column are full of 9s. Where else do 9s appear?
- A square with a hole
  - Which number sits at the very centre of the grid?
```

Which four 9s could we change to 0 to leave a cross just one
square thick?

<details class="dl-answer"><summary>Finding the four squares</summary>

The middle row and column already form the cross. In the second and
fourth rows, we can replace `[0, 9, 9, 9, 0]` with `[0, 0, 9, 0, 0]`.

We’ll use the diamond again. To keep it, we can make a copy with
`cross = [row[:] for row in pixels]` before the loop, change rows
1 and 3 of `cross` in Python and draw it with `for row in cross:`.

</details>

<details class="dl-answer"><summary>How the last line draws a row</summary>

`ramp` is a string of ten characters. For each number in a row,
`ramp[value]` picks one character. The space is at position 0 and
the `@` is at position 9. Then `"".join(...)` puts the characters
together with nothing between them.

</details>

A *matrix* is a rectangular grid of numbers. Its *shape* tells us
how many *rows* run across it and how many *columns* run down it,
in that order. Our diamond has 5 rows and 5 columns, so its shape
is 5×5.

In maths we’ll write $a_{ij}$ for the entry in row $i$, column $j$,
counting from 1. Python counts from 0. So the top left entry,
$a_{11}$, is `pixels[0][0]`.

```python exec
id: nine-numbers-that-draw-a-picture-2
print(pixels[0])
print(pixels[1][3])
```

```predict
type: number

What will the last line print?
```

`pixels[1][3]` picks out the second row and the fourth column.
That’s $a_{24}$. In the diamond we find a 9 there. What would we
find in the cross?

## Darker? Scaling a grid

Halving 8 units of ink leaves 4, so the square gets lighter.
In a greyscale photo, each number measures the brightness of
one *pixel*, a single square of the picture. Here 0 means black
and 255 means white. If a pixel goes from 200 to 100, which
end of the scale does it move towards?

We can try both ideas with the same operation. A *scalar* is a
single number, such as $0.5$. Multiplying every entry of a matrix
by the same number is called *scalar multiplication*.

$$k\begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} ka & kb \\ kc & kd \end{bmatrix}$$

How could we write `scale(k, m)` so it returns a new matrix and
leaves `m` available for comparison? For example, `scale(0.5, [[8, 2]])`
should give us `[[4.0, 1.0]]`.

This is the first of three functions we’ll write for our matrix
toolkit. We’ll use them again on later pages.

```python exec
id: grid-scale
toolkit: yes
def scale(k, m):
    """A new matrix: every entry of m multiplied by k."""
    ...
```

```python toolkit-reference
for: grid-scale
def scale(k, m):
    """A new matrix: every entry of m multiplied by k."""
    return [[k * value for value in row] for row in m]
```

```inputs
scale(2, [[1, 2], [3, 4]])
scale(0, [[5, 6]])
scale(-1, [[1], [2]])
scale(3, pixels) == [[3 * v for v in row] for row in pixels]
```

```hint
For one row we need `k * value` for each number in that row. A
loop or a [comprehension](tutorial:comprehensions-and-grids) can
build that list. How could we repeat the process for each row?
```

```solution
def scale(k, m):
    """A new matrix: every entry of m multiplied by k."""
    result = []
    for row in m:
        new_row = []
        for value in row:
            new_row.append(k * value)
        result.append(new_row)
    return result
---
We make a new list for each row. That leaves the original picture
available if we want to try a different scale.
```

Before we halve the ink in the diamond, let’s see how far the
scale goes. Doubling the ink takes each 9 to 18.

```python exec
id: darker-scaling-a-grid-1
darker = scale(2, pixels)
for row in darker:
    print("".join(ramp[value] for value in row))
```

```predict
What will happen?

- A darker diamond
  - The numbers have doubled. How many symbols can we draw?
- The same diamond
  - The diamond already uses the last character in the string.
- An error
  - Where would `ramp[18]` have to look in a string of ten characters?
```

The drawing stops with `IndexError: string index out of range`.
The calculation has already finished. We can check by adding
`print(darker[0])` just before the loop and running the cell again.
The first row contains the 18 we expected, but the last character
we can look up is `ramp[9]`.

The next function, `show`, rounds each value to a whole number,
then uses 0 for anything below 0 and 9 for anything above 9.
That gives us a character for every value we’ve calculated.

```python exec
id: grid-show
toolkit: yes
RAMP = " .:-=+*#%@"


def show(grid):
    """Draw a grid of numbers from 0 to 9 as text, one character a number."""
    for row in grid:
        line = ""
        for value in row:
            level = min(9, max(0, round(value)))
            line = line + RAMP[level]
        print(line)
```

```python exec
id: darker-scaling-a-grid-2
show(scale(2, pixels))
print()
show(scale(0.5, pixels))
```

The doubled diamond looks the same. Both 9 and 18 appear as `@`.
In the paler diamond, half of 9 is 4.5. Python’s `round` takes a
tie like this to the nearest even integer, here 4. That gives us
`=`. In our photo, halving 200 gives us 100, closer to black.

Does `show` change the numbers it draws? To check, we can add
`pair = [[9, 18]]`, `show(pair)` and `print(pair)` on separate
lines in the cell above. Which output would we need to keep if
we wanted to halve the original values later?

## Overlay: adding two grids

Could we give the diamond a frame? One way is to add the ink in
each square of the frame to the ink in the matching square of the
diamond. That’s *matrix addition*.

$$\begin{bmatrix} a & b \\ c & d \end{bmatrix} + \begin{bmatrix} e & f \\ g & h \end{bmatrix} = \begin{bmatrix} a+e & b+f \\ c+g & d+h \end{bmatrix}$$

Here is a frame the same size as the diamond.

```python exec
id: overlay-adding-two-grids-1
frame = [
    [5, 5, 5, 5, 5],
    [5, 0, 0, 0, 5],
    [5, 0, 0, 0, 5],
    [5, 0, 0, 0, 5],
    [5, 5, 5, 5, 5],
]
show(frame)
```

Where the top of the diamond meets the frame, we’ll have 9 + 5.
What number should we store there? Which character will `show` use?

For `add(a, b)`, every entry needs a partner. We’ll work with
non-empty rectangular grids. If their shapes match, we want a new
matrix of sums. If they differ, what message would help someone
work out why?

A line such as `raise ValueError("the grids have different shapes")`
stops the function and supplies our explanation.
[Reading an error message](tutorial:reading-an-error-message)
shows where to find it.

```python exec
id: grid-add
toolkit: yes
def add(a, b):
    """A new matrix: a and b added position by position.

    Raises ValueError if a and b are not the same shape.
    """
    ...
```

```python toolkit-reference
for: grid-add
def add(a, b):
    """A new matrix: a and b added position by position.

    Raises ValueError if a and b are not the same shape.
    """
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise ValueError("a and b are not the same shape")
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
```

```inputs
add([[1, 2], [3, 4]], [[10, 20], [30, 40]])
add([[1, 2, 3]], [[0, 0, 1]])
add(pixels, frame)[0]
```

```hint
`len(a)` counts the rows. How could we use `len(a[0])` to check
the other dimension? Once both dimensions match, we can add
`a[i][j]` and `b[i][j]` at each position.
```

```solution
def add(a, b):
    """A new matrix: a and b added position by position.

    Raises ValueError if a and b are not the same shape.
    """
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        raise ValueError("a and b are not the same shape")
    result = []
    for i in range(len(a)):
        new_row = []
        for j in range(len(a[0])):
            new_row.append(a[i][j] + b[i][j])
        result.append(new_row)
    return result
---
Imagine adding a 2×2 grid to a 3×3 grid. A loop over the 3×3 grid
would run out of partners. A loop over the 2×2 grid would finish
without warning us that five numbers had been left out.
```

```python exec
id: overlay-adding-two-grids-4
show(add(pixels, frame))
```

The sum at the top is 14, which `show` displays as `@`. The next
cell deliberately pairs the diamond with a smaller grid.

```python exec
id: overlay-adding-two-grids-2
small = [[1, 1], [1, 1]]
add(pixels, small)
```

A `ValueError` with your message tells us the shape check worked.

Now we can swap the order of the two pictures. For numbers,
$3 + 5 = 5 + 3$. Here’s a way to test the whole grid.

```python exec
id: overlay-adding-two-grids-3
print(add(pixels, frame) == add(frame, pixels))
```

```predict
Will the two overlays be the same?

- True
  - Each position adds the same two numbers, in either order.
- False
  - Here the pictures share their ink. What sum do we get at the top in each order?
```

## Corner to corner: the transpose

This time we’ll move numbers to new positions. The *transpose*
of a matrix $A$, written $A^T$, turns each row into a column.
The entry at row $i$, column $j$ moves to row $j$, column $i$.

Imagine testing our function on the diamond and seeing exactly
the same picture. Could we tell whether the function worked?
Let’s try a shape that gives us more evidence.

```python exec
id: corner-to-corner-the-transpose-1
flag = [
    [9, 9, 9, 9],
    [9, 0, 0, 0],
    [9, 9, 9, 0],
    [9, 0, 0, 0],
    [9, 0, 0, 0],
]
show(flag)
```

The F has 5 rows and 4 columns. How many rows will its transpose
have, and what will the first one look like? We can use those
predictions to test `transpose(m)`.

```python exec
id: grid-transpose
toolkit: yes
def transpose(m):
    """A new matrix: the rows of m become its columns."""
    ...
```

```python toolkit-reference
for: grid-transpose
def transpose(m):
    """A new matrix: the rows of m become its columns."""
    return [[row[j] for row in m] for j in range(len(m[0]))]
```

```inputs
transpose([[1, 2, 3], [4, 5, 6]])
transpose([[1, 2], [3, 4], [5, 6]])
transpose([[7]])
transpose(flag)
```

```hint
To build the first row of the result, we can collect the first
entry of each row with `[row[0] for row in m]`. For the next
row we’d use `row[1]`. How far should the index go?
```

```solution
def transpose(m):
    """A new matrix: the rows of m become its columns."""
    result = []
    for j in range(len(m[0])):
        new_row = []
        for row in m:
            new_row.append(row[j])
        result.append(new_row)
    return result
---
The loop runs once for each column of `m`, `len(m[0])` times, so a 5×4
matrix gives a 4×5 one.
```

```python exec
id: corner-to-corner-the-transpose-3
show(transpose(flag))
```

The first column of five 9s now runs across the top. The entries
at `flag[0][0]`, `flag[1][1]` and every other position where the
two indices agree all keep their places.

A matrix that equals its own transpose is *symmetric*. We expect
one `True` and one `False` below. If `transpose` simply returned
`m` unchanged, which line would reveal the mistake?

```python exec
id: corner-to-corner-the-transpose-2
print(transpose(pixels) == pixels)
print(transpose(flag) == flag)
```

## Your turn

The next challenge brings together `scale`, `add` and `transpose`.

<div class="dl-world" data-world="pixel-art">

A *sprite* is a small picture we might use in a game. This one
fits in a 7×7 grid.

1. What would the sprite look like with half as much ink?
2. Starting again with the original sprite, how could we add it
   to its transpose? Is the result symmetric?
3. Could you design a square sprite for which that sum loses its
   symmetry, or explain why every attempt must fail?

```python exec
id: grid-your-world--pixel-art
sprite = [
    [0, 0, 9, 9, 9, 0, 0],
    [0, 9, 3, 9, 3, 9, 0],
    [9, 9, 9, 9, 9, 9, 9],
    [9, 0, 9, 0, 9, 0, 9],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
]
show(sprite)
```

```hint
Which function changes the amount of ink? For the second picture,
we can give the sum a name, `overlay`. What would comparing
`transpose(overlay)` with `overlay` tell us?
```

```solution
{{include: setup/matrices/grid.py}}

sprite = [
    [0, 0, 9, 9, 9, 0, 0],
    [0, 9, 3, 9, 3, 9, 0],
    [9, 9, 9, 9, 9, 9, 9],
    [9, 0, 9, 0, 9, 0, 9],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
]
show(scale(0.5, sprite))
print()
overlay = add(sprite, transpose(sprite))
show(overlay)
print(transpose(overlay) == overlay)
---
For a square sprite the overlay is always symmetric. At $(i,j)$
we have $a_{ij}+a_{ji}$. At $(j,i)$ we have the same two numbers
in reverse order.

The 5×4 letter F and its 4×5 transpose have different shapes,
so we couldn’t form that sum with the F.
```

</div>

<div class="dl-world" data-world="photos">

The next cell draws a portrait of Grace Hopper, a pioneer of
programming languages, from 70 rows of 60 numbers. Here 0 means
black and 255 means white. The cell also makes a *gradient*, a
grid that changes smoothly from black on the left to white on
the right. We can see it by adding `draw(gradient)`.

1. Does halving the values make the portrait paler or darker?
   We can use `draw` to check the prediction we made earlier.
2. If we transpose the original, how many rows will we have?
3. How could we mix equal amounts of the original portrait and the
   gradient while keeping every value between 0 and 255?

```python exec
id: grid-your-world--photos
import matplotlib.pyplot as plt

text = await load_text("grace-hopper.csv")
photo = [[int(value) for value in line.split(",")] for line in text.splitlines()]
print(len(photo), "rows of", len(photo[0]))

gradient = [[round(255 * j / 59) for j in range(60)] for i in range(70)]


def draw(grid):
    """Draw a grid of numbers from 0 to 255 as a greyscale picture."""
    plt.figure()
    plt.imshow(grid, cmap="gray", vmin=0, vmax=255)
    plt.axis("off")


draw(photo)
```

```hint
How would you mix a pixel of 200 with a pixel of 100 to get
150? Which two functions in our toolkit could do the same for
the whole picture?
```

```solution
{{include: setup/matrices/grid.py}}

import matplotlib.pyplot as plt

text = await load_text("grace-hopper.csv")
photo = [[int(value) for value in line.split(",")] for line in text.splitlines()]
print(len(photo), "rows of", len(photo[0]))

gradient = [[round(255 * j / 59) for j in range(60)] for i in range(70)]


def draw(grid):
    """Draw a grid of numbers from 0 to 255 as a greyscale picture."""
    plt.figure()
    plt.imshow(grid, cmap="gray", vmin=0, vmax=255)
    plt.axis("off")


draw(scale(0.5, photo))
draw(transpose(photo))
draw(add(scale(0.5, photo), scale(0.5, gradient)))
---
The portrait gets darker because each pixel is now half as
bright on our scale. The transpose has 60 rows and 70 columns.
In the last picture, each average lies between the two original
values, so it stays in range. How does the picture change if
the portrait contributes three quarters and the gradient one
quarter?
```

</div>

## Looking back

Can you find two grids that look the same when we draw them
with `show` but look different after we halve their values?

For a final challenge, imagine sliding a copy of the diamond one
square to the right. Where would the two pictures disagree?

In the Notebook we can compare each number with its neighbour to
the left. For the first square of each row, let’s imagine a blank
square just outside the picture, with a value of 0. What outline
appears if we keep the absolute differences, so both a rise of 9
and a drop of 9 give us 9? If the outline looks incomplete, what
would we see one square beyond the right edge?

```python challenge
pixels = [
    [0, 0, 9, 0, 0],
    [0, 9, 9, 9, 0],
    [9, 9, 9, 9, 9],
    [0, 9, 9, 9, 0],
    [0, 0, 9, 0, 0],
]
# For each row, the difference between each square and the one to its left.
# Draw the absolute values: what do the non-zero squares outline?
```

So far a matrix has held a picture. On the next page,
[What a matrix does to a picture](tutorial:what-a-matrix-does-to-a-picture),
a 2×2 matrix tells us where to move each point of the F.

## Where to read more

Grant Sanderson (3Blue1Brown) (2016). *Essence of Linear Algebra, Chapter
1: Vectors, What Even Are They?*
<https://www.youtube.com/watch?v=fNk_zzaMoSs>. This introduces the
geometry behind the transformations on the next page.

Downey, A. B. (2015). *Think Python: How to Think Like a Computer
Scientist* (2nd ed.). Green Tea Press.
<https://greenteapress.com/wp/think-python-2e/>. Chapter 10 on lists is
the Python half of what a matrix is built from here.

Python Software Foundation. *5. Data Structures — Nested List
Comprehensions.* <https://docs.python.org/3/tutorial/datastructures.html>.
The pattern behind every nested loop on this page, as its own topic.

Sam Levey (2024). *The Matrix Transpose: Visual Intuition.*
<https://www.youtube.com/watch?v=wjYpzkQoyD8>. This video follows the
entries of a matrix as its rows become columns.
