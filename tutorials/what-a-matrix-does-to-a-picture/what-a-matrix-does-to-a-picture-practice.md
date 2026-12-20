---
title: "Matrix transformations: what a matrix does to a picture — Practice"
practice_for: what-a-matrix-does-to-a-picture
year: "2026-2027"
version: 2026.12.17.1
worlds:
  pixel-art: Pictures made of small squares, the way a screen draws them.
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
---

# Matrix transformations: what a matrix does to a picture — Practice

How much of a picture can we predict from just one column of
a matrix? We’ll try a few moves on the letter F, then design
one of our own.

The toolkit brings in `transform`, `transform_all` and `draw_shapes`.
This first cell sets up `F` for the rest of the page. We can
change `m` here whenever we want to check a prediction.

```python exec
id: reading-1
F = [(0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5)]
m = [[3, 0], [0, 3]]
draw_shapes([F, transform_all(m, F)])
```

## Reading the columns

**1.** The first matrix is $\begin{bmatrix}3 & 0 \\ 0 & 3\end{bmatrix}$.
Where do $(1, 0)$ and $(0, 1)$ go? If we traced the new F on
squared paper, how would its width, height and area compare
with the original?

<details class="dl-answer"><summary>answer</summary>

The columns give us $(1, 0) \to (3, 0)$ and $(0, 1) \to (0, 3)$.
The F is three times as wide and three times as tall. This is
*uniform scaling*, a change by the same factor in every direction.

Each unit square now covers a 3×3 square, so the area is nine
times as large.

</details>

**2.** Suppose we replace `m` with `[[-1, 0], [0, 1]]`.
Which of our two steps, right or up, changes direction?
Where will the arms of the F point?

<details class="dl-answer"><summary>answer</summary>

A step right becomes a step left, $(1, 0) \to (-1, 0)$.
A step up stays the same. Each point $(x, y)$ goes to $(-x, y)$,
so we see a reflection across the vertical axis. The arms point left.

</details>

**3.** A half turn about $(0, 0)$ would also leave the arms pointing
left. Which matrix would do that, and how could we tell the two
pictures apart?

<details class="dl-hint"><summary>Following two steps</summary>

If we turn through 180°, where does a step to the right end up?
We can use that pair as the first column. Following a step up
through the same turn gives us the second column.

</details>

<details class="dl-answer"><summary>answer</summary>

The half turn sends $(1, 0)$ to $(-1, 0)$ and $(0, 1)$ to $(0, -1)$.
That gives us $\begin{bmatrix}-1 & 0 \\ 0 & -1\end{bmatrix}$.

The origin stays fixed. The corner $(0, 5)$ ends up at $(0, -5)$.
In the reflection it stayed at $(0, 5)$, so that one corner
distinguishes the two moves.

</details>

**4.** How could we change each matrix to give us the move
described below? They all start as the identity, so the two
outlines overlap at first.

- `twice_as_tall` doubles $y$ and leaves $x$ alone.
- `lean_left` keeps each point at its original height and moves
  it left by half that height.
- `half_turn` turns the F through 180° about the origin.
- `swap_x_and_y` sends $(x, y)$ to $(y, x)$.

We can start with any of the four. The last line draws the
result for `lean_left`. Replacing that name lets us see each
of the other moves.

```python exec
id: matrix-four-moves
twice_as_tall = [[1, 0], [0, 1]]
lean_left = [[1, 0], [0, 1]]
half_turn = [[1, 0], [0, 1]]
swap_x_and_y = [[1, 0], [0, 1]]

draw_shapes([F, transform_all(lean_left, F)])
```

```inputs
transform(twice_as_tall, (1, 1))
transform(lean_left, (0, 2))
transform(half_turn, (1, 2))
transform(swap_x_and_y, (1, 2))
```

```hint
For the lean, the bottom edge stays put. That gives us the
first column. A point two units up should move one unit left.
How far left should a point one unit up move?
```

