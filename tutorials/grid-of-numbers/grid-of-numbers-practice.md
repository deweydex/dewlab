---
title: "Matrices: adding, scaling and transposing a grid of numbers — Practice"
practice_for: grid-of-numbers
year: "2026-2027"
version: 2026.12.17.1
worlds:
  pixel-art: Pictures made of small squares, the way a screen draws them.
  photos: Photographs, and the filters that change them.
datasets: [grace-hopper]
---

# Matrices: adding, scaling and transposing a grid of numbers — Practice

Which changes to a picture can we undo? We’ll start with a single
entry in a grid and work up to turning a letter or making a
photographic negative. We can use `add`, `scale`, `transpose`
and `show` from the lesson.

## Reading a matrix

```python exec
id: reading-1
A = [[4, 7, -2], [1, 0, 6], [-3, 5, 8]]
print(A)
```

**1.** What shape is `A`, and which numbers are in positions
$a_{12}$, $a_{23}$ and $a_{32}$? Adding `print(A[1][2])` to
the cell lets us check one of the three.

<details class="dl-answer"><summary>answer</summary>

`A` has 3 rows and 3 columns. We count from 1 in the maths here
and from 0 in Python. So `A[1][2]` gives us $a_{23} = 6$.
The other two entries are $a_{12} = 7$ and $a_{32} = 5$.

</details>

**2.** How would we write the second row and the third column as
two lists? There’s one position they share.

<details class="dl-answer"><summary>answer</summary>

The second row, `A[1]`, is `[1, 0, 6]`. To get the third column,
we can take the third number from each row. The expression
`[row[2] for row in A]` gives us `[-2, 6, 8]`. The 6 is the last
number in our row and the middle number in our column.

</details>

## Adding and scaling

```python exec
id: adding-1
X = [[2, 0, -1], [3, 1, 4]]
Y = [[-1, 2, 0], [1, -3, 2]]
print(add(X, Y))
```

**3.** Would $2X - Y$ and $X - 2Y$ give the same result for these
two matrices? How many entries do we need to check to decide?

<details class="dl-answer"><summary>answer</summary>

One difference is enough. In the top left we get
$2(2) - (-1) = 5$ in the first calculation and $2 - 2(-1) = 4$
in the second. Here are the full results for comparison.

$$2X - Y = \begin{bmatrix} 5 & -2 & -2 \\ 5 & 5 & 6 \end{bmatrix}$$

$$X - 2Y = \begin{bmatrix} 4 & -4 & -1 \\ 1 & 7 & 0 \end{bmatrix}$$

</details>

**4.** How could we build `subtract(a, b)` from `add` and `scale`?
Both functions already work through the rows for us.

```python exec
id: grid-subtract
def subtract(a, b):
    """A new matrix: b taken away from a, position by position."""
    ...


print(subtract(X, Y))
```

```inputs
subtract(X, Y)
subtract([[5]], [[5]])
subtract([[1, 2]], [[3, 5]])
```

```hint
Subtracting 3 has the same effect as adding $-3$. What could we
multiply every entry of `b` by to change its sign?
```

```solution
def subtract(a, b):
    """A new matrix: b taken away from a, position by position."""
    return add(a, scale(-1, b))


print(subtract(X, Y))
---
We can check our subtraction by adding `Y` back. Does
`add(subtract(X, Y), Y) == X` give us `True`?
```

**5.** When a neural network learns, it adjusts numbers called
*weights*. Here’s one way to update a grid of weights $W$.

$$W_{\text{new}} = W_{\text{old}} - \alpha G$$

How does the error change when we adjust the weights? The
*gradient* $G$ points in the direction where the error increases
most steeply. We’ll take a small step the other way, using
$\alpha = 0.1$.

$$W_{\text{old}} = \begin{bmatrix} 0.5 & -0.3 \\ 1.2 & 0.8 \end{bmatrix}$$

$$G = \begin{bmatrix} 0.4 & -0.2 \\ 0.6 & 1.0 \end{bmatrix}$$

What are the new weights? Will they all get smaller?

<details class="dl-answer"><summary>answer</summary>

$$\alpha G = \begin{bmatrix} 0.04 & -0.02 \\ 0.06 & 0.10 \end{bmatrix}$$

$$W_{\text{new}} = \begin{bmatrix} 0.46 & -0.28 \\ 1.14 & 0.70 \end{bmatrix}$$

The top right weight increases. Subtracting $-0.02$ from $-0.3$
gives us $-0.28$. [A kernel that learns](tutorial:a-kernel-that-learns)
explores how changing weights affects a picture.

</details>

## The shape rule and the transpose

```python exec
id: shape-1
P = [[1, 2], [3, 4], [5, 6]]
Q = [[1, 2, 3], [4, 5, 6]]
print("P is", len(P), "by", len(P[0]), "and Q is", len(Q), "by", len(Q[0]))
print(transpose(Q) == P)
```

