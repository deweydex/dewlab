---
title: "Inverse matrices: undoing a transformation"
year: "2026-2027"
version: 2026.12.17.1
worlds:
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  measuring-the-f:
    touches: [CMPS-LO4]
  one-number-from-four:
    touches: [CMPS-LO4]
  when-the-f-collapses:
    touches: [CMPS-LO4]
  undoing-a-transformation:
    covers: [CMPS-LO4]
  which-ones-can-be-undone:
    covers: [CMPS-LO4]
---

# Inverse matrices: undoing a transformation

A quarter turn anticlockwise has left the F on its side. A turn in
the other direction should bring it back. What if we'd flattened it
onto a line instead?

Let's start with the turn. The starting value of `back` leaves every
point where it is. Can you change it so the comparison prints `True`?

```python exec
id: undoing-it-opening
F = [(0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5)]
turn = [[0, -1], [1, 0]]
back = [[1, 0], [0, 1]]      # change this to the matrix that turns it back

turned = transform_all(turn, F)
print(transform_all(back, turned) == F)
```

```hint
A clockwise quarter turn sends “right”, $(1, 0)$, downwards. Where
does it send “up”, $(0, 1)$? Those two destinations give you the
columns of `back`.
```

<details class="dl-answer"><summary>One way to check the turn</summary>

“Right” goes to $(0, -1)$ and “up” goes to $(1, 0)$. Putting those
pairs in columns gives `back = [[0, 1], [-1, 0]]`.

The comparison checks all ten corners. For a check that covers every
point, you could add `print(multiply(back, turn))`. The result is
`[[1, 0], [0, 1]]`, the identity matrix.

</details>

A matrix that undoes another is its *inverse*. There's a problem
with undoing some moves. If two points land in the same place, which
one should the inverse take us back to? The area of the F gives us
a way to spot when that happens.

## Measuring the F

We can count the squares in the F. Once it leans, its sloping edges
make that harder. The *shoelace formula* lets us use the corners
instead.

The function below measures *signed area*. The size of the number
tells us how many square units the shape covers. The sign tells us
which way we went round the outline, positive for anticlockwise and
negative for clockwise.

```python exec
id: measuring-the-f-1
def area(shape):
    """The area inside shape, positive if its corners go round anticlockwise."""
    total = 0
    for i in range(len(shape)):
        x1, y1 = shape[i]
        x2, y2 = shape[(i + 1) % len(shape)]
        total = total + x1 * y2 - x2 * y1
    return total / 2


print("the F:", area(F))
```

The cell prints `the F: 8.0`. We can account for all eight squares
with five in the upright part of the F, two more in the top arm and
one more in the middle arm.

<details class="dl-answer"><summary>How the loop closes the outline</summary>

Each pass takes two neighbouring corners and adds $x_1 y_2 - x_2 y_1$
to the total. After corner 9, `(i + 1) % len(shape)` gives `10 % 10`,
which is 0. That pairs the last corner with the first. The function
then halves the total.

To see what the sign records, try `print(area(F[::-1]))`. The slice
visits the same corners in reverse order.

</details>

The next cell applies five moves, each starting from the original F.
Each line gives the name, the signed area and the factor we multiplied
the original area by. Which moves would you expect to leave the size
of the F unchanged?

```python exec
id: measuring-the-f-2
moves = {
    "stretch": [[2, 0], [0, 1]],
    "shear": [[1, 1], [0, 1]],
    "turn": [[0, -1], [1, 0]],
    "flip": [[1, 0], [0, -1]],
    "mix": [[2, 1], [1, 3]],
}
for name in moves:
    after = area(transform_all(moves[name], F))
    print(name, after, "  times", after / area(F))
```

```predict
On the `flip` line, what signed area will appear before `times`?

- 8
  - Eight squares still fit inside the F. The sign also records the direction around it.
- -8
  - The reflection reverses the order around the outline, so the sign changes.
- 0
  - Zero would mean the outline enclosed no area. A reflection keeps all eight squares.
```

The `flip` line gives `-8.0`. The transformed corners now go round
clockwise. The F still covers eight squares, just as it does after
the turn and the shear.

The stretch doubles the area. The move called `mix` takes us from
8 to 40 square units. Where does that factor of 5 come from?

## One number from four

Let's write the rows of each matrix as `[a, b]` and `[c, d]`. The last
column of the table gives the factor for **signed** area.

One idea is to multiply the two entries on the main diagonal, $a$ and
$d$. Which rows of the table support that idea, and which rule it out?

