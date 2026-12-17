---
title: "Matrix multiplication: rows times columns — Practice"
practice_for: multiplying-grids
year: "2026-2027"
version: 2026.12.17.1
worlds:
  pixel-art: Pictures made of small squares, the way a screen draws them.
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
---

# Matrix multiplication: rows times columns — Practice

How much can we tell about a product without working out every entry?
Sometimes the sizes of the matrices settle the question. Sometimes
one number is enough.

You can work on paper or try ideas in the cells. The toolkit uses
your saved functions where available and fills in any gaps with the
reference versions.

## Dot products

In the first cell, one pair contributes nothing to the total. Which
number could you change without changing the answer?

```python exec
id: dot-1
print(dot([2, -3, 1], [4, 0, -2]))
```

**1.** What does `dot([1, 2, 3], [1, 2, 3])` calculate? You could try
a second list of your own, paired with itself, to look for a pattern.

<details class="dl-answer"><summary>answer</summary>

Each number meets itself, giving $1^2 + 2^2 + 3^2 = 14$. For an arrow
from the origin to $(1, 2, 3)$, that sum is the **square** of its
length. The length itself, also called the *magnitude*, is $\sqrt{14}$.

</details>

**2.** What do you get for `dot([1, 1], [1, -1])`? A sketch of both
arrows starting at $(0, 0)$ gives us another way to look at the result.
What angle do they make?

<details class="dl-answer"><summary>answer</summary>

The two products cancel, giving $1 - 1 = 0$. The arrows meet at 90°.
Vectors with a dot product of zero are called *orthogonal*. For two
non-zero arrows, that means they're at right angles.

</details>

## Shapes first

**3.** Each size gives the number of rows first, then the number of
columns. Which pairs can we multiply in the order shown, and what
size would each result be?

| Left | Right |
|---|---|
| 2×3 | 3×4 |
| 3×2 | 3×2 |
| 4×1 | 1×3 |
| 1×4 | 4×1 |

<details class="dl-answer"><summary>answer</summary>

- 2×3 by 3×4 gives a 2×4 matrix. Each dot product uses three pairs.
- 3×2 by 3×2 has no product. A row of two entries meets a column of three.
- 4×1 by 1×3 gives a 4×3 matrix. Each of the 12 entries uses just one pair.
- 1×4 by 4×1 gives a 1×1 matrix. All four pairs contribute to a single entry.

</details>

## Products

```python exec
id: multiplying-1
A = [[2, 0, 1], [-1, 3, 2]]
B = [[1, 4], [0, -2], [3, 1]]
print(multiply(A, B))
```

```predict
type: number

What number will appear last in the output? It comes from row 2 of
`A` and column 2 of `B`.
```

**4.** The top right and bottom left entries use different rows and
columns. Could you reconstruct either one from `A` and `B`? Then
check which of the four entries would change if `A[0][0]` went from
`2` to `3`.

<details class="dl-answer"><summary>answer</summary>

The top right comes from $2(4) + 0(-2) + 1(1) = 9$.
The bottom left comes from $-1(1) + 3(0) + 2(3) = 5$.

For the prediction, the bottom right is $-1(4) + 3(-2) + 2(1) = -8$.
The original product is `[[5, 9], [5, -8]]`.

Changing the first entry of `A` affects only the top row of the
product. It adds one extra copy of the first row of `B`, so the top
row becomes `[6, 13]`. The bottom row stays `[5, -8]`.

</details>

**5.** How can two inputs give us three outputs? In this example
from a neural network, each row of $W$ gives two *weights*. They
tell us how much of each input to include in one output. We then
add a fixed amount, called a *bias*, to each result.

The inputs are in $\mathbf{x}$ and the biases are in $\mathbf{b}$.

$$W = \begin{bmatrix} 0.2 & 0.8 \\ -0.5 & 0.3 \\ 0.1 & 0.6 \end{bmatrix}$$

$$\mathbf{x} = \begin{bmatrix} 1 \\ 2 \end{bmatrix} \qquad \mathbf{b} = \begin{bmatrix} 0.1 \\ -0.2 \\ 0.3 \end{bmatrix}$$

What are the three values of $\mathbf{y} = W\mathbf{x} + \mathbf{b}$?

<details class="dl-hint"><summary>one way to start</summary>

The first row gives $0.2 \times 1 + 0.8 \times 2$. Which entry of
$\mathbf{b}$ goes with that result? You can follow the same steps
for the other two rows.

