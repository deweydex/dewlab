---
title: "Matrix multiplication: rows times columns"
year: "2026-2027"
version: 2026.12.17.1
worlds:
  pixel-art: Pictures made of small squares, the way a screen draws them.
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
covers:
  one-move-after-another:
    touches: [CMPS-LO4]
  where-the-rule-comes-from:
    touches: [CMPS-LO4]
  order-matters:
    touches: [CMPS-LO4]
  every-corner-at-once:
    touches: [CMPS-LO4]
  the-matrix-that-does-nothing:
    touches: [CMPS-LO4]
---

# Matrix multiplication: rows times columns

Can one matrix do the work of two? Let's lean the F with a *shear*,
then rotate it a quarter turn anticlockwise. If we can combine the
moves, four numbers will describe what happens to every corner.

The shear adds $y$ to $x$, so the corner $(1, 2)$ moves to $(3, 2)$.
The turn takes $(x, y)$ to $(-y, x)$. Where will that corner land?

```python exec
id: one-move-after-another-1
F = [(0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5)]
shear = [[1, 1], [0, 1]]
turn = [[0, -1], [1, 0]]

leaned = transform_all(shear, F)
leaned_then_turned = transform_all(turn, leaned)
draw_shapes([F, leaned, leaned_then_turned])
```

The plot shows the three outlines together. To follow just that corner,
you can add `print(F[2], leaned[2], leaned_then_turned[2])` to the cell.
The three pairs should read `(1, 2) (3, 2) (-2, 3)`.

If we turn first, the corner goes to $(-2, 1)$. A sketch or a quick
calculation will tell you whether the shear can still take it to
$(-2, 3)$. We'll compare the two orders further down the page.

## One move after another

Two points give us the columns of the combined matrix. The first
column tells us where “right”, $(1, 0)$, ends up. The second tells us
where “up”, $(0, 1)$, ends up. In each nested call below, Python
applies the shear first.

```python exec
id: one-move-after-another-2
right = transform(turn, transform(shear, (1, 0)))
up = transform(turn, transform(shear, (0, 1)))
print("right ends at", right)
print("up ends at", up)
```

```predict
Which pair do you expect on the first line, after `right ends at`?

- (0, 1)
  - With y equal to zero, the shear leaves x alone. The turn takes right to up.
- (1, 1)
  - This is where right lands if we turn first and shear second.
- (-1, 1)
  - This pair belongs to the second line. It tells us where up went.
```

The first line gives us $(0, 1)$ and the second gives us $(-1, 1)$.
How would you arrange those **columns** in a Python list of rows?
Here's a way to check the result against all ten corners of the F.

```python exec
id: one-move-after-another-3
both = [[0, -1], [1, 1]]
print(transform_all(both, F) == leaned_then_turned)
```

The comparison prints `True`. Let's call the shear $S$ and the turn $T$.
Their **matrix product** $TS$ does both moves. For a point $p$ written
as a column, $T(Sp)$ shows why the first move goes on the right.
$S$ acts on $p$, then $T$ acts on the result.

## Where the rule comes from

Where did the $-1$ at the top right of $TS$ come from? The shear sends
“up” to $(1, 1)$, the second column of $S$. To find the new $x$, the
turn uses its first row, $[0, -1]$.

$$0 \times 1 + (-1) \times 1 = -1$$

The second row gives the new $y$, $1 \times 1 + 0 \times 1 = 1$.
That's how one column of $S$ gives us a whole column of $TS$.

Each calculation is a [dot product](tutorial:the-dot-product). We
multiply matching entries and add the results. For $[1, 2, 3]$ and
$[4, 5, 6]$ that gives $1 \times 4 + 2 \times 5 + 3 \times 6 = 32$.

Python's `zip` pairs the entries for us. Let's see what happens if we
leave out the 6.

```python exec
id: the-dot-product-first-1
print(list(zip([1, 2, 3], [4, 5, 6])))
print(list(zip([1, 2, 3], [4, 5])))
```

```predict
What will the second line print, when one list is shorter?

- [(1, 4), (2, 5), (3, None)]
  - Padding the list would keep three pairs. Here, zip only makes complete pairs.
- [(1, 4), (2, 5)]
  - Once the second list runs out, there is nothing to pair with 3.
- An error
  - By default, zip allows lists of different lengths.
```

The second line has just two pairs. That would give us a plausible
total of $1 \times 4 + 2 \times 5 = 14$, quietly leaving out the 3.

