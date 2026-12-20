---
title: "NumPy: everything you built, in one line each"
year: "2026-2027"
version: 2026.12.19.1
worlds:
  photos: Photographs, and the filters that change them.
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
covers:
  one-line-each:
    covers: [CMPS-LO4]
    touches: [CMPS-LO1, CMPS-LO8]
  two-kinds-of-times:
    touches: [CMPS-LO4]
  how-much-faster:
    covers: [CMPS-LO5]
  solving-in-one-line:
    covers: [CMPS-LO4]
  many-steps-at-once:
    touches: [CMPS-LO4]
---

# NumPy: everything you built, in one line each

Two lines of Python can look almost identical and give different answers.
Both `A * B` and `A @ B` multiply numbers. Which one does the same job
as the loops in `multiply`?

With *NumPy*, a Python library for working with arrays, we can try both.
Let's check the answers on a small grid before we time the calculation
on a larger one.

The matrix functions from earlier pages are available here. If you're
still working on one, you can choose **Reference** above the first cell
to try the working version, then switch back to **My code**.

## One line each

Here each *array* has two dimensions, rows and columns. We can make
one from a list of lists with `np.array`. The first line lets us use
the short name `np` for NumPy.

```python exec
id: one-line-each-1
import numpy as np

A = np.array([[2, 3], [1, -1]])
B = np.array([[5, 0], [1, -1]])
print(A)
print(A.shape)
print(A.tolist())
```

NumPy displays `A` without commas. The next line gives its shape,
`(2, 2)` for two rows and two columns. In the last line, `A.tolist()`
gives us the same numbers back as a list of lists.

Let's use lower-case `a` and `b` for lists and capitals for arrays.
That distinction matters even for addition. With lists, `a + b` joins
the two lists. With these arrays, `A + B` adds matching entries.

| Matrix toolkit | NumPy |
|---|---|
| `add(a, b)` | `A + B` |
| `scale(3, a)` | `3 * A` |
| `transpose(a)` | `A.T` |
| `multiply(a, b)` | `A @ B` |
| `det(a)` | `np.linalg.det(A)` |
| `inverse(a)` | `np.linalg.inv(A)` |

The toolkit's `det` and `inverse` work on 2×2 matrices. NumPy also
handles larger square matrices.

For grids of the same shape, `np.allclose` compares matching numbers.
A small difference from rounding can still give `True`. We can use
this check even when one answer is a list and the other is an array.

```python exec
id: one-line-each-2
a, b = A.tolist(), B.tolist()
print(np.allclose(add(a, b), A + B))
print(np.allclose(multiply(a, b), A @ B))
print(det(a), np.linalg.det(A))
```

The first two lines should both say `True`. The last line shows the
two determinants side by side. The exact value is $2(-1) - 3(1) = -5$.
NumPy works with floating-point numbers, so you might see a small
rounding difference in the last few digits.

Which of `scale`, `transpose` or `inverse` would you like to check first?
One way in is to copy the addition check and replace both expressions
inside `np.allclose`. The table gives the pairs for all three checks.

```python exec
id: one-line-each-3
a = A.tolist()
```

```solution
{{include: setup/matrices/grid.py}}
{{include: setup/matrices/inverse.py}}
import numpy as np

A = np.array([[2, 3], [1, -1]])
a = A.tolist()
print(np.allclose(scale(3, a), 3 * A))
print(np.allclose(transpose(a), A.T))
print(np.allclose(inverse(a), np.linalg.inv(A)))
---
Each `True` tells us the two methods agree on this example. For a
different test, you could give `A` two identical rows. The first
two operations still work. Can you explain why the inverse fails?
```

## Two kinds of times

```predict
A prediction for the next cell, after these checks. What will
`A * B` print when we compare the two products?

- The same as `A @ B`
  - Both symbols can stand for multiplication. Compare the top left entries.
- Each number in A times the number in the same place in B
  - This would work like `A + B`, pairing entries in the same position.
- An error
  - The type of `A` matters here. Multiplying two Python lists would give an error.
```

```python exec
id: two-kinds-of-times-1
import numpy as np

A = np.array([[2, 3], [1, -1]])
B = np.array([[5, 0], [1, -1]])
print(A * B)
print(A @ B)
```

