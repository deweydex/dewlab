---
title: "Homogeneous coordinates and the projection matrix — Practice"
practice_for: the-fourth-number
year: "2026-2027"
version: 2026.12.21.1
---

# Homogeneous coordinates and the projection matrix — Practice

When we slide a cube, the corners move together. What happens
to the direction from one corner to another? We'll start with
two columns that differ only in their last entry and see how
much that entry matters.

## Moving by multiplying

The first cell sets up the cube and the functions we'll use,
including `multiply`. Running it prepares the page without
printing anything.

```python exec
id: moving-1
{{include: setup/cube.py}}
```

**1.** The next cell moves the point $(1, 1, 1)$ two units
to the right. We write it as a column with a fourth entry,
$w = 1$. What will the top row of the multiplication give?

For a comparison, try changing just the last `[1]` in the
`print` line to `[0]`. That column now describes a direction.
Which of the four numbers does the move change this time?

```python exec
id: moving-2
def with_ones(points):
    return points + [[1] * len(points[0])]


def translation(dx, dy, dz):
    return [[1, 0, 0, dx],
            [0, 1, 0, dy],
            [0, 0, 1, dz],
            [0, 0, 0, 1]]


def divide_by_w(points):
    xs, ys, zs, ws = points
    return [[x / w for x, w in zip(xs, ws)], [y / w for y, w in zip(ys, ws)]]


print(multiply(translation(2, 0, 0), [[1], [1], [1], [1]]))
```

<details class="dl-answer"><summary>answer</summary>

For the point, Python prints `[[3], [1], [1], [1]]`.
The top row gives $1 + 2 \times 1 = 3$. The $y$ and $z$
coordinates stay at 1, as does $w$.

For the direction it prints `[[1], [1], [1], [0]]`.
This time the top row gives $1 + 2 \times 0 = 1$. The
translation leaves all four entries unchanged.

</details>

**2.** Suppose we move a point by $(1, 2, 3)$ and then by
$(4, 5, 6)$. What single move would take us to the same place?
Would reversing the order change where we finish?

You can check the products by adding the lines in the answer
to the cell that defines `translation`.

<details class="dl-answer"><summary>answer</summary>

Both products give `translation(5, 7, 9)`. The top three
entries of the last column are the sums $1+4$, $2+5$ and
$3+6$. We can swap these two translations because the order
of addition makes no difference.

```python
print(multiply(translation(1, 2, 3), translation(4, 5, 6)))
print(multiply(translation(4, 5, 6), translation(1, 2, 3)))
```

</details>

**3.** Which translation would undo `translation(1, 2, 3)`?
How could you tell from the product that it would bring
**every** point back to its starting position?

<details class="dl-answer"><summary>answer</summary>

Moving back by the same amounts gives `translation(-1, -2, -3)`.
The product is the $4 \times 4$ identity matrix. It has ones
on the diagonal and zeros everywhere else, so multiplying by
it returns the original column.

```python
print(multiply(translation(1, 2, 3), translation(-1, -2, -3)))
```

</details>

## Dividing by w

**4.** Our simple projection keeps the first three entries of
a column and copies its depth $z$ into $w$. Starting with
$(2, 1, 4, 1)$, what will the column contain after that
multiplication? Which two numbers will `divide_by_w` return
for the screen?

For a second point, try $(4, 2, 8, 1)$. Could you tell the
points apart from their screen positions?

<details class="dl-hint"><summary>Two steps to compare</summary>

In the first column the depth is 4, so the two screen
coordinates are $2/4$ and $1/4$. Which number goes under
both fractions for the second point?

</details>

<details class="dl-answer"><summary>answer</summary>

The first line of output is `[[2], [1], [4], [4]]`. The
second is `[[0.5], [0.25]]`. The code below checks the first
point. You can try it in the cell that defines `divide_by_w`.

```python
simple_projection = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 1, 0]]
print(multiply(simple_projection, [[2], [1], [4], [1]]))
print(divide_by_w(multiply(simple_projection, [[2], [1], [4], [1]])))
```

For the second point the column becomes $(4, 2, 8, 8)$.
The ratios $4/8$ and $2/8$ give the same screen position.
The points lie on the same line of sight. The fourth entries
before division still tell us which is nearer.

</details>

## Field of view

**5.** The next cell prints the scale $f$ for a 45° field of
view. The plain divide gives a 90° view here and puts
$(1, 0, 5)$ at $(0.2, 0)$. Before running the cell, would you expect
a narrower view to put the point closer to the centre or
further out?

Once you have the scale, where will the point appear?

