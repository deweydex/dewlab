---
title: "Mixed problems: matrices"
practice_across:
  - grid-of-numbers
  - what-a-matrix-does-to-a-picture
  - multiplying-grids
  - undoing-it
  - solving-systems
  - matrices-in-numpy
  - where-chains-lead
year: "2026-2027"
version: 2026.12.28.1
---

# Mixed problems: matrices

Two pixels look equally bright on screen. Do they hold the same
number? Two sensors almost agree. How much could a tiny difference
in their readings matter?

You can start with a picture, a movement or a set of equations.
Part of each puzzle is choosing a method. A sketch, a calculation
by hand or a few lines of Python can give you a second way to
check your answer.

For Python, run the first cell to import NumPy as `np`. The two blank
cells in **Moves** are yours to use for any problem. You can put
a calculation inside `print(...)` to see the result.

The toolkit above the first cell offers **My code** and **Reference**.
If you’re still working on `transform` or `eliminate`, choose
**Reference** before using them or `solve`. An unfinished function
can run without giving the result you expect.

```python exec
id: mixed-matrices-tools
import math

import numpy as np
```

## Shapes and grids

**1.** $A$ has 2 rows and 3 columns. $B$ has 3 rows and 4 columns.
What shape will `transpose(multiply(A, B))` have? Could we swap
$A$ and $B$ in the same expression?

<details class="dl-answer"><summary>Following the dimensions</summary>

A row of $A$ and a column of $B$ both have three entries, so we
can take their dot product. Pairing each of the two rows with each
of the four columns gives a 2 × 4 product. Transposing swaps
rows and columns, giving **4 × 2**.

In the other order a row of $B$ has four entries and a column of
$A$ has two. We can’t form that product.

</details>

**2.** Two greyscale photos of the same patch of sky line up pixel
for pixel. On a scale from 0 (black) to 255 (white), two nearby
pixels have values 180 and 240 in the first photo. Both have
value 100 in the second.

We add the grids and display the result on the same scale. The
display shows anything above 255 as white. Which detail disappears?
How could we give the photos equal weight and keep the difference
visible?

<details class="dl-answer"><summary>What the grid keeps and the screen loses</summary>

The sums are 280 and 340. `add` keeps both numbers, but the
display shows two white pixels. If we still have the sums, we can
see the difference by changing the display scale.

For a blend on the original scale, `scale(0.5, add(photo_a, photo_b))`
gives 140 and 170. Each average lies between the two original
values. Two white pixels would still give white. If a blend gives
a fraction, we can round once at the end for a whole-number image.

</details>

**3.** The function below should make a darker copy of a photo.

```python
def darker(photo):
    for row in photo:
        for j in range(len(row)):
            row[j] = row[j] // 2
    return photo
```

Suppose `original = [[0, 121, 255]]`. After `dim = darker(original)`,
what would `print(original)` show? Would passing `original[:]`
instead protect the original pixels?

<details class="dl-answer"><summary>Which list changed?</summary>

The original now holds `[[0, 60, 127]]`. The loop changes each row
in place and `// 2` rounds down. The function returns the same
grid, so `dim is original` gives `True`.

Starting again with the original values, `original[:]` copies the
outer list but still shares the row. A new row for each old one
keeps the original pixels intact. We could replace the function
body with `return [[v // 2 for v in row] for row in photo]`.

</details>

## Moves

**4.** A move sends one step right, $(1,0)$, to $(2,1)$ and leaves
one step up, $(0,1)$, unchanged. Which matrix does this? You could
sketch what happens to a square of side 1 to find the effect on area.

<details class="dl-answer"><summary>A sketch and a calculation</summary>

The new positions of the two steps form the columns of
$\begin{bmatrix}2 & 0 \\ 1 & 1\end{bmatrix}$.
The square becomes a parallelogram. Its vertical sides are still
one unit long and are now two units apart. Its area is 2.

The determinant is $2 \times 1 - 0 \times 1 = 2$, so the move
doubles the area of any shape.

</details>

**5.** A sprite is a picture we can move around. We mirror the
picture left to right with `[[-1, 0], [0, 1]]`, then turn it a
quarter turn anticlockwise with `[[0, -1], [1, 0]]`. Take positive
$y$ to point up and the origin as the centre of the turn.

Which single matrix does both moves in that order? Is the result
a turn or a reflection? You could track a point away from the
origin that you think will stay still, then reverse the order.

```python exec
id: mixed-matrices-mirror-turn
```

<details class="dl-answer"><summary>Following a point through both moves</summary>

With points written as columns, the first move goes on the right
in the product. If we call the matrices `mirror` and `turn`,
`multiply(turn, mirror)` gives `[[0, -1], [-1, 0]]`.

