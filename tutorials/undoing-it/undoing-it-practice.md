---
title: "Inverse matrices: undoing a transformation — Practice"
practice_for: undoing-it
year: "2026-2027"
version: 2026.12.17.1
worlds:
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Inverse matrices: undoing a transformation — Practice

Can we undo a move? If we can, how accurately can we recover a
starting point from a measurement? You can explore both questions
with sketches, calculations or the Python cells.

The toolkit includes `det` and `inverse`. It can use your saved
functions or the reference versions.

## Determinants

**1.** One of the two matrices below sends every point onto a single
line. Can you spot which one by looking at its columns? You can check
your choice by working out both determinants or running the cell.

```python exec
id: determinants-1
print(det([[3, 2], [1, 4]]))
print(det([[5, -1], [10, -2]]))
```

<details class="dl-answer"><summary>answer</summary>

In the second matrix the first column, $(5, 10)$, is $-5$ times the
second, $(-1, -2)$. Both point along the same line, in opposite
directions. Every point lands on that line.

The first determinant is $3(4) - 2(1) = 10$.
The second is $5(-2) - (-1)(10) = 0$.

</details>

**2.** A matrix has determinant $-4$. What does the minus sign tell
us about the picture? Could we undo the move?

<details class="dl-answer"><summary>answer</summary>

A clockwise outline becomes anticlockwise and vice versa. The area
grows by a factor of 4. Since the determinant is non-zero, the matrix
has an inverse. It reverses the direction again and divides the area
by 4.

</details>

## Inverses

**3.** Let's find the inverse of the first matrix from problem 1.
The determinant is 10, so you could keep the entries as fractions
and compare your result with the decimals Python prints.

In exact arithmetic, $AA^{-1}$ is the identity matrix. How closely
will Python reproduce it?

```python exec
id: inverses-1
A = [[3, 2], [1, 4]]
print(inverse(A))
print(multiply(A, inverse(A)))
```

```predict
Will the second line print exactly `[[1.0, 0.0], [0.0, 1.0]]`?

- Yes
  - That's the exact mathematical result. Look closely at the first row Python prints.
- No, but very close
  - Python represents some of these fractions approximately, which can affect the product.
```

<details class="dl-answer"><summary>why</summary>

The inverse is

$$A^{-1} = \frac{1}{10}\begin{bmatrix} 4 & -2 \\ -1 & 3 \end{bmatrix}.$$

The first line prints `[[0.4, -0.2], [-0.1, 0.3]]`. In the product,
the top left entry is `1.0000000000000002`. At the top right we get
`-1.1102230246251565e-16`. The `e-16` means “multiply by $10^{-16}$”,
so that entry is very close to zero.

Python stores these fractions as approximations in binary. To test
whether an entry `v` is close enough to zero here, you could use
`import math` and `math.isclose(v, 0, abs_tol=1e-12)`. The last part
allows a difference of up to $10^{-12}$ in this example.

</details>

**4.** A point landed at $(4, 9)$. Where did it start? Here's the
matrix that moved it.

$$A = \begin{bmatrix} 2 & 1 \\ 5 & 3 \end{bmatrix}$$

In $A\mathbf{x} = \mathbf{b}$, the unknown $\mathbf{x}$ is the
starting point and $\mathbf{b}$ is the destination. Can you complete
`solve2(a, b)` so it returns the starting point for any invertible
2×2 matrix `a` and destination `b`?

```python exec
id: undoing-solve2
def solve2(a, b):
    """The point p with transform(a, p) == b, for a 2x2 matrix a."""
    ...


print(solve2([[2, 1], [5, 3]], (4, 9)))
```

```inputs
solve2([[2, 1], [5, 3]], (4, 9))
solve2([[1, 0], [0, 2]], (3, 4))
```

```hint
The function `transform` takes a matrix and a point. If the point you
have is the destination, which matrix takes you back?
```