```solution
twice_as_tall = [[1, 0], [0, 2]]
lean_left = [[1, -0.5], [0, 1]]
half_turn = [[-1, 0], [0, -1]]
swap_x_and_y = [[0, 1], [1, 0]]

draw_shapes([F, transform_all(lean_left, F)])
---
For `lean_left` the point $(0, 2)$ goes to $(-1, 2)$.
The entry `-0.5` controls the amount of lean. What happens
if we change it to `-1`, then to `0.5`?

Swapping $x$ and $y$ reflects the F across $y = x$.
The point $(1, 1)$ stays put. A point such as $(1, 2)$
makes the swap easier to see.
```

## Matrix and picture

**5.** The matrix $\begin{bmatrix}1 & 0 \\ 0.5 & 1\end{bmatrix}$
puts the extra half in the second row. Which edge of the F
stays fixed? We can check by trying `m = [[1, 0], [0.5, 1]]`
in the first cell.

<details class="dl-answer"><summary>answer</summary>

The rule is $(x, y) \to (x, y + 0.5x)$. Along the left edge
$x$ is zero, so every point there stays put. At the other
end of the top arm, $(3, 5)$ rises to $(3, 6.5)$. This shear
tilts the arms upwards.

</details>

**6.** How could we make all ten corners land on the origin?
Would we be able to tell from the result that we started with an F?

<details class="dl-answer"><summary>answer</summary>

With the *zero matrix* $\begin{bmatrix}0 & 0 \\ 0 & 0\end{bmatrix}$
both coordinates always come out as zero. The new outline is
a single dot. A square or a triangle would give us the same dot.
The list still has ten entries for the F, but we’ve lost the
original positions.

</details>

**7.** Two matrices both send $(1, 0)$ to $(2, 0)$. Could they
give us different pictures? One way to settle this is to
design a pair and find a corner where they disagree.

<details class="dl-answer"><summary>answer</summary>

We know only the first column. For example, both

$$\begin{bmatrix}2 & 0 \\ 0 & 1\end{bmatrix}
\qquad \text{and} \qquad
\begin{bmatrix}2 & 5 \\ 0 & 3\end{bmatrix}$$

send $(1, 0)$ to $(2, 0)$. The first leaves $(0, 5)$ in place.
The second sends it to $(25, 15)$. Knowing where $(0, 1)$
lands would tell us the second column too.

</details>

**8.** Could a 2×2 matrix move every corner of the F two units
right without changing its size or shape? The first corner
gives us a way to test any proposal.

<details class="dl-answer"><summary>answer</summary>

The first corner would need to go from $(0, 0)$ to $(2, 0)$.
Yet every 2×2 matrix we give `transform` sends it to

$$(a \times 0 + b \times 0,\; c \times 0 + d \times 0) = (0, 0).$$

Moving every point by the same amount in the same direction is
a *translation*. We could add 2 to each $x$ directly. Later,
in [Computer Graphics](tutorial:the-fourth-number), we’ll use
a fourth coordinate to include translations in a matrix when
we work in three dimensions.

</details>

## Your world

**9.** Let’s choose one point to follow as we change a picture.
Its new position can help us check the matrix we design.

<div class="dl-world" data-world="pixel-art">

How could we give the F a slant, as in *italic* lettering?
The bottom edge should stay put and the top should shift
one unit to the right, with every point keeping its height.
What should happen halfway up?

```python exec
id: matrix-world--pixel-art
italic = [[1, 0], [0, 1]]
draw_shapes([F, transform_all(italic, F)])
```

```inputs
transform(italic, (0, 5))
transform(italic, (3, 0))
```

```hint
The top is five units above the bottom. If the sideways shift
grows evenly from zero to one, how much of that shift do we
get for each unit we go up?
```

```solution
italic = [[1, 0.2], [0, 1]]
draw_shapes([F, transform_all(italic, F)])
---
This shear adds a fifth of the height to $x$. At height 5
the shift is one unit, and at height 2.5 it’s half a unit.
The second test point, $(3, 0)$, lies on the horizontal axis
so it stays in place, even though it isn’t a corner of the F.
```

</div>

<div class="dl-world" data-world="starships">

A ship flying away from us looks smaller as it goes. Let’s draw
three outlines on the same axes, one at the original size, one
at half the width and height, and one at a quarter of both.
Where should the nose at $(0, 4)$ end up in each?

The starter gives us the outline. We can add our matrices below
it and use `draw_shapes` with a list containing `ship` and both
results from `transform_all`.