```python exec
id: field-of-view-1
def projection(fov_degrees, near, far):
    f = 1 / math.tan(math.radians(fov_degrees) / 2)
    depth_scale = (far + near) / (far - near)
    depth_shift = -2 * far * near / (far - near)
    return [[f, 0, 0, 0],
            [0, f, 0, 0],
            [0, 0, depth_scale, depth_shift],
            [0, 0, 1, 0]]


print(round(1 / math.tan(math.radians(45) / 2), 3))
```

<details class="dl-answer"><summary>answer</summary>

The cell prints `2.414`. That's the scale, so we still need
to multiply it by the original screen coordinate. The new
horizontal position is about $2.414 \times 0.2 = 0.4828$.
The vertical coordinate stays at zero.

The point now appears about 2.4 times as far from the centre.
To check both coordinates, you can add these lines to the
cell above after running the two setup cells at the start.

```python
point = multiply(projection(45, near=1, far=20), [[1], [0], [5], [1]])
print(divide_by_w(point))
```

</details>

**6.** With `near=1` and `far=10`, depth 5.5 is halfway
between the two planes. Does it also land halfway between
$-1$ and $1$ after conversion?

Try finding the converted value for 5.5, or work backwards
to find the depth that gives exactly zero. How do the two
results fit together?

<details class="dl-hint"><summary>Finding the halfway point</summary>

With these limits, `depth_scale` is $11/9$ and `depth_shift`
is $-20/9$. For an original depth $d$, the third entry after
multiplication is $(11d - 20)/9$. The fourth entry is $d$.

For the converted depth we divide the third entry by the
fourth. Which positive $d$ makes the numerator zero?

</details>

<details class="dl-answer"><summary>answer</summary>

At depth 5.5, the third entry is 4.5. Dividing by 5.5 gives
about $0.818$, already close to the far end of the range.

To get zero we need $11d - 20 = 0$, so $d = 20/11$, about
1.818. The first half of the converted range covers less
than one unit of depth beyond the near plane.

This check uses the rounded input `1.818`. The result is
slightly negative, so Python prints `-0.0` when it rounds
to three decimal places. You could try `20 / 11` in its place.

```python
camera = projection(60, near=1, far=10)
for depth in [1.818, 5.5]:
    x, y, z, w = [row[0] for row in multiply(camera, [[0], [0], [depth], [1]])]
    print(depth, "->", round(z / w, 3))
```

</details>

## The shape of a product

**7.** Each corner of `cube4` takes up one column. That's
four rows of eight numbers. The variable `camera` holds a
$4 \times 4$ translation matrix.

The first call puts `camera` on the left. The second swaps
the two matrices. Both use the version of `multiply` from
the first cell.

```python exec
id: product-shape-1
cube4 = with_ones(cube)
camera = translation(0, 0, 5)
first = multiply(camera, cube4)
second = multiply(cube4, camera)
print(len(first), "rows of", len(first[0]))
print(len(second), "rows of", len(second[0]))
```

```predict
What will the second line print?

- An error
  - The inner dimensions differ. Where in the code would Python check them?
- 4 rows of 4
  - How many pairs can zip make from a row of eight numbers and a column of four?
- 4 rows of 8
  - Which matrix supplies the columns in the second call?
```

Now consider the mathematics. Which product is defined? If
Python returned numbers for both, how much of the cube did
the second calculation use?

<details class="dl-hint"><summary>Following one row through the loop</summary>

The function `multiply` pairs each row on the left with each
column on the right. Inside `dot`, the call to `zip` stops as
soon as either list runs out. Try counting the pairs for the
first row of `cube4` and the first column of `camera`.

</details>

<details class="dl-answer"><summary>answer</summary>

The first line is `4 rows of 8`. Each row of the translation
matrix has four entries, matching the four entries in each
corner's column. All eight corners have moved.

The second line is `4 rows of 4`. The product of a
$4 \times 8$ matrix and a $4 \times 4$ matrix is undefined.
Each row on the left has eight entries, but each column on
the right has only four. This page's `dot` uses `zip` without
checking lengths. It drops the last four entries of every
row, ignoring corners 4 to 7.

For a test, we can change just the last corner. Try printing `first` and `second`, then run the cell again
with `cube4[0] = cube4[0][:7] + [10]` just before the two
calls to `multiply`. This keeps the first seven values in
the $x$ row and replaces the last. Which result changes?

The length check in the worked `dot` function in
[Matrix multiplication](tutorial:multiplying-grids) would
raise `ValueError` for the mismatched lists.

</details>