| Move | $a$ | $b$ | $c$ | $d$ | factor |
|---|---|---|---|---|---|
| stretch | 2 | 0 | 0 | 1 | 2 |
| shear | 1 | 1 | 0 | 1 | 1 |
| turn | 0 | $-1$ | 1 | 0 | 1 |
| flip | 1 | 0 | 0 | $-1$ | $-1$ |
| mix | 2 | 1 | 1 | 3 | 5 |

The diagonal product works for the stretch, shear and flip. In the
other two rows it misses by one, in opposite directions.

- For the turn, $ad = 0$ and we need 1. Here $bc = -1$.
- For the mix, $ad = 6$ and we need 5. Here $bc = 1$.

Subtracting $bc$ from $ad$ works in both cases. For a 2×2 matrix $A$,
this number is called its *determinant*.

$$\det(A) = ad - bc$$

The determinant tells us how the matrix scales signed area for any
shape like the F. A negative sign means the direction around the
outline reverses.

Let's add `det(m)` to the toolkit. For now, `inverse(m)` can keep its
`...`. We'll come back to it once we've tried a matrix with determinant
zero.

```python exec
id: matrix-det-inverse
toolkit: yes
def det(m):
    """The determinant of the 2x2 matrix m: ad - bc."""
    ...


def inverse(m):
    """The matrix that undoes the 2x2 matrix m.

    Raises ValueError if m cannot be undone.
    """
    ...
```

```python toolkit-reference
for: matrix-det-inverse
def det(m):
    """The determinant of the 2x2 matrix m: ad - bc."""
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def inverse(m):
    """The matrix that undoes the 2x2 matrix m.

    Raises ValueError if m cannot be undone.
    """
    d = det(m)
    if d == 0:
        raise ValueError("this matrix has determinant 0, so it cannot be undone")
    return [[m[1][1] / d, -m[0][1] / d], [-m[1][0] / d, m[0][0] / d]]
```

The four examples below check `det` only. When you return here to
write `inverse`, run this cell again before heading back to
[Undoing a transformation](#undoing-a-transformation) to test it.

```inputs
det([[2, 0], [0, 1]])
det([[0, -1], [1, 0]])
det([[2, 1], [1, 3]])
det([[1, 0], [0, -1]])
```

```hint
The first row, `m[0]`, contains $a$ and $b$. You can give them names
with `a, b = m[0]` or use the two positions `m[0][0]` and `m[0][1]`.
Which entries from the second row go with them?
```

```solution
def det(m):
    """The determinant of the 2x2 matrix m: ad - bc."""
    a, b = m[0]
    c, d = m[1]
    return a * d - b * c


def inverse(m):
    """The matrix that undoes the 2x2 matrix m.

    Raises ValueError if m cannot be undone.
    """
    d = det(m)
    if d == 0:
        raise ValueError("this matrix has determinant 0, so it cannot be undone")
    return [[m[1][1] / d, -m[0][1] / d], [-m[1][0] / d, m[0][0] / d]]
---
Unpacking each row gives the four entries names that match the
formula. In `inverse`, the local name `d` holds the whole determinant.
The bottom right entry is still `m[1][1]`.
```

The shear is worth a second look. Each horizontal strip of the F
slides sideways without changing its width. That fits the calculation
$1 \times 1 - 1 \times 0 = 1$.

## When the F collapses

For the next matrix, $2 \times 2 - 4 \times 1 = 0$. What might an F
with zero area look like? The cell prints the first four transformed
corners and draws both outlines.

```python exec
id: when-the-f-collapses-1
singular = [[2, 4], [1, 2]]
collapsed = transform_all(singular, F)
print(collapsed[:4])
print("area:", area(collapsed))
draw_shapes([F, collapsed])
```

The area is `0.0`. In each printed pair, the first number is twice
the second. In `singular`, the second row is half the first, so
every point in the plane lands on the line $y = x/2$.

All ten corners happen to land at different spots on that line.
To see what we've lost, try adding
`print(transform(singular, (2, 0)), transform(singular, (0, 1)))`
to the cell. These are two points outside the list of corners.

Both land at $(4, 2)$. No single return move can send $(4, 2)$ back
to both starting points. A 2×2 matrix with determinant zero is
*singular*. It maps the plane onto a line, or onto a single point
if every entry is zero.

## Undoing a transformation

When the determinant is non-zero, we can build the inverse. We write
it as $A^{-1}$. Applying $A$ and then $A^{-1}$ should leave every
point where it started, so $A^{-1}A = I$.

$$A^{-1} = \frac{1}{\det(A)} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}$$

For a matrix with rows `[a, b]` and `[c, d]`, we swap $a$ and $d$,
change the signs of $b$ and $c$, then divide every entry by the
determinant.

<details class="dl-answer"><summary>Why divide by the determinant?</summary>