```predict
Will `transpose(Q)` be the same as `P`?

- True
  - The shapes match. Which numbers would be in the first row?
- False
  - The shape is right, but the numbers are in different places.
```

**6.** Both grids hold six numbers. After the first run, we can
add two lines to the cell, `print(P + Q)` and then `print(add(P, Q))`.
What do the two ways of adding do with those numbers?

<details class="dl-answer"><summary>answer</summary>

Python joins the two lists in `P + Q`. We get three rows of
two numbers followed by two rows of three. Our `add` function raises `ValueError` because
it needs a partner for every entry. `P` is 3×2 and `Q` is 2×3.

Transposing `Q` gives it the right shape for addition. Its first
row is now `[1, 4]`, while `P` starts with `[1, 2]`. How could we
rearrange the six numbers in `Q` so that `transpose(Q) == P`?

</details>

**7.** If $M$ has 4 rows and 7 columns, what shape is $M^T$?

Now imagine a square matrix with zeros everywhere below the
diagonal from top left to bottom right. We call this an
*upper triangular* matrix. Where do those zeros go when we
transpose it?

<details class="dl-answer"><summary>answer</summary>

$M^T$ is 7×4. Each of the seven columns becomes a row.

In the square matrix the zeros below the diagonal move above it.
The result is *lower triangular*. Each entry on the diagonal stays
in place because its row and column numbers are the same.

</details>

**8.** A symmetric matrix equals its own transpose. How could we
test for that in `is_symmetric(m)`? Would a single entry count?

```python exec
id: grid-is-symmetric
def is_symmetric(m):
    """True when m is the same as its own transpose."""
    ...


print(is_symmetric([[2, -3], [-3, 5]]))
```

```inputs
is_symmetric([[2, -3], [-3, 5]])
is_symmetric([[1, 2], [3, 4]])
is_symmetric([[1, 2, 3]])
is_symmetric([[7]])
```

```solution
def is_symmetric(m):
    """True when m is the same as its own transpose."""
    return transpose(m) == m


print(is_symmetric([[2, -3], [-3, 5]]))
---
A 1×1 matrix such as `[[7]]` is symmetric. A 1×3 matrix becomes
3×1, so the shapes alone tell us the two grids must differ.
Only square matrices can be symmetric.
```

**9.** Does it matter whether we double every entry before or
after we transpose a matrix? We could start by following the 7
in `A`, then try to explain what happens for any scale factor.

<details class="dl-answer"><summary>answer</summary>

Either way, the 7 in row 1, column 2 becomes a 14 in row 2,
column 1. Scaling by $k$ changes the value to $k a_{ij}$.
Transposing moves it to row $j$, column $i$. We get the same
value in the same place in either order.

</details>

**10.** A program tries to identify the animal in each photo.
This *confusion matrix* counts how often it got each answer.
The rows tell us the actual animal. The columns tell us what
the program predicted. Both run in the order Cat, Dog, Bird.

$$C = \begin{bmatrix} 850 & 30 & 20 \\ 15 & 920 & 25 \\ 10 & 20 & 970 \end{bmatrix}$$

How many dogs did the program mistake for birds? How often did
it make the reverse mistake? What percentage of its predictions
were correct overall?

<details class="dl-answer"><summary>answer</summary>

The Dog row and Bird column meet at 25. In the Bird row, the
Dog column tells us that the program mistook 20 birds for dogs.

On the diagonal the prediction matches the animal. The three
rows contain 900, 960 and 1,000 photos, so our accuracy is

$$\frac{850 + 920 + 970}{900 + 960 + 1{,}000} = \frac{2{,}740}{2{,}860} \approx 95.8\%.$$

If we accidentally read the rows as predictions, which of our
three answers would still be right?

</details>

## Your world

**11.** Can we undo a change to a picture?

<div class="dl-world" data-world="pixel-art">

`mirror(m)` reverses each row, swapping left and right. In
`mirror(transpose(flag))` the transpose happens first. Where do
you expect the long upright stroke of the F to end up?

```python exec
id: grid-world--pixel-art
flag = [
    [9, 9, 9, 9],
    [9, 0, 0, 0],
    [9, 9, 9, 0],
    [9, 0, 0, 0],
    [9, 0, 0, 0],
]


def mirror(m):
    """A new matrix: each row of m reversed, a mirror left to right."""
    return [row[::-1] for row in m]


show(mirror(transpose(flag)))
```

```predict
What does transposing and then mirroring do to the F?

- A quarter turn clockwise
  - The upright stroke now runs along the top. The original top bar points down on the right.
- A half turn
  - A half turn would leave the long stroke upright. Where is it in the output?
- A mirror image of the F
  - A left-to-right reflection would keep five rows. How many do we see here?
```

To try the same two operations in reverse order, we can add
`show(transpose(mirror(flag)))` to the cell. Which way does
the original F turn this time?

<details class="dl-answer"><summary>why</summary>