</details>

<details class="dl-answer"><summary>answer</summary>

The first pair of weights gives $1.8$. Adding the first bias gives
$1.8 + 0.1 = 1.9$. In the second row, the bias is negative, so
$0.1 + (-0.2) = -0.1$.

$$W\mathbf{x} = \begin{bmatrix} 1.8 \\ 0.1 \\ 1.3 \end{bmatrix} \qquad \mathbf{y} = \begin{bmatrix} 1.9 \\ -0.1 \\ 1.6 \end{bmatrix}$$

Each row needs two inputs, and there are three rows. That's why we
need three biases.

</details>

## Order and grouping

```python exec
id: order-1
R = [[1, 2], [3, 4]]
S = [[5, 0], [1, -1]]
print("RS =", multiply(R, S))
print("SR =", multiply(S, R))
```

**6.** Which single entry would you use to show that $RS$ and $SR$
differ?

Now let's keep the order and change the brackets. You could add
`print(multiply(multiply(R, S), R))` to the cell. How would you
check whether $R(SR)$ gives the same result as $(RS)R$?

<details class="dl-answer"><summary>answer</summary>

The top left entry is 7 in $RS$ and 5 in $SR$. That settles the
question about order.

For the other grouping, `multiply(R, multiply(S, R))` gives
`[[1, 6], [7, 22]]`, as does `multiply(multiply(R, S), R)`.

Both groupings apply $R$ first, then $S$, then $R$ again. In general,
when the sizes fit, $(AB)C = A(BC)$. This property is called
*associativity*. We can choose which pair to multiply first while
keeping the matrices in the same order.

</details>

**7.** Let's build `identity(n)` to return the identity matrix for any
positive whole number `n`. What pattern should `print(identity(3))`
show? The last test uses `R` from the cell above, so that cell needs
to run first.

```python exec
id: multiply-identity
def identity(n):
    """The n x n identity matrix: ones down the diagonal, zeros elsewhere."""
    ...


print(identity(3))
```

```inputs
identity(1)
identity(3)
multiply(identity(2), R) == R
```

```hint
Imagine filling row `i` one place at a time. At which column `j`
does the diagonal pass through that row?
```

```solution
def identity(n):
    """The n x n identity matrix: ones down the diagonal, zeros elsewhere."""
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


print(identity(3))
---
The outer comprehension makes one row for each `i`. In that row,
`i == j` picks out the diagonal. For `identity(3)` we get
`[[1, 0, 0], [0, 1, 0], [0, 0, 1]]`. Multiplying `R` by the 2×2
identity leaves `R` unchanged.
```

**8.** The matrices in problem 4 were 2×3 and 3×2. If we swap them,
will we still get a 2×2 product? More generally, suppose $A$ is
$m \times n$ and $B$ is $n \times m$. When do $AB$ and $BA$ have
the same shape?

<details class="dl-answer"><summary>answer</summary>

Swapping those two gives a 3×3 product. In general, $AB$ is
$m \times m$ and $BA$ is $n \times n$. Their shapes match exactly
when $m = n$. As we saw with $R$ and $S$, having the same shape
doesn't guarantee the same entries.

</details>

**9.** We can multiply the two matrices in problem 4. What would
go wrong if we tried to add them instead?

<details class="dl-answer"><summary>answer</summary>

Addition pairs entries in the same position. The third column of
$A$ has no partner in $B$, and the third row of $B$ has no partner
in $A$.

For multiplication, each row of $A$ pairs with each column of $B$.
Both have three entries, so we can take their dot product.

</details>

## Your world

**10.** Each cell sets up a scene. You can add your calculations
below the starter code and use the result to explain what changes.

<div class="dl-world" data-world="pixel-art">

Our sprite, a small picture in a game, starts out square with its
edges parallel to the axes. We'd like to turn it 90° anticlockwise
and make it twice as tall as it is wide. The only stretch we have,
`wide`, doubles horizontal distances.

Which move should come first? A sketch might help you decide before
you compare the products with `multiply`.

```python exec
id: multiply-world--pixel-art
wide = [[2, 0], [0, 1]]
turn = [[0, -1], [1, 0]]
```

```hint
The first column tells us where a horizontal step of one unit ends
up. How long should that step be after both moves?
```