```solution
def solve2(a, b):
    """The point p with transform(a, p) == b, for a 2x2 matrix a."""
    return transform(inverse(a), b)


print(solve2([[2, 1], [5, 3]], (4, 9)))
---
The solution prints `(3.0, -2.0)`. Applying the original matrix gives
$2(3) + 1(-2) = 4$ and $5(3) + 3(-2) = 9$, so we're back at the
destination. The second test starts from a different destination.
Which of its coordinates should stay the same?
```

## Products and determinants

**5.** Suppose $\det(A) = 5$ and $\det(B) = 3$. What is $\det(AB)$?

For a different pair of matrices, the product has determinant zero.
Must both matrices have determinant zero?

<details class="dl-answer"><summary>answer</summary>

Applying $B$ multiplies the area by 3. Applying $A$ multiplies it by
5 again, so the combined factor is 15.

In general, $\det(AB) = \det(A)\det(B)$. One zero factor is enough.
For example, a turn followed by a collapse still leaves us with zero
area, even though the turn has determinant 1.

</details>

**6.** A measurement of the final $y$ coordinate is off by just
$0.0001$. How much could that change our estimate of where the
point started?

In exact arithmetic, `A` and `B` below both have determinant $0.0001$.
One shrinks the picture evenly. The other's columns point in almost
the same direction. Which would you expect to be more sensitive to
the measurement error?

The first line of output is for `B` and the second for `A`. Each shows
two possible starting points, before and after the change to $y$.

```python exec
id: undoing-ill-conditioned
A = [[0.01, 0], [0, 0.01]]
B = [[1, 1], [1, 1.0001]]
print(transform(inverse(B), (2, 2.0001)), transform(inverse(B), (2, 2.0002)))
print(transform(inverse(A), (0.02, 0.02)), transform(inverse(A), (0.02, 0.0201)))
```

<details class="dl-answer"><summary>why</summary>

- With `B`, we go from about $(1, 1)$ to $(0, 2)$. One coordinate
  falls by about 1 and the other rises by about 1.
- With `A`, we go from $(2, 2)$ to $(2, 2.01)$. Only the second
  coordinate changes, by $0.01$.

The inverse of `A` multiplies both coordinates by 100. That scales up
the measurement and the error together.

With `B`, two quite different starting points can end up very close
together. A small change relative to the measured position can mean
a large change relative to the starting position. We call this
problem *ill-conditioned*. The determinant alone didn't tell us
how sensitive the answer would be.

</details>

## Your world

**7.** There's room below the starter code to test your idea.
Which part of the output would you use to explain your choice?

<div class="dl-world" data-world="starships">

A display uses two different matrices to draw the same ship. In
which view could we recover the original outline from the transformed
points? What would the other view look like?

```python exec
id: undoing-world--starships
ship = [(0, 4), (1, 1), (2, -1), (1, -0.5), (-1, -0.5), (-2, -1), (-1, 1)]
ship_a = [[2, 1], [1, 1]]
ship_b = [[2, 1], [4, 2]]
```

```hint
Compare the two rows of `ship_b`. What does their relationship tell
you about the new coordinates? You can use `draw_shapes` to compare
the outlines.
```

```solution
ship = [(0, 4), (1, 1), (2, -1), (1, -0.5), (-1, -0.5), (-2, -1), (-1, 1)]
ship_a = [[2, 1], [1, 1]]
ship_b = [[2, 1], [4, 2]]
print(det(ship_a), det(ship_b))
draw_shapes([ship, transform_all(ship_a, ship), transform_all(ship_b, ship)])
---
The cell prints `1 0`. Ship A changes shape and keeps its area, so
we can use the inverse to recover the outline.

For ship B, the second row is twice the first. Every new $y$ is twice
the new $x$, so all seven corners lie on the line $y = 2x$. The plot
shows a line segment where we had a ship.
```

</div>

<div class="dl-world" data-world="space-scenes">