A point $(x,y)$ goes to $(-x,y)$ and then to $(-y,-x)$.
Every point on $y=-x$ stays put, while $(1,1)$ goes to $(-1,-1)$
across the line. The moves together reflect the picture in $y=-x$.

Reversing the order sends $(x,y)$ to $(y,x)$. Now the mirror line
is $y=x$. Both products have determinant $-1$, so the determinant
alone can’t tell us which line stays fixed.

</details>

**6.** A shear slides each horizontal row sideways by an amount
that depends on its height. The shear `[[1, 1], [0, 1]]` has
determinant 1, just like a turn. Does it preserve every area?
What about every length?

<details class="dl-answer"><summary>Two sides of the same square</summary>

The determinant gives an area factor of 1. A horizontal step
$(1,0)$ also keeps its length. But $(0,1)$ becomes $(1,1)$, so
a vertical step of length 1 now has length $\sqrt{2}$. One such
step is enough to rule out a turn.

</details>

**7.** Eight turns of 45° bring a picture back to its starting
position. What happens after eight applications of the shear in
problem 6? Predict where $(0,1)$ will end up, then find the eighth
power of each matrix.

```python exec
id: mixed-matrices-powers
```

<details class="dl-answer"><summary>What changes on each move?</summary>

The shear sends $(x,y)$ to $(x+y,y)$. Each application adds the
same $y$ to the first coordinate, so $(0,1)$ ends up at $(8,1)$.
You can check the matrix with
`print(np.linalg.matrix_power([[1, 1], [0, 1]], 8))`.
Its rows are `[1, 8]` and `[0, 1]`.

For a 45° anticlockwise turn, try `c = math.sqrt(0.5)` and
`turn = [[c, -c], [c, c]]`. The eighth power is the identity
matrix. NumPy may show small rounding differences.
`np.allclose(np.linalg.matrix_power(turn, 8), np.eye(2))`
checks whether the result is close to the identity.

</details>

## Undoing and solving

**8.** How could we undo the move from problem 4,
$\begin{bmatrix}2 & 0 \\ 1 & 1\end{bmatrix}$?
Find the inverse and check the product.

<details class="dl-answer"><summary>Undoing the coordinates</summary>

The move doubles $x$ and adds the original $x$ to $y$.
To go back, halve the first coordinate and subtract that half
from the second. The inverse is
$\begin{bmatrix}0.5 & 0 \\ -0.5 & 1\end{bmatrix}$.

If `A = [[2, 0], [1, 1]]`, both `multiply(A, inverse(A))` and
`multiply(inverse(A), A)` give the identity. Its columns tell us
that the right and up steps are back where they started.

</details>

**9.** Each pair below describes two lines. Which pairs have one
solution, none or infinitely many? Can you decide without finding
the coordinates of an intersection?

- (a) $x + 2y = 3$ and $2x + 4y = 6$
- (b) $x + 2y = 3$ and $2x + 4y = 7$
- (c) $x + 2y = 3$ and $2x + 3y = 7$

<details class="dl-answer"><summary>Comparing the equations</summary>

Doubling the first equation gives $2x + 4y = 6$.

- (a) Both equations describe the same line. Every point on the
  line works, so there are infinitely many solutions.
- (b) The same expression would have to equal both 6 and 7.
  The lines are parallel and never meet.
- (c) Only the coefficient of $y$ changes from (b). The slopes
  now differ, so the lines meet once.

</details>

**10.** The toolkit’s `inverse` takes a 2 × 2 matrix. How could we
find the point that `[[1, 2, 0], [0, 1, 1], [1, 0, 1]]` sends to
$(5,2,4)$ without finding an inverse?

<details class="dl-answer"><summary>Working back from the target</summary>

We can read the first row as $x+2y=5$. The next two give
$y+z=2$ and $x+z=4$. For `solve`, put the target value at the
end of each row. This gives an *augmented matrix*.

`solve([[1, 2, 0, 5], [0, 1, 1, 2], [1, 0, 1, 4]])`

NumPy takes the matrix and target separately. If we name the
original matrix `A`, we can use `np.linalg.solve(A, [5, 2, 4])`.

Both methods give $(3,1,1)$. Substituting gives $3+2=5$,
$1+1=2$ and $3+1=4$.

</details>

**11.** Two sensors measure almost the same thing. In this model,
one reads $x+y$ and the other reads $x+1.0001y$. The matrix
$B=\begin{bmatrix}1 & 1 \\ 1 & 1.0001\end{bmatrix}$ has an inverse.

Both sensors read 2. Now the second reading changes to 2.0001.
How much do the values we calculate for $x$ and $y$ change?

<details class="dl-answer"><summary>What the second sensor adds</summary>