```solution
wide = [[2, 0], [0, 1]]
turn = [[0, -1], [1, 0]]
print(multiply(turn, wide))
print(multiply(wide, turn))
---
Widening first gives `[[0, -1], [2, 0]]`. A horizontal step of one
unit becomes a vertical step of two units, so the turned sprite is
twice as tall as it is wide.

Turning first gives `[[0, -2], [1, 0]]`. This time the stretch acts
on the turned picture, making it twice as wide as it is tall.
```

</div>

<div class="dl-world" data-world="starships">

Twelve points mark a circular ring on a space station. To suggest a
tilted view, we halve its height, then turn the view 90° anticlockwise.

Which diameter of the ring will be longer now, horizontal or vertical?
You could check your prediction by applying a single matrix to all
twelve points and drawing the result.

```python exec
id: multiply-world--starships
import math

ring = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(0, 360, 30)]
squash = [[1, 0], [0, 0.5]]
turn = [[0, -1], [1, 0]]
```

```hint
The points $(1, 0)$ and $(0, 1)$ mark the right and top of the original
ring. Where do they land? `draw_shapes` can show the two outlines
on the same axes.
```

```solution
import math

ring = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(0, 360, 30)]
squash = [[1, 0], [0, 0.5]]
turn = [[0, -1], [1, 0]]
both = multiply(turn, squash)
print(both)
draw_shapes([ring, transform_all(both, ring)])
---
The product `[[0, -0.5], [1, 0.0]]` sends $(1, 0)$ to $(0, 1)$ and
$(0, 1)$ to $(-0.5, 0)$. The vertical diameter is now 2 units and
the horizontal one is 1. The twelve points lie on an ellipse, and
the plot joins them with straight lines.
```

</div>

<div class="dl-world" data-world="space-scenes">

In this model a planet moves 30° anticlockwise round its star at
each step. It starts at $(1, 0)$ and the star is at the origin.

Where would you mark the planet after three steps? Let's check by
combining three copies of `step` and applying the result to $(1, 0)$.

```python exec
id: multiply-world--space-scenes
import math

angle = math.radians(30)
step = [[math.cos(angle), -math.sin(angle)], [math.sin(angle), math.cos(angle)]]
```

```hint
Two copies of `step` take us through 60°. After one more step,
`transform` can give us the new coordinates. What do you see if
you print them before rounding?
```

```solution
import math

angle = math.radians(30)
step = [[math.cos(angle), -math.sin(angle)], [math.sin(angle), math.cos(angle)]]
three_steps = multiply(step, multiply(step, step))
x, y = transform(three_steps, (1, 0))
print(round(x, 6), round(y, 6))
---
The solution prints `0.0 1.0`. Three 30° turns give a 90° turn, so the
planet is at $(0, 1)$, a quarter of the way round. Before rounding,
the first coordinate may be close to zero because Python uses
approximations for the sines and cosines.

How many more steps would bring the planet back to its starting point?
```

</div>

## From earlier

**11.** Transposing swaps rows and columns. Does transposing $RS$
give the same result as multiplying the transposes in the original
order? You can use `R` and `S` from problem 6 to test the idea.

<details class="dl-answer"><summary>answer</summary>

The top right of $(RS)^T$ is 19. The top right of $R^T S^T$ is
$1(1) + 3(-1) = -2$. Reversing the order gives the rule that works.

$$(RS)^T = S^T R^T$$

The 19 came from row 2 of $R$ and column 1 of $S$. After transposing,
those same numbers are in column 2 of $R^T$ and row 1 of $S^T$.
That's why `multiply(transpose(S), transpose(R))` puts the 19 in
the right place.

</details>

**12.** Could we move the origin $(0, 0)$ to $(1, 0)$ by combining
two of our 2×2 matrices?

<details class="dl-answer"><summary>answer</summary>

Each row of the first matrix gives $a \times 0 + b \times 0 = 0$,
whatever its entries $a$ and $b$. The second matrix receives $(0, 0)$
and leaves it there too. No sequence of these moves can shift the origin.

</details>

**13.** For two 3×3 matrices, how many individual multiplications
does `multiply` perform across all its calls to `dot`? What about
two 100×100 matrices? How does the count change if we double the
number of rows and columns in both matrices?

<details class="dl-answer"><summary>answer</summary>

There are nine entries in the 3×3 result. Each needs three
multiplications, giving 27 in all. For two 100×100 matrices we get
$100 \times 100 \times 100 = 1{,}000{,}000$.

Doubling both dimensions gives four times as many entries, with
twice as many multiplications per entry. That's eight times as many
multiplications. It doesn't tell us exactly how long the program
will take.

</details>