Transposing and then mirroring turns the F a quarter turn
clockwise. Its long upright stroke now runs along the top.
Mirroring first gives a quarter turn anticlockwise, with
the long stroke along the bottom. One turn undoes the other.

</details>

Another way to change the F is to make a *negative*. Each ink
value $v$ becomes $9 - v$. How could we use `add` and `scale`
to make this work for both the F and a single row such as
`[[0, 9, 4]]`? What would a second negative do?

```python exec
id: grid-world-negative--pixel-art
def negative(picture):
    """A new picture: every value v becomes 9 - v."""
    ...


show(negative(flag))
```

```inputs
negative([[0, 9, 4]])
negative(flag)[0]
negative(negative(flag)) == flag
```

```hint
A row of three 9s would fit our small example. How could we make
a grid of 9s the same shape as `picture`, then use the idea from
`subtract`?
```

```solution
def negative(picture):
    """A new picture: every value v becomes 9 - v."""
    nines = [[9] * len(picture[0]) for row in picture]
    return add(nines, scale(-1, picture))


show(negative(flag))
---
The single row becomes `[[9, 0, 5]]`. In the F, the squares that
held 9 units of ink are now blank, and the empty ones fill with
ink. A second negative restores every value since $9 - (9 - v) = v$.
```

</div>

<div class="dl-world" data-world="photos">

In a photographic *negative*, black becomes white and white
becomes black. Each brightness value $v$ becomes $255 - v$.

The grid called `white` fits the portrait. How could we use `add`
and `scale` to make `negative(picture)` work for a photo of any
size, even a single row such as `[[0, 255, 100]]`?

Once we’ve defined the function, we can add either line below
it, starting at the left margin.

- `print(negative([[0, 255, 100]]))` lets us check three values.
- `plt.imshow(negative(photo), cmap="gray", vmin=0, vmax=255)` shows the negative on the original brightness scale.

What would a second negative do?

```python exec
id: grid-world--photos
import matplotlib.pyplot as plt

text = await load_text("grace-hopper.csv")
photo = [[int(value) for value in line.split(",")] for line in text.splitlines()]
white = [[255] * 60 for i in range(70)]


def negative(picture):
    """A new picture: every value v becomes 255 - v."""
    ...
```

```inputs
negative([[0, 255, 100]])
negative(photo)[0][:3]
```

```hint
Inside the function, `[255] * len(picture[0])` makes one white
row of the right width. A comprehension can make a fresh one
for each row of `picture`. How could we subtract the picture
from that grid?
```

```solution
import matplotlib.pyplot as plt

text = await load_text("grace-hopper.csv")
photo = [[int(value) for value in line.split(",")] for line in text.splitlines()]
white = [[255] * 60 for i in range(70)]


def negative(picture):
    """A new picture: every value v becomes 255 - v."""
    white = [[255] * len(picture[0]) for row in picture]
    return add(white, scale(-1, picture))


plt.imshow(negative(photo), cmap="gray", vmin=0, vmax=255)
plt.axis("off")
---
The single row becomes `[[255, 0, 155]]`. The function builds a
new white grid to fit each picture. The 70×60 grid in the starter
would only fit pictures the same size as the portrait.

A second negative gives us $255 - (255 - v) = v$ at every position.
We can check the whole portrait with
`print(negative(negative(photo)) == photo)`.
```

</div>

## From earlier

**12.** We’d like to change one square in a 3×3 grid. Here’s one
way we might try it.

```python exec
id: grid-from-earlier-aliasing
grid = [[0] * 3] * 3
grid[0][0] = 5
print(grid)
```

```predict
What will it print?

- [[5, 0, 0], [0, 0, 0], [0, 0, 0]]
  - How many separate rows did the outer `* 3` create?
- [[5, 0, 0], [5, 0, 0], [5, 0, 0]]
  - All three positions refer to the same row.
```

<details class="dl-answer"><summary>why</summary>

All three rows start with 5. The outer `* 3` gives us three
references to the same list. This is called *aliasing*.
How does the output change if we start with
`grid = [[0] * 3 for _ in range(3)]` instead?

</details>

**13.** In the [scaling example](tutorial:grid-of-numbers#darker-scaling-a-grid),
doubling the ink led to an `IndexError`. Did the calculation
fail, or did the drawing fail? What could we print in that cell
to tell the difference?

<details class="dl-answer"><summary>answer</summary>

Adding `print(darker[0])` before the loop shows `[0, 0, 18, 0, 0]`.
The doubling worked. The traceback points to the line that looks
up `ramp[value]`. There’s no character at position 18 in a string
of length 10. Our `show` function would display an `@` for both
9 and 18, so the drawing alone would hide the difference.

</details>

**14.** How many additions does `add` make when it combines two
70×60 photos? If we double both the height and the width of
each photo, will we need twice as many additions?

<details class="dl-answer"><summary>answer</summary>

One addition per position gives us $70 \times 60 = 4{,}200$.
Twice as many rows with twice as many entries in each gives
$140 \times 120 = 16{,}800$ additions, four times as many.

</details>