Let's give our toolkit a way to catch that mistake. You can try `dot`
on its own before completing `multiply` in the same cell.

- `dot(a, b)` should return the sum of the products for equal lengths.
  If the lengths differ, `raise ValueError("lengths do not match")`
  stops the calculation and tells us why.
- `multiply(a, b)` should return a new matrix. Each row of `a` gives us
  one row of the result, with a dot product for each column of `b`.
  We'll use non-empty rectangular grids throughout.

```python exec
id: matrix-dot-multiply
toolkit: yes
def dot(a, b):
    """The dot product: each pair multiplied, then added up.

    Raises ValueError if a and b are not the same length.
    """
    ...


def multiply(a, b):
    """The matrix product ab: row i of a with column j of b, in every place."""
    ...
```

```python toolkit-reference
for: matrix-dot-multiply
def dot(a, b):
    """The dot product: each pair multiplied, then added up.

    Raises ValueError if a and b are not the same length.
    """
    if len(a) != len(b):
        raise ValueError("lengths do not match")
    return sum(x * y for x, y in zip(a, b))


def multiply(a, b):
    """The matrix product ab: row i of a with column j of b, in every place."""
    columns = transpose(b)
    return [[dot(row, column) for column in columns] for row in a]
```

```inputs
dot([1, 2, 3], [4, 5, 6])
multiply([[0, -1], [1, 0]], [[1, 1], [0, 1]])
multiply([[1, 2], [3, 4]], [[5, 0], [1, -1]])
multiply([[1, 2, 3]], [[1], [0], [2]])
```

```hint
For `dot`, a running total can start at zero. What does each pair from
`zip(a, b)` add to it?

For `multiply`, try one row first. The rows of `transpose(b)` are the
columns you need. Once that first row of answers is complete, where
will you start a fresh one?
```

```solution
def dot(a, b):
    """The dot product: each pair multiplied, then added up.

    Raises ValueError if a and b are not the same length.
    """
    if len(a) != len(b):
        raise ValueError("lengths do not match")
    total = 0
    for x, y in zip(a, b):
        total = total + x * y
    return total


def multiply(a, b):
    """The matrix product ab: row i of a with column j of b, in every place."""
    result = []
    for row in a:
        new_row = []
        for column in transpose(b):
            new_row.append(dot(row, column))
        result.append(new_row)
    return result
---
The inner loop fills one row. The outer loop starts a new list for
each row of `a`, so they stay separate. We could also calculate
`transpose(b)` once before the loops and reuse those columns.
```

```python exec
id: where-the-rule-comes-from-1
print(multiply(turn, shear))
```

With both functions in place, `multiply(turn, shear)` should give
`[[0, -1], [1, 1]]`, the matrix we found by following two points.

In the next example, the first row of `A` is `[1, 2]` and the first
column of `B` is `[5, 1]`. Their dot product gives the top left entry.
What number do you expect directly below it?

```python exec
id: multiplying-two-grids-3
A = [[1, 2], [3, 4]]
B = [[5, 0], [1, -1]]
print(multiply(A, B))
```

![The first row of A and first column of B give the top left entry of AB.
One times five plus two times one gives seven. The rows of AB are 7 and
minus 2, then 19 and minus 4.](row-times-column.svg)

For the 19 we keep the same column and move down a row in `A`.
That gives $3 \times 5 + 4 \times 1 = 19$.

Here's how to read the rule for any entry of $C = AB$. Choose row $i$
of $A$ and column $j$ of $B$. Each has $n$ entries.

$$c_{ij} = \sum_{k=1}^{n} a_{ik} \, b_{kj}$$

The $\sum$ means “add up”. As $k$ goes from 1 to $n$, we move across
the row and down the column together, multiplying each pair.

## Order matters

Let's return to the corner $(1, 2)$. Shearing and then turning took it
to $(-2, 3)$. If we turn first, the shear acts on $(-2, 1)$ instead.

```python exec
id: order-matters-1
print("turn after shear:", multiply(turn, shear))
print("shear after turn:", multiply(shear, turn))
draw_shapes([F, transform_all(multiply(turn, shear), F), transform_all(multiply(shear, turn), F)])
```

```predict
Will the matrices on the two printed lines be equal?

- Yes
  - Swapping two numbers keeps their product the same. Compare the first columns here.
- No
  - The shear uses the height of the point, and the turn can change that height.
```

