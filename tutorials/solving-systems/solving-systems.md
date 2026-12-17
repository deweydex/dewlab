---
title: "Systems of equations: solving them with matrices"
year: "2026-2027"
version: 2026.12.17.1
worlds:
  photos: Photographs, and the filters that change them.
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
covers:
  two-lines-that-cross:
    touches: [CMPS-LO4]
  lines-that-never-meet:
    covers: [CMPS-LO4]
  three-unknowns-row-by-row:
    covers: [CMPS-LO4]
    touches: [MIT-1.12]
  back-substitution:
    covers: [CMPS-LO4]
  elimination-for-any-size:
    covers: [CMPS-LO4]
    touches: [CMPS-LO1]
  checking-your-work:
    covers: [CMPS-LO4]
---

# Systems of equations: solving them with matrices

Where do these two lines cross? The graph gives us an estimate.
Let's see how to get an exact answer, then try changing one equation.
A small change can leave us with no crossing at all.

```python exec
id: solving-systems-opening
import matplotlib.pyplot as plt

xs = [-1, 5]
plt.figure()
plt.plot(xs, [(7 - 2 * x) / 3 for x in xs], label="2x + 3y = 7")
plt.plot(xs, [x - 1 for x in xs], label="x - y = 1")
plt.axhline(0, color="grey", linewidth=0.5)
plt.axvline(0, color="grey", linewidth=0.5)
plt.gca().set_aspect("equal")
plt.legend()
```

Every point on a line makes its equation true. At a crossing, the
same pair of numbers works in both equations. When we look for values
that satisfy several equations at once, we're solving a *system of
equations*.

You could start by reading a point from the graph or by trying values
of $x$ in $y = x - 1$ and checking them against the other line.

## Two lines that cross

Here are the two equations from the graph.

$$\begin{cases} 2x + 3y = 7 \\ x - y = 1 \end{cases}$$

The numbers multiplying $x$ and $y$ are called *coefficients*.
In the first equation they're 2 and 3. In the second they're 1 and
$-1$. Putting each pair in a row gives us a matrix.

$$A = \begin{bmatrix} 2 & 3 \\ 1 & -1 \end{bmatrix}$$

Applying $A$ to $(x, y)$ gives $(2x + 3y, x - y)$. So we're looking
for a starting point that lands at $(7, 1)$. That's a problem we can
tackle with an [inverse matrix](tutorial:undoing-it).

In the shorthand $A\mathbf{x} = \mathbf{b}$, the column $\mathbf{x}$
holds our two unknowns and $\mathbf{b}$ holds the target values 7 and 1.
The cell below uses the inverse to find the coordinates. You can
compare the pair it prints with your estimate from the graph.

```python exec
id: two-lines-that-cross-1
A = [[2, 3], [1, -1]]
print(transform(inverse(A), (7, 1)))
```

```predict
How many starting points does this matrix send to $(7, 1)$?

- One
  - The two lines cross once. The pair Python prints gives the coordinates of that crossing.
- None
  - That would mean no pair satisfies both equations. Try the printed pair in each one.
- Infinitely many
  - Two equations can describe the same line. Here the lines slope in different directions.
```

The cell prints `(2.0, 1.0)`. The first equation gives
$2(2) + 3(1) = 7$ and the second gives $2 - 1 = 1$. The inverse
takes us back to just one starting point.

## Lines that never meet

Let's keep $2x + 3y = 7$ and replace the second equation with
$4x + 6y = 5$. Doubling the left side of the first equation gives
the left side of the second. What would doubling the right side give?

The cell draws the lines, prints the determinant and tries to find an
inverse. We're expecting an error on that last step.

```python exec
id: lines-that-never-meet-1
import matplotlib.pyplot as plt

xs = [-1, 5]
plt.figure()
plt.plot(xs, [(7 - 2 * x) / 3 for x in xs], label="2x + 3y = 7")
plt.plot(xs, [(5 - 4 * x) / 6 for x in xs], label="4x + 6y = 5")
plt.gca().set_aspect("equal")
plt.legend()

B = [[2, 3], [4, 6]]
print(det(B))
print(inverse(B))
```

The lines are parallel. Doubling 7 gives 14, so the second equation
asks for 5 where the first one requires 14. No point can satisfy both.

Python prints `0` for the determinant of `B`, then `inverse(B)` raises
a `ValueError`. Does a zero determinant always mean there's no solution?

In the second `plt.plot` line, you could change `5` to `14` in both
the calculation and the label. Leave `B` as it is. How many lines can
you see now, and what happens to the error?

