---
title: "The rotation matrix: turning a cube in 3D — Practice"
practice_for: turning-a-cube
year: "2026-2027"
version: 2026.12.21.1
---

# The rotation matrix: turning a cube in 3D — Practice

Sometimes two turns give the same outline. How could we tell
whether a particular point ended up in the same place? We'll
use the columns of a matrix to follow one point, then put
several points together to draw a house.

## Reading a rotation

**1.** A point starts one unit to the right of the origin,
at $(1, 0, 0)$. After a positive quarter turn about the $y$
axis, will it be on the positive or negative side of $z$?

The first cell prints the whole matrix. To check your prediction,
read the first number in each row, from top to bottom. Together
they give the new position of the point.

The cell also defines the functions for the next few problems.
You can try other angles by changing the last line. The examples
inside the answers can be copied into this cell.

```python exec
id: reading-1
import math


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def transpose(m):
    rows, cols = len(m), len(m[0])
    return [[m[r][c] for r in range(rows)] for c in range(cols)]


def multiply(a, b):
    bt = transpose(b)
    return [[dot(row, col) for col in bt] for row in a]


def rotate_y(angle):
    cos_angle, sin_angle = math.cos(angle), math.sin(angle)
    return [[cos_angle, 0, sin_angle],
            [0, 1, 0],
            [-sin_angle, 0, cos_angle]]


def rotate_x(angle):
    cos_angle, sin_angle = math.cos(angle), math.sin(angle)
    return [[1, 0, 0],
            [0, cos_angle, -sin_angle],
            [0, sin_angle, cos_angle]]


def rounded(matrix):
    return [[round(value, 3) for value in row] for row in matrix]


print(rounded(rotate_y(math.radians(90))))
```

<details class="dl-answer"><summary>answer</summary>

The first column reads `0.0`, `0`, `-1.0`. Our point is now
at $(0, 0, -1)$. The minus sign comes from the last row of
`rotate_y`, where the first entry is `-sin_angle`.

This is a position relative to the cube's centre. If we then
move the centre five units ahead, the point is at depth 4.

</details>

**2.** What will a **half turn** about $y$ do to $(1, 2, 3)$?
Try 180° in the first cell. Which entries of the matrix
determine the signs of the new coordinates?

<details class="dl-answer"><summary>answer</summary>

$$\begin{bmatrix} -1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & -1 \end{bmatrix}$$

The diagonal entries give us $-x$, $y$ and $-z$, so the point
moves to $(-1, 2, -3)$. The height stays the same.

Python prints `-0.0` in the bottom left. A tiny negative value
has rounded to zero. It has the same value as `0.0`.

```python
print(rounded(rotate_y(math.radians(180))))
```

</details>

**3.** Suppose we turn by $-0.7$ radians and then by $0.7$
radians about the same axis. What should the three columns of
`multiply(rotate_y(0.7), rotate_y(-0.7))` look like?

<details class="dl-answer"><summary>answer</summary>

The matrix on the right acts first. The negative turn takes
each point one way and the positive turn brings it back. The
result is the **identity matrix**, up to rounding. It has ones
on the diagonal and zeros everywhere else.

```python
print(rounded(multiply(rotate_y(0.7), rotate_y(-0.7))))
```

</details>

## A third axis

**4.** How could we write `rotate_z(angle)` so that a quarter
turn takes $(1, 0, 0)$ to $(0, 1, 0)$ and leaves the $z$
coordinate alone?

You can add your function to the first cell. A second test
would be to try a point with a non-zero $z$ coordinate. Which
point would you choose?

<details class="dl-hint"><summary>Keeping the depth unchanged</summary>

The bottom row and the last column both need the numbers
`0, 0, 1`. That leaves four places for the 2D rotation matrix.

For the first test, `[[1], [0], [0]]` writes the starting point
as a column for `multiply`. The angle in radians is
`math.radians(90)`.

</details>

<details class="dl-answer"><summary>answer</summary>

```python
def rotate_z(angle):
    cos_angle, sin_angle = math.cos(angle), math.sin(angle)
    return [[cos_angle, -sin_angle, 0],
            [sin_angle, cos_angle, 0],
            [0, 0, 1]]

print(rounded(multiply(rotate_z(math.radians(90)), [[1], [0], [0]])))
```

Python prints `[[0.0], [1.0], [0]]`. The point has moved from
the positive $x$ axis to the positive $y$ axis. If we start at
$(1, 0, 3)$ instead, we get $(0, 1, 3)$. The last row of the
matrix keeps the depth at 3.

</details>

## Order

**5.** Let's follow the centre of the cube's top face,
$(0, 1, 0)$. This time the tilt about $x$ is **positive** 30°
and the spin about $y$ is 45°.

- Spin first, then tilt.
- Tilt first, then spin.

In which order does the point finish to the right of the
centre? You can check by comparing the second columns of the
two matrices. Why the second column for this point?