After the turn, the height is 1. Adding it to $-2$ takes the corner
to $(-1, 1)$. That one corner is enough to show that $TS$ and $ST$
give different results.

Some pairs of moves do give the same result in either order. To look
for one, you could replace `shear` in this cell with a matrix that
doubles both coordinates. What if it doubles only $x$?

## Every corner at once

So far, `transform_all` has worked through a list of points. We can
also give each corner its own column in a matrix, with $x$ above $y$.
This time we're applying just the turn. Look for $(1, 2)$ in the third
column and follow it into the second printout.

```python exec
id: every-corner-at-once-1
corners = [[x for x, y in F], [y for x, y in F]]
print(corners)
moved = multiply(turn, corners)
print(moved)
```

The third column now reads $(-2, 1)$. All ten corners fit in the
$2 \times 10$ result. The two rows come from `turn` and the ten columns
come from `corners`.

In general, an $m \times n$ matrix times an $n \times p$ matrix gives
an $m \times p$ matrix. The two inner numbers must match because a row
on the left and a column on the right need the same number of entries.

One of these calls should raise `ValueError`. Which one? To see what
the first call returns, you can put `print(multiply(turn, flat))` in
its place.

```python exec
id: every-corner-at-once-2
flat = [[1, 2, 3], [4, 5, 6]]
multiply(turn, flat)
multiply(flat, turn)
```

The first product works. A $2 \times 2$ matrix times a $2 \times 3$
matrix gives a $2 \times 3$ result. The original cell doesn't print it.

In the second call, a row of `flat` has three numbers and a column of
`turn` has two. This is the mismatch we wanted `dot` to catch. If both
calls run, it's worth checking what `dot` does with that third number.

## The matrix that does nothing

Suppose we're building up a sequence of moves in a loop. Before the
first move, every point should still be where it started. Where would
that put “right” and “up” in the two columns of our starting matrix?

```python exec
id: the-matrix-that-does-nothing-1
I = [[1, 0], [0, 1]]
print(multiply(I, turn) == turn, multiply(turn, I) == turn)
print(transform_all(I, F) == F)
```

The first `print` checks both orders. The second checks the whole F.
All three comparisons give `True`. This starting matrix is called the
**identity matrix**, written $I$. There's one for every square size,
with ones down the main diagonal and zeros everywhere else.

## Your world

The cell in each world sets up the moves. There's room to add your
calculation and choose how to check it, with a point, a plot or both.

<div class="dl-world" data-world="pixel-art">

We can turn a picture with two reflections. On these axes, `swap`
exchanges $x$ and $y$, and `mirror` changes the sign of $x$.

Which order gives a clockwise quarter turn? You could track the point
$(1, 0)$ or try both products on the F.

```python exec
id: multiply-your-world--pixel-art
swap = [[0, 1], [1, 0]]
mirror = [[-1, 0], [0, 1]]
```

```hint
A clockwise quarter turn takes “right” to “down”. Which column of
each product tells you where “right” went?
```

```solution
{{include: setup/matrices/transform.py}}
{{include: setup/matrices/multiply.py}}

F = [(0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5)]
swap = [[0, 1], [1, 0]]
mirror = [[-1, 0], [0, 1]]
print(multiply(mirror, swap), multiply(swap, mirror))
draw_shapes([F, transform_all(multiply(mirror, swap), F)])
---
The first product, `[[0, -1], [1, 0]]`, swaps and then mirrors.
It sends $(1, 0)$ up, the anticlockwise turn shown in the plot.
Mirroring first gives `[[0, 1], [-1, 0]]` and sends $(1, 0)$ down,
a clockwise turn.

The same swap and mirror can look different on a pixel grid. Row
numbers increase down the screen, while $y$ increases upwards here.
```

</div>

<div class="dl-world" data-world="starships">

As the ship flies away, we'd like its outline to turn 90° anticlockwise,
shrink to half size and then lean. Can we combine all three moves in
one matrix and check it against the three separate moves?

Try tracking the nose at $(0, 4)$ and the corner at $(1, 1)$.
Will the lean affect both?

```python exec
id: multiply-your-world--starships
ship = [(0, 4), (1, 1), (2, -1), (1, -0.5), (-1, -0.5), (-2, -1), (-1, 1)]
turn = [[0, -1], [1, 0]]
shrink = [[0.5, 0], [0, 0.5]]
lean = [[1, 0.3], [0, 1]]
```