```python exec
id: matrix-world--starships
ship = [(0, 4), (1, 1), (2, -1), (1, -0.5), (-1, -0.5), (-2, -1), (-1, 1)]
```

```hint
For a uniform scaling, a step right stays horizontal and a step
up stays vertical. If both steps now have length 0.5, which
two columns will give us the half-size ship?
```

```solution
ship = [(0, 4), (1, 1), (2, -1), (1, -0.5), (-1, -0.5), (-2, -1), (-1, 1)]
half = [[0.5, 0], [0, 0.5]]
quarter = [[0.25, 0], [0, 0.25]]
draw_shapes([ship, transform_all(half, ship), transform_all(quarter, ship)])
---
The nose goes to $(0, 2)$ and $(0, 1)$. Both copies shrink
towards the origin, so the outlines fit inside one another.
We chose the sizes here. In [Perspective projection](tutorial:a-point-on-the-screen)
we’ll work out how large an object appears from its depth.
```

</div>

<div class="dl-world" data-world="space-scenes">

Imagine turning a printed star map through half a turn on
the table. The points below sketch Orion, with the middle
star of the belt at the origin. How could we make
`upside_down` turn the map that way?

Reflecting the map across the horizontal axis would also put
Betelgeuse, the first star at $(-3, 5)$, below the belt.
Which side of the vertical axis should it be on after a turn?

```python exec
id: matrix-world--space-scenes
# Betelgeuse, Bellatrix, Mintaka, Alnilam, Alnitak, Saiph, Rigel
orion = [(-3, 5), (3, 4.5), (1, 0.5), (0, 0), (-1, -0.5), (-2.5, -5), (3, -5.5)]
upside_down = [[1, 0], [0, 1]]
draw_shapes([orion, transform_all(upside_down, orion)], closed=False)
```

```inputs
transform(upside_down, (1, 2))
```

```hint
After a half turn, a step to the right points left. What happens
to a step up? Those two directions give us the columns.
```

```solution
orion = [(-3, 5), (3, 4.5), (1, 0.5), (0, 0), (-1, -0.5), (-2.5, -5), (3, -5.5)]
upside_down = [[-1, 0], [0, -1]]
draw_shapes([orion, transform_all(upside_down, orion)], closed=False)
---
The half turn changes both signs, so the matrix is
$\begin{bmatrix}-1 & 0 \\ 0 & -1\end{bmatrix}$. Betelgeuse
moves to $(3, -5)$, on the right. Reflecting across the
horizontal axis would send it to $(-3, -5)$, still on the
left. The star at the origin stays in place either way.
```

</div>

## From earlier

**10.** In [the grid lesson](tutorial:grid-of-numbers), `scale`
multiplied every entry of a matrix by the same number. Suppose
we use `m = scale(3, [[1, 0], [0, 1]])` in the first cell.
Which of our earlier pictures will we see again?

We could also try `draw_shapes([F, scale(3, F)])`. Would
scaling the coordinates directly give us the same outline?

<details class="dl-answer"><summary>answer</summary>

Scaling the identity gives us `[[3, 0], [0, 3]]`, the matrix
in problem 1. Applying it to $(x, y)$ gives $(3x, 3y)$.

Scaling `F` directly gives the same coordinates. Python stores
the new points as lists, such as `[3, 6]`, while `transform`
returns pairs like `(3, 6)`. The drawing function can use either.

</details>

**11.** In `transform_all`, the comprehension
`[transform(m, point) for point in shape]` builds a list.
How could we write it as a loop with `append`, keeping the
corners in the same order?

<details class="dl-answer"><summary>answer</summary>

```python
def transform_all(m, shape):
    result = []
    for point in shape:
        result.append(transform(m, point))
    return result
```

Each trip through the loop adds one transformed point to the end
of `result`. The order matters because `draw_shapes` joins each
point to the next.

</details>

**12.** Our function returns a new point. If `point` is `(1, 2)`,
what would happen if we tried `point[0] = 3` instead? Why is it
useful to keep the original point?

<details class="dl-answer"><summary>answer</summary>

`(1, 2)` is a *tuple*, an ordered collection whose entries
we can’t replace. Python raises a `TypeError` when we try
that assignment. By returning a new pair, we keep the
original corners available to draw both outlines on the
same axes.

</details>