<details class="dl-answer"><summary>answer</summary>

```python
tilt = rotate_x(math.radians(30))
spin = rotate_y(math.radians(45))
print(rounded(multiply(tilt, spin)))
print(rounded(multiply(spin, tilt)))
```

The starting point has a 1 in the second position and zeros
elsewhere. Multiplying by that column picks out the second
column of the matrix.

In `multiply(tilt, spin)` the spin acts first. The point is
on the spin axis, so it stays put until the tilt moves it
away from the camera. The second column gives approximately
$(0, 0.866, 0.5)$.

In `multiply(spin, tilt)` the tilt acts first. Now the point
is off the axis when the spin begins. It ends up to the
right, at about $(0.354, 0.866, 0.354)$.

</details>

## Shapes

**6.** A rotation matrix has three rows and three columns.
The cube has eight corners, each written as a column of three
coordinates.

The cell below uses `len(turned)` to count the rows and
`len(turned[0])` to find the length of the first row.

```python exec
id: shapes-1
{{include: setup/cube.py}}

turned = multiply(rotate_y(math.radians(30)), cube)
print(len(turned), "rows of", len(turned[0]))
```

```predict
What will the cell print?

- 3 rows of 3
  - The rotation has three columns. Which matrix supplies the columns of points?
- 3 rows of 8
  - Each corner keeps its own column after the turn.
- 8 rows of 3
  - There are eight points. Does the code store one per row or one per column?
```

Once you have the two numbers, what does each tell you about
the turned cube?

<details class="dl-answer"><summary>answer</summary>

The cell prints `3 rows of 8`. The three rows give $x$, $y$
and $z$. Each of the eight columns still represents one corner.
In the product of a $3 \times 3$ matrix and a $3 \times 8$ matrix,
the two inner 3s match and the outer numbers give the shape
of the result.

</details>

## A wireframe of your own

**7.** Let's draw a house. You could sketch it first and
number the corners, or start with the cube from problem 6 and
decide which coordinates to change.

- The walls form a box two units wide and two units deep.
  Both $x$ and $z$ run from $-1$ to $1$. The walls rise from
  $y = -1$ to $y = 0.5$.
- The ridge is the line along the top of the roof. It runs
  from front to back at $x = 0$ and $y = 1.25$.

How many extra points and edges will the roof need? Try
turning the house 30° about $y$ and then moving it seven
units ahead.

Running the cell in problem 6 makes `plt`, `rotate_y`,
`multiply`, `move` and `project` available here.

```python exec
id: wireframe-1
```

<details class="dl-hint"><summary>Joining the roof to the walls</summary>

One way to number the corners is to start with 0 to 3 round
the base and 4 to 7 round the tops of the walls. Each end of
the ridge joins two corners at the same depth.

The function `draw_edges` uses the cube's list of edges. You
could adapt its loop to use your list instead, passing it to a
function such as `draw_shape(points, shape_edges)`.

</details>

<details class="dl-answer"><summary>answer</summary>

The box has eight corners and twelve edges. The roof adds two
points and five edges, four slopes and the ridge itself. That
gives ten columns of coordinates and seventeen pairs to join.

```python
house = [
    [-1, 1, 1, -1, -1, 1, 1, -1, 0, 0],
    [-1, -1, -1, -1, 0.5, 0.5, 0.5, 0.5, 1.25, 1.25],
    [-1, -1, 1, 1, -1, -1, 1, 1, -1, 1],
]
house_edges = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4),
               (0, 4), (1, 5), (2, 6), (3, 7),
               (4, 8), (5, 8), (7, 9), (6, 9), (8, 9)]


def draw_shape(points, shape_edges):
    screen_xs, screen_ys = project(points)
    for start, end in shape_edges:
        plt.plot([screen_xs[start], screen_xs[end]],
                 [screen_ys[start], screen_ys[end]], color="C0")
    plt.gca().set_aspect("equal")


draw_shape(move(multiply(rotate_y(math.radians(30)), house), 0, 0, 7), house_edges)
```

Corners 8 and 9 are the ends of the ridge, at the front and the back.
Each joins the two top corners at its own end.

</details>

## From earlier

**8.** In problem 3 we undid a turn by changing the sign of
the angle. Suppose we have the matrix but don't know the
angle. Could we undo the turn by swapping its rows and columns?

In the first cell, you can set `turn = rotate_y(0.7)` and
try `print(rounded(multiply(transpose(turn), turn)))`.
Which result would show that the two transformations undo
one another?

<details class="dl-answer"><summary>answer</summary>

The product is the identity matrix to the precision shown.
Transposing `rotate_y` swaps the two sine entries, one positive
and one negative. The cosine entries stay on the diagonal.
That's exactly what changing the sign of the angle does.

For a rotation, the transpose is the
[inverse](tutorial:undoing-it). To see why we need to know
what kind of matrix we have, imagine doubling every coordinate.
What would the transpose of that diagonal matrix do?

</details>