<details class="dl-answer"><summary>Why the same error can mean two different things</summary>

The second equation is now $4x + 6y = 14$. It's the first equation
doubled, so the two plots lie on top of each other. Both $(2, 1)$ and
$(-1, 3)$ work, as does every other point on the line.

Think of `B` as a move. Its second row is twice its first, so the
second coordinate of every destination is twice the first. We can't
reach $(7, 5)$ at all. We can reach $(7, 14)$ from infinitely many
starting points.

Changing the target leaves the matrix alone. There's still no inverse
to take us back to a **unique** starting point.

</details>

## Three unknowns, row by row

How could we find three numbers that satisfy all three equations below?

$$\begin{cases} x + y + z = 6 \\ 2x - y + z = 3 \\ x + 2y - z = 2 \end{cases}$$

In three dimensions each of these equations describes a plane, a flat
surface. We're looking for the point the three planes share. Our
`inverse` function handles 2×2 matrices. Let's try an approach that
works one equation at a time.

The first row below, `[1, 1, 1, 6]`, records $x + y + z = 6$.
The first three entries are the coefficients of $x$, $y$ and $z$ in
that order. The extra column on the right makes this an *augmented
matrix*. Which row represents $2x - y + z = 3$?

```python exec
id: three-unknowns-row-by-row-1
M = [[1, 1, 1, 6], [2, -1, 1, 3], [1, 2, -1, 2]]
for row in M:
    print(row)
```

The second row begins with 2. Subtracting twice the first equation
from the second clears out $x$. We do the same arithmetic on the right,
so the last entry becomes $3 - 2 \times 6 = -9$. The new equation is
$-3y - z = -9$.

We still have the first equation, so adding it back twice would
recover the original second equation. That's why this *row operation*
keeps exactly the same solutions. We can also swap two rows or
multiply a whole row by a non-zero number.

The next cell has five lines in the wrong order. The aim is to clear
$x$ from rows 2 and 3, then clear $y$ from row 3. Can you arrange the
lines to do that and print the three resulting rows?

On a fresh run, Python stops at `row3` before it has a value. You can
start with that error or trace which names each line needs. Remember
that the first row in Python is `M[0]`.

```python exec
id: three-unknowns-row-by-row-2
row3 = [3 * row3[k] + row2[k] for k in range(4)]
row2 = [M[1][k] - 2 * M[0][k] for k in range(4)]
print(row1, row2, row3, sep="\n")
row3 = [M[2][k] - M[0][k] for k in range(4)]
row1 = M[0]
```

```hint
Two lines assign a value to `row3`. One uses only `M`. What needs
to be ready before the other can run? The `range(4)` in each list
comprehension includes the right-hand side.
```

```solution
row1 = M[0]
row2 = [M[1][k] - 2 * M[0][k] for k in range(4)]
row3 = [M[2][k] - M[0][k] for k in range(4)]
row3 = [3 * row3[k] + row2[k] for k in range(4)]
print(row1, row2, row3, sep="\n")
---
After the two subtractions, the coefficients of $y$ are $-3$ in
row 2 and 1 in row 3. Three times the third row plus the second row cancels
$y$. The assignment `row1 = M[0]` can go anywhere before the print
statement because the calculations use `M` directly.
```

With the lines in order, the output should look like this.

```
[1, 1, 1, 6]
[0, -3, -1, -9]
[0, 0, -7, -21]
```

The first non-zero entry steps to the right as we go down the rows.
This arrangement is called *row echelon form*.

The list comprehensions build new rows. `row1 = M[0]` gives the
original first row another name, but we never edit that row. So `M`
still holds the original equations for us to check later.

## Back substitution

The bottom row now says $-7z = -21$. Once we know $z$, the middle
row, $-3y - z = -9$, has just one unknown left. The top row then
gives us $x$. Working upwards like this is *back substitution*.

You can use the cell to assign values to `z`, `y` and `x` in that
order. To see the answer in the original order, add `print(x, y, z)`.

```python exec
id: back-substitution-1
# z, then y, then x
```

```inputs
z
y
x
```

```hint
Adding $z$ to both sides of the middle equation leaves
$-3y = -9 + z$. Which part needs brackets when you divide by $-3$?
```

```solution
z = -21 / -7
y = (-9 + z) / -3
x = 6 - y - z
print(x, y, z)
---
The output is `1.0 2.0 3.0`. We found $z$ first and printed it last.
The brackets in `(-9 + z) / -3` make sure the whole sum is divided
by $-3$.
```

## Elimination for any size