The first grid starts with `[10, 0]`. In `A * B` we multiply entries
in the same position, so the top left entry is $2 \times 5 = 10$.

The second starts with `[13, -3]`. For `A @ B` we use the
[first row and the first column](tutorial:multiplying-grids)
to get $2 \times 5 + 3 \times 1 = 13$. That's the calculation in `multiply`.

For a sharper contrast, try replacing the line that sets `B` with
`B = np.identity(2)`. This gives a grid with ones on the diagonal and
zeros elsewhere. Before running it, decide which product will keep the
`3` in the top right of `A`. How does the other product change?

## How much faster?

Now we can time two ways of finding the same product. The cell makes
one 200×200 grid of random numbers, then squares it using `multiply`
and again using `@`. Both inputs are ready before the timers start.

In `multiply`, each of the 200 × 200 entries takes 200 multiplications.
That's 8 million multiplications altogether. How much time do the
Python loops take compared with NumPy?

```predict
This cell shows the two products. In the timing test that follows,
how much faster do you expect `@` to be than `multiply`?

- About the same
  - Both methods have to find the same product.
- About 10 times
  - Moving the loops out of Python could save time on each entry.
- Much more than 10 times
  - Even a small saving on each multiplication could add up over a large grid.
```

```python exec
id: how-much-faster-1
import random
import time

import numpy as np

big = [[random.random() for j in range(200)] for i in range(200)]
big_array = np.array(big)

start = time.perf_counter()
yours = multiply(big, big)
your_time = time.perf_counter() - start

start = time.perf_counter()
numpys = big_array @ big_array
numpy_time = time.perf_counter() - start

print("yours:", round(your_time, 3), "seconds")
print("NumPy:", round(numpy_time, 5), "seconds")
print("NumPy is", round(your_time / numpy_time), "times faster")
print("Same answer:", np.allclose(yours, numpys))
```

The last line is worth reading first. If you see `Same answer: False`,
the small grid above gives us a way to check both calculations by
hand before comparing speeds.

The first two lines give times in seconds. The third divides the time
for `multiply` by the time for `@`. A value of 10 means `@` took about
a tenth as long on that run. NumPy can work through the numbers using
compiled routines, so Python doesn't have to handle each pair in turn.

A few runs give a sense of how much the timings vary. For a shorter
test, try changing both limits from `200` to `100`. There are now a quarter as
many entries and half as many multiplications per entry. Does the time
for `multiply` fall to an eighth as well?

## Solving in one line

We can test a solver by starting with a solution we know. Each row
of `C` gives the coefficients of one equation. Multiplying `C` by
`chosen` gives the five right-hand sides, `b`.

The first equation gives $2(1) + 1(-2) + 0(3) + 3(0) + 1(4) = 4$.
That's the first number we expect to see. Then `np.linalg.solve(C, b)`
takes just `C` and `b`. Can it recover all five values in `chosen`?

```python exec
id: solving-in-one-line-1
import numpy as np

C = np.array([
    [2, 1, 0, 3, 1],
    [1, 3, 2, 0, 1],
    [0, 2, 4, 1, 3],
    [3, 0, 1, 2, 2],
    [1, 1, 3, 1, 4],
])
chosen = np.array([1, -2, 3, 0, 4])
b = C @ chosen
print(b)
print(np.round(np.linalg.solve(C, b), 6))
```

The first line gives `[ 4  5 20 14 24]`. The second
shows the solution rounded to six decimal places. A value printed as
`0.` or `-0.` can stand for a number very close to zero.

Let's see how the toolkit's `solve` compares. It takes one augmented
matrix, with the right-hand side of each equation added to the end of
its row. The cell below can use `C` and `b` from the one above.

```python exec
id: solving-in-one-line-2
```

```hint
The first row becomes `[2, 1, 0, 3, 1, 4]`. Which number belongs at
the end of the second row? `zip(C.tolist(), b.tolist())` pairs each
row with its right-hand side, `v`. For lists, `row + [v]` adds one
more entry to the row.
```