```hint
Which matrix goes next to the point? Once you've combined the turn
and the change of size, there's one more move to apply. You can use
`transform_all` to check each stage separately.
```

```solution
{{include: setup/matrices/transform.py}}
{{include: setup/matrices/multiply.py}}

ship = [(0, 4), (1, 1), (2, -1), (1, -0.5), (-1, -0.5), (-2, -1), (-1, 1)]
turn = [[0, -1], [1, 0]]
shrink = [[0.5, 0], [0, 0.5]]
lean = [[1, 0.3], [0, 1]]

all_three = multiply(lean, multiply(shrink, turn))
print(all_three)
one_by_one = transform_all(lean, transform_all(shrink, transform_all(turn, ship)))
print(transform_all(all_three, ship) == one_by_one)
draw_shapes([ship, one_by_one])
---
The product is `[[0.15, -0.5], [0.5, 0.0]]`. The comparison prints
`True` because the two methods agree on all seven points.

After turning and shrinking, the nose is at $(-2, 0)$. The lean adds
$0.3y$ to $x$, so the nose stays put. The other corner reaches
$(-0.5, 0.5)$ before the lean and $(-0.35, 0.5)$ afterwards. If we
checked only the nose, we could leave out the shear and never notice.
```

</div>

<div class="dl-world" data-world="space-scenes">

On this star map, the sky turns 15° anticlockwise about the centre
each hour. After six hours, how far round should a star have moved?

Let's build the six-hour matrix from six copies of `one_hour` and
compare it with a single turn through the angle you expect.

```python exec
id: multiply-your-world--space-scenes
import math


def turn_by(degrees):
    """The matrix that turns anticlockwise by this many degrees."""
    angle = math.radians(degrees)
    return [[math.cos(angle), -math.sin(angle)],
            [math.sin(angle), math.cos(angle)]]


one_hour = turn_by(15)
```

```hint
The identity matrix represents zero hours. Each pass through a loop
can add one more hour. You could print the entries before and after
rounding them to six decimal places.
```

```solution
{{include: setup/matrices/multiply.py}}

import math


def turn_by(degrees):
    """The matrix that turns anticlockwise by this many degrees."""
    angle = math.radians(degrees)
    return [[math.cos(angle), -math.sin(angle)],
            [math.sin(angle), math.cos(angle)]]


one_hour = turn_by(15)
six_hours = [[1, 0], [0, 1]]
for hour in range(6):
    six_hours = multiply(one_hour, six_hours)
print([[round(value, 6) for value in row] for row in six_hours])
---
Six turns of 15° make one turn of 90°. The rounded entries are
`[[0.0, -1.0], [1.0, 0.0]]`. You can compare them with `turn_by(90)`
rounded the same way. Python stores approximations to the sines and
cosines, so a value close to zero can show up in place of zero.

For two turns about the same centre we add the angles. A 15° turn
and a 90° turn give 105° in either order.
```

</div>

## Looking back

If you were explaining the 19 in our diagram to someone else, how
would you show them which numbers to pair?

For a final challenge, imagine applying the same shear twice. Predict
the matrix the cell will print, then use it to work out where $(1, 2)$
lands. Can you find a rule for ten passes, or any number of passes,
without multiplying all the matrices out?

This cell uses a shorter `dot` for matching lengths. Both matrices
here are $2 \times 2$.

```python challenge
def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def multiply(a, b):
    columns = [[row[j] for row in b] for j in range(len(b[0]))]
    return [[dot(row, column) for column in columns] for row in a]


shear = [[1, 1], [0, 1]]
print(multiply(shear, shear))
```

In [Inverse matrices](tutorial:undoing-it) we'll look for a move
that takes the F back to where it started.

## Where to read more

Grant Sanderson (3Blue1Brown) (2016). *Matrix multiplication as
composition: Chapter 4, Essence of linear algebra.*
<https://www.youtube.com/watch?v=XkY2DOUCWMU>. Multiplying two matrices
means doing one move after another, shown with the same shear and turn
as this page. Ten minutes.

Grant Sanderson (3Blue1Brown) (2017). *But What Is a Neural Network? |
Deep Learning, Chapter 1.* <https://www.youtube.com/watch?v=aircAruvnKk>.
In the network shown here, each layer uses a matrix product to
combine its inputs, adds a bias and applies a function to the result.

Strang, G. (2016). *Introduction to Linear Algebra* (5th ed.).
Wellesley-Cambridge Press. The standard textbook, for the proofs behind
why the rule works the way it does.