Clearing the entries below the diagonal and then working back up is
called *Gaussian elimination*. Let's turn the repeated steps into a
loop. We'll use systems with as many equations as unknowns. For
`n` equations, each row has `n` coefficients and one extra value.

Suppose a column starts with 2 and the entry below it is 1. Subtracting
half the first row from the second clears that 1. The 2 we divided by
is called the *pivot*.

In column `col`, the loop needs to do two things.

1. Find a non-zero pivot. If `rows[col][col]` is zero, look below it
   for a row with a non-zero entry in that column. Swap it in. If there's no such row, skip this column.
2. For each lower row `r`, work out the factor
   `rows[r][col] / rows[col][col]`. Subtract that many copies of the
   pivot row from row `r`, including the last entry.

Can you complete `eliminate(M)` so it returns the new rows and leaves
`M` unchanged? The first test uses the equations we've just solved.
The third needs a row swap.

```python exec
id: systems-eliminate
toolkit: yes
def eliminate(M):
    """The augmented matrix M in row echelon form, as a new list of rows.

    M is not changed.
    """
    rows = [list(row) for row in M]
    for col in range(len(rows)):
        # 1. If rows[col][col] is 0, swap in a lower row with a number there.
        # 2. Clear column col in every row below row col.
        ...
    return rows
```

```python toolkit-reference
for: systems-eliminate
def eliminate(M):
    """The augmented matrix M in row echelon form, as a new list of rows.

    M is not changed.
    """
    rows = [list(row) for row in M]
    n = len(rows)
    for col in range(n):
        pivot = col
        while pivot < n and rows[pivot][col] == 0:
            pivot = pivot + 1
        if pivot == n:
            continue
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(col + 1, n):
            factor = rows[r][col] / rows[col][col]
            rows[r] = [a - factor * b for a, b in zip(rows[r], rows[col])]
    return rows
```

```inputs
eliminate([[1, 1, 1, 6], [2, -1, 1, 3], [1, 2, -1, 2]])
eliminate([[2, 3, 7], [1, -1, 1]])
eliminate([[0, 1, 2], [1, 1, 3]])
```

```hint
You could start with a case where the pivot is already in place.
`range(col + 1, len(rows))` visits the rows below it. Pairing a lower
row with the pivot row using `zip` lets you subtract the same multiple
at each position.

For the swap, a `while` loop can search down the column. How will it
stop if every remaining entry is zero?
```

```solution
def eliminate(M):
    """The augmented matrix M in row echelon form, as a new list of rows.

    M is not changed.
    """
    rows = [list(row) for row in M]
    n = len(rows)
    for col in range(n):
        pivot = col
        while pivot < n and rows[pivot][col] == 0:
            pivot = pivot + 1
        if pivot == n:
            continue
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(col + 1, n):
            factor = rows[r][col] / rows[col][col]
            rows[r] = [a - factor * b for a, b in zip(rows[r], rows[col])]
    return rows


print(eliminate([[1, 1, 1, 6], [2, -1, 1, 3], [1, 2, -1, 2]]))
---
Here `pivot` stores the index of the row we're considering. If the
search reaches `n`, there are no rows left to try and `continue` moves
to the next column. Otherwise, the swap puts the chosen row in place.
The list comprehension then subtracts a multiple of that row from
each row below it.
```

The first test ends with `[0.0, 0.0, -2.3333333333333335, -7.0]`
in the worked version. The coefficient of $z$ is approximately $-7/3$.
Multiplying the equation by 3 gives the earlier $-7z = -21$, apart
from rounding.

Before using `solve`, run the cell with your completed `eliminate`
function. If the loop still contains just `...`, it returns an unchanged
copy and the next calculation can give a misleading answer. Comparing
with the worked version leaves your code in place.

<details class="dl-answer"><summary>Why make a copy?</summary>

`rows = [list(row) for row in M]` copies the rows into a new list.
With `rows = M`, swapping or replacing rows would change the original
system too. This is the [aliasing](tutorial:comprehensions-and-grids)
we met when working with grids.

</details>

The next cell defines `back_substitute` and `solve`. The loop starts
at the bottom. In each row, `known` is the sum of the terms we've
already worked out. We subtract it from the right-hand side, then
divide by the diagonal entry to find the next unknown.

```python exec
id: systems-solve
toolkit: yes
def back_substitute(E):
    """The unknowns of a system whose augmented matrix E is in row echelon form."""
    n = len(E)
    values = [0] * n
    for i in range(n - 1, -1, -1):
        if abs(E[i][i]) < 1e-12:
            raise ValueError("this system does not have exactly one solution")
        known = sum(E[i][j] * values[j] for j in range(i + 1, n))
        values[i] = (E[i][n] - known) / E[i][i]
    return values


def solve(M):
    """The solution of the system whose augmented matrix is M."""
    return back_substitute(eliminate(M))
```