```solution
{{include: setup/matrices/solve.py}}
import numpy as np

C = np.array([
    [2, 1, 0, 3, 1],
    [1, 3, 2, 0, 1],
    [0, 2, 4, 1, 3],
    [3, 0, 1, 2, 2],
    [1, 1, 3, 1, 4],
])
chosen = np.array([1, -2, 3, 0, 4])
b = C @ chosen
M = [row + [v] for row, v in zip(C.tolist(), b.tolist())]
print([round(v, 9) for v in solve(M)])
---
The list `[1.0, -2.0, 3.0, 0.0, 4.0]` gives the same five values as
the NumPy answer. Here we rounded to nine decimal places. Python
uses commas between list entries, while NumPy uses spaces here.
```

If two equations are identical in this five-equation system, there
is no longer a unique solution. NumPy raises `LinAlgError` when it
detects a singular matrix. The toolkit raises `ValueError` if a number
it needs to divide by is zero or very close to zero.

## Many steps at once

Suppose a point turns 30° anticlockwise about the origin at each
step. Three steps take it through 90°. The matrix for that move is
`step @ step @ step`, also written `np.linalg.matrix_power(step, 3)`.

How many steps would bring every point back to its starting place?
The second print checks one possibility.

```python exec
id: many-steps-at-once-1
import math

import numpy as np

angle = math.radians(30)
step = np.array([[math.cos(angle), -math.sin(angle)],
                 [math.sin(angle), math.cos(angle)]])
print(np.round(np.linalg.matrix_power(step, 3), 6))
print(np.allclose(np.linalg.matrix_power(step, 12), np.identity(2)))
```

The first grid is the quarter turn, `[[0, -1], [1, 0]]`, rounded to
six decimal places. Twelve steps make a full turn. The second line
prints `True` because the result agrees, to within rounding, with
the identity matrix. That matrix leaves every point where it is.

Would 15 steps take a point to the same place as three? You can
change the `3` in the first print to test that idea. On the next page,
[Markov chains](tutorial:where-chains-lead), we'll use the same
function to see how a weather forecast changes over several days.

## Your world

You can explore how much of a photo we can recover, how long it takes
to rotate the points on a starship or where a planet will be after
1,000 steps.

<div class="dl-world" data-world="photos">

The cell makes a test image. Each pixel has three numbers for red,
green and blue, so `photo.shape` is `(100, 150, 3)`. The original is
on the left. On the right, `photo @ warm.T` applies a warming filter
to every pixel.

The display cuts off colour values above 255. Can we still recover
the original numbers from `warmed`? The largest value in that array
offers a clue.

```python exec
id: numpy-your-world--photos
import matplotlib.pyplot as plt
import numpy as np

height, width = 100, 150
photo = np.zeros((height, width, 3))
photo[:, :, 0] = np.linspace(40, 220, width)
photo[:, :, 1] = 120
photo[:, :, 2] = np.linspace(200, 60, height)[:, np.newaxis]

warm = np.array([[1.2, 0.1, 0.0], [0.1, 1.0, 0.1], [0.0, 0.1, 0.8]])
warmed = photo @ warm.T

plt.figure()
plt.axis("off")
plt.imshow(np.clip(np.hstack([photo, warmed]) / 255, 0, 1))
```

```hint
The filter acts on the right of each row of three numbers. Its
inverse goes on the same side of `warmed`. You can compare the result
with `photo` using `np.allclose` and check the largest filtered value
with `warmed.max()`.
```

```solution
import numpy as np

height, width = 100, 150
photo = np.zeros((height, width, 3))
photo[:, :, 0] = np.linspace(40, 220, width)
photo[:, :, 1] = 120
photo[:, :, 2] = np.linspace(200, 60, height)[:, np.newaxis]

warm = np.array([[1.2, 0.1, 0.0], [0.1, 1.0, 0.1], [0.0, 0.1, 0.8]])
warmed = photo @ warm.T

back = warmed @ np.linalg.inv(warm).T
print(np.allclose(back, photo))
print(warmed.max())
---
The first line prints `True`. The recovered values agree with the
originals within a small tolerance. The largest red value is still
`276.0` in `warmed`. Only the copy passed to `imshow` goes through
`np.clip`, which limits the values to 0 through 1 after division by 255.

Suppose we saved just the clipped image. Two different red values,
260 and 276, would both become 255 on the original scale. The
inverse would have no way to tell which one to put back.
```

</div>