Subtract the first reading from the second. The difference is
$0.0001y$. Equal readings give $y=0$ and $x=2$. With the new
readings we get $y=1$ and $x=1$.

You can compare `np.linalg.solve(B, [2, 2])` with
`np.linalg.solve(B, [2, 2.0001])` using `B = [[1, 1], [1, 1.0001]]`.

The readings differ by just one ten-thousandth, yet each estimate
moves by a whole unit. Dividing the difference by 0.0001 magnifies
any error in that difference 10,000 times. If both sensors showed
only three decimal places, could we tell these two cases apart?

</details>

## Code and speed

**12.** A dot product pairs entries, multiplies each pair and adds
the results. A version using `zip` gives 14 for `[1, 2, 3]` and
`[4, 5]`. Where did the 14 come from? Would you accept the answer
as an entry in a matrix product?

<details class="dl-answer"><summary>The missing pair</summary>

`zip` stops when the shorter list ends. We get
$1 \times 4 + 2 \times 5 = 14$. The 3 has no partner.

A row and a column must have the same number of entries for
their dot product to exist. The reference `dot` used by `multiply`
checks the lengths first. Trying `dot([1, 2, 3], [4, 5])` with
that version raises `ValueError`.

</details>

**13.** Suppose `R = np.array([[1, 2], [3, 4]])` and
`Q = np.array([[0, 1], [1, 0]])`. Predict the entries you’ll see
for `print(R * Q)` and `print(R @ Q)`. Which operation swaps
the columns of `R`?

<details class="dl-answer"><summary>Reading the zeros and ones</summary>

With `*`, NumPy multiplies matching entries. The zeros in $Q$
set the diagonal entries to zero, giving
$\begin{bmatrix}0 & 2 \\ 3 & 0\end{bmatrix}$.

With `@`, NumPy takes the matrix product. The first column of $Q$
selects the second column of $R$ and the other column selects the
first, giving $\begin{bmatrix}2 & 1 \\ 4 & 3\end{bmatrix}$.
What would `Q @ R` swap?

</details>

**14.** Suppose the toolkit takes 0.05 seconds to multiply two
100 × 100 matrices. On the same computer, would 0.15 seconds be
a reasonable estimate for two 300 × 300 matrices?

<details class="dl-answer"><summary>Counting the work</summary>

Tripling the number of rows and columns means nine times as
many entries in the result. Each entry takes three times as many
multiplications. The toolkit therefore does $9 \times 3 = 27$
times as many multiplications of individual numbers.

If time grows in proportion to that count, our estimate is
$27 \times 0.05 = 1.35$ seconds. The actual time also depends
on how the computer stores and retrieves the numbers.

</details>

## Chains

**15.** In this model a light can change once per minute. If the
light is on, the chance of staying on for the next minute is 90%.
If the light is off, the chance of coming on is 30%.

Over a long run, what share of the minutes would you expect the
light to be on? You can use `solve` or reason about the switches.

<details class="dl-hint"><summary>Balancing the switches</summary>

Let $p$ be the share of minutes on and $q$ the share off.
Of the minutes that start with the light on, we expect a tenth
to end with the light off. So the share of all steps going from
on to off is $0.1p$ in the long run. What share goes the other way?

Over a whole run, the two counts of switches can differ by at
most one. In the long run the rates balance. We also know $p+q=1$.

</details>

<details class="dl-answer"><summary>Two ways to check the share</summary>

Balancing the rates gives $0.1p=0.3q$, so $p=3q$. The light
spends three times as long on as off. Since $p+q=1$, the share
on is $3/4$. The 90% is the chance of staying on for the next
minute given that the light is on now.

`solve([[-0.1, 0.3, 0], [1, 1, 1]])` gives approximately
`[0.75, 0.25]`. Check that the shares add to 1.

With the states ordered on, off, each row of
`P = [[0.9, 0.1], [0.3, 0.7]]` gives the chances for the next
minute from one starting state. Try `print(np.linalg.matrix_power(P, 30))`.
The first row gives the chances after 30 steps if we start with
the light on. The second assumes we start with the light off. Both rows are close to
the same pair of shares.

</details>

**A second light.** Suppose we double both chances of switching.
The chance of going from on to off rises to 20%, and the chance
of going from off to on rises to 60%. Can you tell the two lights apart
from their long-run shares alone? What else could you count?

<details class="dl-answer"><summary>Comparing the two lights</summary>

The new balance is $0.2p=0.6q$, so the share on is still $3/4$.
Over 200 minutes, we’d expect the first light to be on at the
start of about 150 of them. A tenth of 150 gives 15 switches off,
with about 15 switches on. For the second light we’d expect 30
in each direction. Counting changes reveals a difference that
counting minutes on would miss.

</details>