The first two calls below revisit the three planes and the two
crossing lines. The last call uses the parallel lines. What do you
expect to see before the last call raises an error?

```python exec
id: elimination-for-any-size-1
print(solve(M))
print(solve([[2, 3, 7], [1, -1, 1]]))
print(solve([[2, 3, 7], [4, 6, 5]]))
```

With the worked functions, the first two lines are `[1.0, 2.0, 3.0]`
and `[2.0, 1.0]`. The last call raises `ValueError`. Try changing the
final 5 to 14. The same message appears, even though we now have
infinitely many solutions.

This solver treats a diagonal entry smaller than $10^{-12}$ in
absolute value as zero. That's a practical limit of this code.
A tiny non-zero entry can also trigger the error. To understand a
particular case, we can look at the equations and the rows returned
by `eliminate`.

## Checking your work

A proposed answer has to work in **every original equation**. In the
empty cell you could use `x, y, z = solve(M)` or try a triple of your
own. What do $x + y + z$, $2x - y + z$ and $x + 2y - z$ give you?
We're looking for 6, 3 and 2, in that order.

```python exec
id: checking-your-work-1
```

```solution
x, y, z = solve(M)
print(x + y + z, 2 * x - y + z, x + 2 * y - z)
---
The output is `6.0 3.0 2.0`. To see why all three checks matter, try
adding 1 to $x$ and subtracting 1 from $y$. The first total stays at
6. What happens to the other two?
```

For a larger system we can still check the result one equation at
a time. When the arithmetic involves decimals, a small rounding
difference may appear in those totals.

## Your world

The starter cell gives you the data. You can add your equations,
solve them and choose a way to check what the numbers mean.

<div class="dl-world" data-world="photos">

A photo filter mixes the red, green and blue values of a pixel.
Each row of `warm` gives the recipe for one new channel.

- Red becomes $1.2r + 0.1g$.
- Green becomes $0.1r + g + 0.1b$.
- Blue becomes $0.1g + 0.8b$.

The filtered pixel is `[192, 144, 84]`. What were the original
values of $r$, $g$ and $b$? For this pixel we're assuming the filter
kept the exact results, without rounding or cutting off values above
255.

```python exec
id: solving-your-world--photos
warm = [[1.2, 0.1, 0.0], [0.1, 1.0, 0.1], [0.0, 0.1, 0.8]]
after = [192, 144, 84]
```

```hint
The first equation is $1.2r + 0.1g = 192$. Where does the zero go
in that row if the columns are red, green and blue? Each row needs
just one value from `after` at the end.
```

```solution
{{include: setup/matrices/solve.py}}

warm = [[1.2, 0.1, 0.0], [0.1, 1.0, 0.1], [0.0, 0.1, 0.8]]
after = [192, 144, 84]
M = [warm[i] + [after[i]] for i in range(3)]
print([round(v) for v in solve(M)])
---
The solution prints `[150, 120, 90]`. Applying the filter again gives
$1.2(150) + 0.1(120) = 192$ for red. The green and blue calculations
give 144 and 84. On another pixel, if the filter stored both 270
and 300 as 255, what information would that lose?
```

</div>

<div class="dl-world" data-world="starships">

In this model, each thruster changes the ship's sideways motion,
forward motion and spin. The three numbers in each tuple give the
changes from one second of firing, in that order. A negative spin
means a turn in the opposite direction.

The target is 4 sideways, 7 forwards and $-0.5$ for spin. How many
seconds should each thruster fire? We can use fractions of a second,
but a negative firing time wouldn't be possible.

```python exec
id: solving-your-world--starships
thrusters = [(2, 0, 1), (0, 3, -1), (1, 1, 0)]
wanted = [4, 7, -0.5]
```

```hint
Each thruster gives us a [column](tutorial:what-a-matrix-does-to-a-picture).
The sideways changes give us the first row, `[2, 0, 1, 4]`. Which
entries from the tuples describe forward motion?
```

```solution
{{include: setup/matrices/solve.py}}

thrusters = [(2, 0, 1), (0, 3, -1), (1, 1, 0)]
wanted = [4, 7, -0.5]
M = [[t[i] for t in thrusters] + [wanted[i]] for i in range(3)]
print([round(v, 6) for v in solve(M)])
---
The output `[1.5, 2.0, 1.0]` gives the firing times in seconds.
The sideways change is $2(1.5) + 1 = 4$ and the forward change is
$3(2) + 1 = 7$. The first two thrusters spin the ship in opposite
directions, giving $1.5 - 2 = -0.5$.
```