A round planet looks oval in a telescope image. The camera makes
everything 1.5 times as wide and 0.8 times as tall. Which matrix
would restore the planet's original shape **and** size?

How could the determinants of the camera matrix and your correction
help you check the result?

```python exec
id: undoing-world--space-scenes
camera = [[1.5, 0], [0, 0.8]]
```

```hint
Imagine a planet 10 units across in both directions. The image is
15 units wide and 8 high. What would bring each measurement back
to 10?
```

```solution
camera = [[1.5, 0], [0, 0.8]]
print(inverse(camera))
print(det(camera), det(inverse(camera)))
---
The correction multiplies widths by $2/3$ and heights by $5/4$.
Its rows are $[2/3, 0]$ and $[0, 5/4]$. The first printout gives
decimal approximations.

The camera multiplies area by $6/5$ and the correction by $5/6$.
Their product is 1. This checks the area, but a picture can have the
right area and still be the wrong shape. Here both dimensions return
to 10 in the example from the hint.
```

</div>

<div class="dl-world" data-world="pixel-art">

A sprite editor has four buttons. One mirrors the picture left to
right, two turn it through different angles and one swaps $x$ and $y$.
Which buttons could also serve as their own Undo button?

You could follow a single pixel through two presses or test what
happens to the whole picture with matrix multiplication.

```python exec
id: undoing-world--pixel-art
moves = {
    "mirror": [[-1, 0], [0, 1]],
    "quarter turn": [[0, -1], [1, 0]],
    "half turn": [[-1, 0], [0, -1]],
    "swap": [[0, 1], [1, 0]],
}
```

```hint
One pixel might stay put by chance. Which matrix would tell you
that **every** pixel returns to its starting point after two presses?
```

```solution
moves = {
    "mirror": [[-1, 0], [0, 1]],
    "quarter turn": [[0, -1], [1, 0]],
    "half turn": [[-1, 0], [0, -1]],
    "swap": [[0, 1], [1, 0]],
}
for name in moves:
    print(name, multiply(moves[name], moves[name]) == [[1, 0], [0, 1]])
---
The mirror, half turn and swap all give `True`. The mirror changes
the sign of $x$ twice. Two half turns make a full turn, and swapping
twice puts both coordinates back where they started.

The quarter turn gives `False`. Two presses make a half turn, so a
pixel at $(1, 0)$ ends up at $(-1, 0)$.
```

</div>

## From earlier

**8.** Both $A$ and $B$ have inverses. The product $AB$ applies $B$
first, then $A$. Which product takes us back, $A^{-1}B^{-1}$ or
$B^{-1}A^{-1}$?

<details class="dl-answer"><summary>answer</summary>

We undo the last move first. To apply $A^{-1}$ first we put it on
the right, so $(AB)^{-1} = B^{-1}A^{-1}$.

You can check by multiplying. In $B^{-1}A^{-1}AB$, the middle pair
gives the identity. That leaves $B^{-1}B$, also the identity.

</details>

**9.** The anticlockwise quarter turn from the lesson was
`turn = [[0, -1], [1, 0]]`. Without using the inverse formula, where
would the reverse turn send “right” and “up”? What does that tell
us about the columns of `inverse(turn)`?

<details class="dl-answer"><summary>answer</summary>

A clockwise quarter turn sends $(1, 0)$ to $(0, -1)$ and $(0, 1)$
to $(1, 0)$. Those are the two columns, so the rows are `[0, 1]`
and `[-1, 0]`.

</details>

**10.** The worked version of `inverse([[2, 4], [1, 2]])` raises a
`ValueError`. Without the `if d == 0` check, where would Python
stop, and what would the error message tell us?

<details class="dl-answer"><summary>answer</summary>

Here `d` holds the determinant, which is zero. The first division,
`m[1][1] / d`, would raise `ZeroDivisionError`. That tells us which
operation failed. The earlier `ValueError` explains why this matrix
has no inverse, so we know what to look for in the matrix itself.

</details>