<div class="dl-world" data-world="starships">

Let's use 10,000 random points to stand in for the points on a
starship's hull. Each row of `hull` holds one pair of coordinates.
A quarter turn anticlockwise should take `(1, 0)` to `(0, 1)`.

Can `transform_all` and `@` put all 10,000 points in the same places?
Once you've checked, which method took less time on this run?

```python exec
id: numpy-your-world--starships
import time

import numpy as np

hull = np.random.rand(10000, 2) * 20 - 10
turn = np.array([[0, -1], [1, 0]])
```

```hint
The matrix `turn` acts on a column. For points stored in rows, we
can put its transpose on the right, `hull @ turn.T`. The toolkit takes
lists, so it needs `transform_all(turn.tolist(), hull.tolist())`.
The timing cell above shows how to use `time.perf_counter()`.
```

```solution
{{include: setup/matrices/transform.py}}
import time
import numpy as np

hull = np.random.rand(10000, 2) * 20 - 10
turn = np.array([[0, -1], [1, 0]])

start = time.perf_counter()
yours = transform_all(turn.tolist(), hull.tolist())
your_time = time.perf_counter() - start

start = time.perf_counter()
numpys = hull @ turn.T
numpy_time = time.perf_counter() - start

print(np.allclose(yours, numpys))
print(your_time > numpy_time)
---
The first line checks whether the coordinates agree. The second
prints `True` if the toolkit took longer. It includes the time to
convert both arrays to lists. To time just the two calculations,
you could prepare the lists before starting the clock and compare
the times again.
```

</div>

<div class="dl-world" data-world="space-scenes">

A planet starts at $(1, 0)$ with its star at the origin. Each step
takes it 30° anticlockwise. After 1,000 steps, will it be above or
below the star, to the left or to the right? A sketch might help
before you use `matrix_power` to find the coordinates.

```python exec
id: numpy-your-world--space-scenes
import math

import numpy as np

angle = math.radians(30)
step = np.array([[math.cos(angle), -math.sin(angle)],
                 [math.sin(angle), math.cos(angle)]])
```

```hint
A whole turn takes 12 steps. The remainder `1000 % 12` tells us how
many steps are left. To check the sketch, you can multiply the matrix
for 1,000 steps by `np.array([1, 0])` using `@`.
```

```solution
import math
import numpy as np

angle = math.radians(30)
step = np.array([[math.cos(angle), -math.sin(angle)],
                 [math.sin(angle), math.cos(angle)]])
print(np.round(np.linalg.matrix_power(step, 1000) @ np.array([1, 0]), 6))
---
After 83 whole turns there are four steps left. That's 120° from
the starting position. The rounded coordinates are `[-0.5  0.866025]`.
The negative first number puts the planet to the left of the star
and the positive second number puts it above.
```

</div>

## Looking back

Suppose a program runs quickly but turns a ship the wrong way. Which
single point would you use to check the turn? A point at the origin
stays put whichever way the ship turns.

For a longer investigation, let's compare the timings for square
matrices with 50, 100, 200 and 400 rows. Doubling the number of rows
and columns gives `multiply` eight times as many multiplications.
How closely do the measured times follow that pattern?

For each size, you can make the array once before starting either
timer. That keeps the conversion time out of the comparison. A chart
with size along the bottom and seconds up the side lets us compare
both methods. If one line is hard to see, you could also plot
the times on separate charts.

```python challenge
import random
import time

import numpy as np


def multiply(a, b):
    columns = [[row[j] for row in b] for j in range(len(b[0]))]
    return [[sum(x * y for x, y in zip(row, column)) for column in columns] for row in a]


for n in [50, 100, 200, 400]:
    m = [[random.random() for j in range(n)] for i in range(n)]
    # Time multiply(m, m) and np.array(m) @ np.array(m) here.
```

## Where to read more

NumPy Developers. *NumPy: the absolute basics for beginners.*
<https://numpy.org/doc/stable/user/absolute_beginners.html>. The official
introduction, from making an array to the `@` operator and
`np.linalg`.

Harris, C. R. et al. (2020). Array programming with NumPy. *Nature*,
585, 357–362. <https://doi.org/10.1038/s41586-020-2649-2>. The opening
pages give examples of how scientists use arrays.