</div>

<div class="dl-world" data-world="space-scenes">

Three sightings of a comet are marked on a chart. Let's model this
part of its path with a quadratic curve, $y = ax^2 + bx + c$.
The first sighting, $(1, 3.5)$, gives $a + b + c = 3.5$.

Can you find $a$, $b$ and $c$ and plot the curve with the three
points? The first two sightings have the same height. Where would
you expect the curve to be at $x = 2$, halfway between them?

```python exec
id: solving-your-world--space-scenes
sightings = [(1, 3.5), (3, 3.5), (5, 7.5)]
```

```hint
At $x = 3$, the equation is $9a + 3b + c = 3.5$. Which numbers
belong in the row for $a$, $b$, $c$ and the right-hand side?
For the plot, you can reuse `plt` from the opening cell.
```

```solution
{{include: setup/matrices/solve.py}}
import matplotlib.pyplot as plt

sightings = [(1, 3.5), (3, 3.5), (5, 7.5)]
M = [[x ** 2, x, 1, y] for x, y in sightings]
a, b, c = [round(v, 6) for v in solve(M)]
print(a, b, c)
xs = [i / 10 for i in range(0, 61)]
plt.figure()
plt.plot(xs, [a * x ** 2 + b * x + c for x in xs])
plt.plot([x for x, y in sightings], [y for x, y in sightings], "o")
---
The output is `0.5 -2.0 5.0`, giving $y = 0.5x^2 - 2x + 5$.
At $x = 2$ the curve dips to $y = 3$, below both sightings.

Because the three sightings have different $x$ values, only one
choice of $a$, $b$ and $c$ fits all three. A fourth sighting would
let us test the model against a point we didn't use to build it.
```

</div>

## Looking back

Suppose the coefficient matrix of two lines has determinant zero.
How would you use the right-hand sides to tell whether the lines
are distinct or lie on top of each other?

For a final challenge, let's build a system with ten unknowns and a
solution we know in advance. The starter chooses ten numbers and ten
rows of coefficients at random. You could also choose your own numbers.

How could a dot product give you the right-hand side for each row?
Once you've built the augmented matrix, compare the result of `solve`
with `answer`. Small rounding differences are possible. Random rows
can also give a system without a unique solution. This shorter solver
can then divide by zero.

```python challenge
import random


def eliminate(M):
    rows = [list(row) for row in M]
    n = len(rows)
    for col in range(n):
        pivot = col
        while pivot < n and rows[pivot][col] == 0:
            pivot = pivot + 1
        if pivot == n:
            continue
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(col + 1, n):
            factor = rows[r][col] / rows[col][col]
            rows[r] = [a - factor * b for a, b in zip(rows[r], rows[col])]
    return rows


def solve(M):
    E = eliminate(M)
    n = len(E)
    values = [0] * n
    for i in range(n - 1, -1, -1):
        known = sum(E[i][j] * values[j] for j in range(i + 1, n))
        values[i] = (E[i][n] - known) / E[i][i]
    return values


answer = [random.randint(-5, 5) for i in range(10)]
coefficients = [[random.randint(-9, 9) for j in range(10)] for i in range(10)]
# Find each right-hand side from answer, build M, and solve it.
```

In [Matrices with NumPy](tutorial:matrices-in-numpy) we'll compare
our functions with a Python library that can solve a system in one call.

## Where to read more

Grant Sanderson (3Blue1Brown) (2016). *Essence of Linear Algebra, Chapter 7:
Inverse Matrices, Column Space and Null Space.*
<https://www.youtube.com/watch?v=uQhTuRlWMxw>. A geometric view of
which points a matrix can reach when its determinant is zero.

Kalid Azad (BetterExplained). *Linear Algebra Guide.*
<https://betterexplained.com/articles/linear-algebra-guide/>. A way to
picture what matrix operations do.

Strang, G. (2016). *Introduction to Linear Algebra* (5th ed.).
Wellesley-Cambridge Press. Chapter 2 develops Gaussian elimination
and explains why the row operations work.

Random Noise (2026). *Solving Lights Out Puzzles: Light Chasing vs Linear
Algebra.* <https://www.youtube.com/watch?v=rQtRK-AJOGg>. In the game
Lights Out, pressing a light switches it and its neighbours. This video
solves it two ways, and one of them is a system of equations. About ten
minutes.