Try the swap and the sign changes on `[[2, 1], [1, 3]]`. Before
dividing, we have `[[3, -1], [-1, 2]]`. Multiplying that by the
original matrix gives `[[5, 0], [0, 5]]`. The 5 is the determinant,
so dividing by 5 leaves the identity.

The same cancellation works in general. The top left entry is
$da - bc$ and the top right is $db - bd = 0$. What happens in the
bottom row?

</details>

Now we can finish `inverse(m)` in the toolkit cell under
[One number from four](#one-number-from-four).
If `det(m)` is zero, the function should raise a `ValueError` explaining
why the move can't be undone. Otherwise it should return the inverse.

After running the toolkit cell again, let's check the formula against
the quarter turn we started with.

```python exec
id: undoing-a-transformation-1
print(inverse(turn))
print(multiply(inverse(turn), turn))
print(transform_all(inverse(turn), turned) == F)
```

The first line gives `[[0.0, 1.0], [-1.0, 0.0]]`, the clockwise turn.
Division gives us decimal values here. The second line shows the
identity matrix and the third prints `True` for the F.

The next call tests the other case. We're looking for a `ValueError`
this time.

```python exec
id: undoing-a-transformation-2
inverse(singular)
```

If Python reports a `ZeroDivisionError` instead, where could the
function check the determinant before it divides?

## Which ones can be undone?

You could start with the columns or calculate the determinants. Which
of these five matrices have inverses? The cell prints the determinants
so you can compare your reasoning with the results.

```python exec
id: which-ones-can-be-undone-1
candidates = {
    "M1": [[2, 1], [1, 1]],
    "M2": [[1, 2], [2, 4]],
    "M3": [[3, 0], [0, 0]],
    "M4": [[0, -1], [1, 0]],
    "M5": [[1, 0.5], [2, 1]],
}
for name in candidates:
    print(name, "determinant", det(candidates[name]))
```

```question
id: which-can-be-undone
type: fill-in-the-blank

- M2, `[[1, 2], [2, 4]]`, {cannot|can} be undone: its second column is twice its first.
- M3, `[[3, 0], [0, 0]]`, {cannot|can} be undone: it squashes every point onto the x axis.
- M5, `[[1, 0.5], [2, 1]]`, {cannot|can} be undone: $1 \times 1 - 0.5 \times 2 = 0$.
```

M1 and M4 both have determinant 1. For M2, M3 and M5 the determinant
is zero. In each of those three, one column is a multiple of the
other. That puts “right” and “up” on a single line through the origin,
along with every point we can make from them.

## Your world

What would we need to keep if we wanted to undo a move later?

<div class="dl-world" data-world="starships">

The ship's animation combines a turn, a change of size and a lean in
one matrix. The cell stores the new outline in `away`. Can we recover
the original outline from `away` and `manoeuvre`?

There's room in the cell to try your return move. You can compare
the recovered corners with `ship` or draw the two outlines together.

```python exec
id: undoing-your-world--starships
ship = [(0, 4), (1, 1), (2, -1), (1, -0.5), (-1, -0.5), (-2, -1), (-1, 1)]
manoeuvre = [[0.15, -0.5], [0.5, 0.0]]
away = transform_all(manoeuvre, ship)
```

```hint
Which matrix would take `away` back to its starting position?
`transform_all` can apply it to all seven points. If two coordinates
look close, try comparing them to nine decimal places.
```

```solution
{{include: setup/matrices/transform.py}}
{{include: setup/matrices/multiply.py}}
{{include: setup/matrices/inverse.py}}

ship = [(0, 4), (1, 1), (2, -1), (1, -0.5), (-1, -0.5), (-2, -1), (-1, 1)]
manoeuvre = [[0.15, -0.5], [0.5, 0.0]]
away = transform_all(manoeuvre, ship)

home = transform_all(inverse(manoeuvre), away)
print([(round(x, 9), round(y, 9)) for x, y in home] == ship)
print(det(manoeuvre))
---
The return matrix is `[[0.0, 2.0], [-2.0, 0.6]]`. The solution checks
all seven corners to nine decimal places and prints `True`. With these
particular points the coordinates also agree before rounding.

The second line gives `0.25`. The turn and the lean preserve area.
Halving both dimensions in between leaves a quarter of the original
area, so the return move multiplies area by four.
```

</div>

<div class="dl-world" data-world="space-scenes">

Each step in this orbit takes the planet 30° anticlockwise. For a
rewind button we could use a negative angle or invert the saved
matrix. Will the two methods give the same move?

You can add both calculations to the cell and compare the entries.

```python exec
id: undoing-your-world--space-scenes
import math


def turn_by(degrees):
    """The matrix that turns anticlockwise by this many degrees."""
    angle = math.radians(degrees)
    return [[math.cos(angle), -math.sin(angle)],
            [math.sin(angle), math.cos(angle)]]


step = turn_by(30)
```

```hint
The two entries on the diagonal use the cosine of the angle.
What happens to the sine terms when the angle changes sign?
Rounding each entry to nine decimal places can help with the comparison.
```

```solution
{{include: setup/matrices/inverse.py}}

import math


def turn_by(degrees):
    """The matrix that turns anticlockwise by this many degrees."""
    angle = math.radians(degrees)
    return [[math.cos(angle), -math.sin(angle)],
            [math.sin(angle), math.cos(angle)]]


step = turn_by(30)
backwards = inverse(step)
print([[round(v, 9) for v in row] for row in backwards])
print([[round(v, 9) for v in row] for row in turn_by(-30)])
print(round(det(step), 9))
---
The first two lines agree to nine decimal places. Changing the angle
from 30° to −30° leaves the cosine unchanged and reverses the sign
of the sine.

The last line gives `1.0`. For a turn through any angle $\theta$, the
determinant is $\cos^2\theta + \sin^2\theta = 1$. The inverse formula
leaves the two equal diagonal entries in place and changes the signs
of the other two. That's exactly the turn through $-\theta$.
```

</div>

<div class="dl-world" data-world="pixel-art">

A game draws a shadow of the F by sliding each point sideways by
half its height and setting its new height to zero. Could the game
discard the original outline and rebuild it later from the shadow?

The plot shows the shadow along the ground. To see which corners
land together, you could add `print(shadow)` and compare the entries
with the list `F`.

```python exec
id: undoing-your-world--pixel-art
shadow_of = [[1, 0.5], [0, 0]]
shadow = transform_all(shadow_of, F)
draw_shapes([F, shadow])
print(det(shadow_of))
```

```hint
Follow the corners $(2, 2)$ and $(1, 4)$. Each new horizontal position
is $x + y/2$. How much can you tell about the original height from
that number alone?
```

```solution
{{include: setup/matrices/transform.py}}
{{include: setup/matrices/inverse.py}}

F = [(0, 0), (1, 0), (1, 2), (2, 2), (2, 3), (1, 3), (1, 4), (3, 4), (3, 5), (0, 5)]
shadow_of = [[1, 0.5], [0, 0]]
print(det(shadow_of))
print(transform(shadow_of, (1, 2)), transform(shadow_of, (2, 0)))
---
Both corners in the hint land at $(3, 0)$. The solution tests another
pair of possible starting points, $(1, 2)$ and $(2, 0)$. Only the
first is a corner of this F. Both give the same shadow point, $(2, 0)$.

The shadow keeps only $x + y/2$. We can’t recover
$x$ and $y$ separately from that alone. The determinant is zero, so
the game needs to keep the original outline or enough information to
recreate it.
```

</div>

## Looking back

A reflection gives a negative signed area and a collapse gives zero
for our F. How would you explain why we can undo one and not the other?

For a final challenge, the cell prints three numbers in order,
`det(multiply(A, B))`, `det(A)` and `det(B)`. How could you use the last
two to predict the first?

The starting matrix `B` is a turn. A reflection or a stretch would
give your rule a different test. See if you can explain the pattern
by following the signed area through both moves.

```python challenge
def det(m):
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def multiply(a, b):
    columns = [[row[j] for row in b] for j in range(len(b[0]))]
    return [[sum(x * y for x, y in zip(row, column)) for column in columns] for row in a]


A = [[2, 1], [1, 3]]
B = [[0, -1], [1, 0]]
print(det(multiply(A, B)), det(A), det(B))
```

In [Solving systems](tutorial:solving-systems), we'll work backwards
from a point's final position to find where it started.

## Where to read more

Grant Sanderson (3Blue1Brown) (2016). *Essence of Linear Algebra, Chapter
6: The Determinant.* <https://www.youtube.com/watch?v=Ip3X9LOh2dk>. The
area argument on this page, animated, and taken into three dimensions.

Grant Sanderson (3Blue1Brown) (2016). *Essence of Linear Algebra, Chapter
7: Inverse Matrices, Column Space and Null Space.*
<https://www.youtube.com/watch?v=uQhTuRlWMxw>. How the picture helps
explain why a matrix with determinant zero has no inverse.

Strang, G. (2016). *Introduction to Linear Algebra* (5th ed.).
Wellesley-Cambridge Press. Chapter 5 extends the calculation of
determinants to 3×3 matrices and larger ones.

Looking Glass Universe (2018). *A simple condition for when the matrix
inverse exists.* <https://www.youtube.com/watch?v=ESKcF8XFzLM>. When can a
transformation be undone, and when does it lose something for ever? About
eighteen minutes.
