---
title: "Systems of equations: solving them with matrices — Practice"
practice_for: solving-systems
year: "2026-2027"
version: 2026.12.17.1
worlds:
  photos: Photographs, and the filters that change them.
  starships: Starships, and the structures they are built from.
  space-scenes: Stars, planets and the paths they take across the sky.
---

# Systems of equations: solving them with matrices — Practice

How can we tell whether a system has one solution, none or infinitely
many? Sometimes a single row settles it. When we have a possible
answer, we can check it against the original equations.

You can use your own functions or choose **Reference** in the toolkit
above the first cell. If `eliminate` still has an unfinished loop,
choose **Reference** before using `solve` here. An unfinished loop can
return the original rows and give you an incorrect answer.

## From equations to a matrix

**1.** How would you store $3x - 2y = 5$ and $x + 4y = -3$ in an
augmented matrix? You could find the solution by substitution, with
an inverse or by eliminating one of the unknowns.

<details class="dl-answer"><summary>answer</summary>

Each row holds the coefficients of $x$ and $y$, followed by the
right-hand side. In Python the matrix is `[[3, -2, 5], [1, 4, -3]]`.

$$\left[\begin{array}{cc|c} 3 & -2 & 5 \\ 1 & 4 & -3 \end{array}\right]$$

Adding twice the first equation to the second gives $7x = 7$.
So $x = 1$, and the second equation gives $y = -1$.
Checking gives $3(1) - 2(-1) = 5$ and $1 + 4(-1) = -3$.

The reference version of `solve` gives
`[1.0000000000000002, -0.9999999999999998]`. The small differences
come from rounding during the calculation.

</details>

## Elimination, from start to finish

**2.** Let's call the three unknowns $x_1$, $x_2$ and $x_3$.
The subscripts label them in the same order as $x$, $y$ and $z$
in the lesson.

$$\begin{cases} x_1 + x_2 + x_3 = 6 \\ 2x_1 - x_2 + 3x_3 = 11 \\ x_1 + 2x_2 - x_3 = 2 \end{cases}$$

Can you use row operations to leave just $x_3$ in the last equation,
then work back up? The cell lets you compare your result with `solve`.

```python exec
id: systems-by-hand
M = [[1, 1, 1, 6], [2, -1, 3, 11], [1, 2, -1, 2]]
print(solve(M))
```

<details class="dl-hint"><summary>Finding the first two zeros</summary>

Subtracting twice the first row from the second removes $x_1$.
Subtracting the first row from the third does the same there.
The new second row has $-3$ in front of $x_2$. What could you
multiply the third row by before adding the second row to it?

</details>

<details class="dl-answer"><summary>answer</summary>

After clearing the first column, the last two rows are
`[0, -3, 1, -1]` and `[0, 1, -2, -4]`.

Three times the third row plus the second gives `[0, 0, -5, -13]`.
So $x_3 = 13/5 = 2.6$. The second row now says
$-3x_2 + 2.6 = -1$, giving $x_2 = 1.2$.
Finally $x_1 = 6 - 1.2 - 2.6 = 2.2$.

The cell prints `[2.2, 1.2, 2.5999999999999996]` with the reference
functions. Rounding the last entry to one decimal place gives 2.6.

</details>

**3.** There's no $x$ term in the first equation. How would you
choose a row to put first?

$$\begin{cases} 2y + z = 5 \\ x + y + z = 4 \\ 2x + y + 3z = 7 \end{cases}$$

The cell prints the rows after elimination. What do they tell us
about $z$, then $y$, then $x$?

```python exec
id: systems-needs-a-swap
M = [[0, 2, 1, 5], [1, 1, 1, 4], [2, 1, 3, 7]]
for row in eliminate(M):
    print(row)
```

<details class="dl-answer"><summary>answer</summary>

Either of the last two rows could supply a non-zero pivot. The
reference function swaps the first two rows and prints

- `[1, 1, 1, 4]`
- `[0.0, 2.0, 1.0, 5.0]`
- `[0.0, 0.0, 1.5, 1.5]`

Reading upwards gives $1.5z = 1.5$, so $z = 1$. Then $2y + 1 = 5$
gives $y = 2$, and $x + 2 + 1 = 4$ gives $x = 1$. Swapping the
equations changes the order we use them in. The same three values
still have to satisfy all of them.

</details>

## No single answer

**4.** Both systems start with $x + 2y = 3$.

- In the first, the second equation is $2x + 4y = 6$.
- In the second, it's $2x + 4y = 7$.

Before running the cell, what last number do you expect in each
final row? Afterwards, try reading each row as an equation. Which
system allows more than one solution?

```python exec
id: systems-last-row
print(eliminate([[1, 2, 3], [2, 4, 6]]))
print(eliminate([[1, 2, 3], [2, 4, 7]]))
```

<details class="dl-answer"><summary>answer</summary>

The first system ends with `[0.0, 0.0, 0.0]`, which says $0 = 0$.
The second equation adds no restriction. We can choose any real
value of $y$ and set $x = 3 - 2y$. That gives infinitely many
solutions, including $(3, 0)$ and $(1, 1)$.

The second system ends with `[0.0, 0.0, 1.0]`, which says $0 = 1$.
No choice of $x$ and $y$ can make that true.

The coefficient matrix has determinant zero in both cases. Changing
one right-hand side changed the answer from a whole line of points
to no points at all.

</details>

**5.** Could $x - y + z = 2$ and $2x - 2y + 2z = 5$ both be true?
There's a way to decide without finding any of the three values.

<details class="dl-answer"><summary>answer</summary>

Doubling the first equation gives $2x - 2y + 2z = 4$. The same
expression can't also equal 5. Subtracting the doubled equation
from the second would leave $0 = 1$ again.

</details>

## Checking your work

**6.** Which of the three equations in problem 2 does $(3, 1, 2)$
satisfy? Would you accept it as a solution?

<details class="dl-answer"><summary>answer</summary>

The first two checks give $3 + 1 + 2 = 6$ and $2(3) - 1 + 3(2) = 11$.
The third gives $3 + 2(1) - 2 = 3$ where we need 2. Stopping after
two checks would have let this answer through.

</details>

**7.** Let's build a system by choosing its solution first. Pick
three integers for $x$, $y$ and $z$ and make up three expressions
such as $2x + y - z$. Substituting your numbers gives the right-hand
side of each equation.

You can use the empty cell to try `solve` on your system. Does choosing
a solution guarantee it's the only one?

```python exec
id: systems-your-own
```

<details class="dl-answer"><summary>One system and a change to try</summary>

With $(2, -1, 3)$, the expressions $x + y + z$, $x - y + z$ and
$2x + y - z$ give 4, 6 and 0. That gives us
`solve([[1, 1, 1, 4], [1, -1, 1, 6], [2, 1, -1, 0]])`.
The result is `[2.0, -1.0, 3.0]`.

Try replacing the third row with `[2, 0, 2, 10]`, the sum of the first
two. The original triple still works, but so does $(3, -1, 2)$.
The third row adds no information, so `solve` raises a `ValueError`.

</details>

## Your world

**8.** You can use the cell in your chosen scene to test an idea
and explain what the result tells you.

<div class="dl-world" data-world="photos">

A greyscale filter replaces the red, green and blue values of a pixel
with the same number, $0.299r + 0.587g + 0.114b$. The result is
`[120, 120, 120]`.

Could two different colours give exactly this grey? You could look
for a second colour alongside `[120, 120, 120]` or use the rows of
`M` to explain what the filter has lost.

```python exec
id: systems-world--photos
grey = [0.299, 0.587, 0.114]
M = [grey + [120], grey + [120], grey + [120]]
```

```hint
Try adding `print(eliminate(M))`. How many different equations do
the three rows give you? To test a colour, you can use
`dot(grey, [r, g, b])` with numbers of your choice.
```

```solution
{{include: setup/matrices/solve.py}}

grey = [0.299, 0.587, 0.114]
M = [grey + [120], grey + [120], grey + [120]]
for row in eliminate(M):
    print(row)
---
The last two rows are all zeros. We have one equation for three
unknowns, so `solve(M)` would raise a `ValueError`.

For example, `[0, 192, 64]` and `[224, 88, 12]` both give 120.
With whole numbers from 0 to 255 there are only finitely many
possible colours, but even these two show why the grey alone can't
tell us which colour we started with. Allowing fractional channel
values gives infinitely many solutions.
```

</div>

<div class="dl-world" data-world="starships">

Two thrusters on this ship point the same way. The second has twice
the effect of the first. Each tuple below gives the change in sideways
motion, forward motion and spin for one second of firing.

We want 4 sideways and 3 forwards. Could we get a spin of 1? What
about a spin of 2? For any target you can reach, try finding two
different firing plans. Times can include fractions of a second
and must be zero or positive.

```python exec
id: systems-world--starships
thrusters = [(2, 0, 1), (4, 0, 2), (0, 3, 0)]
```

```hint
Compare the sideways and spin entries in each tuple. Can you change
one without changing the other? To check with `eliminate`, use a
column for each thruster and put the target in the last column.
```

```solution
{{include: setup/matrices/solve.py}}

thrusters = [(2, 0, 1), (4, 0, 2), (0, 3, 0)]
for wanted in ([4, 3, 1], [4, 3, 2]):
    M = [[t[i] for t in thrusters] + [wanted[i]] for i in range(3)]
    print(eliminate(M)[-1])
---
The last row for spin 1 is `[0.0, 0.0, 0.0, -1.0]`. That would
require $0 = -1$. Each thruster gives twice as much sideways change
as spin, so a sideways change of 4 fixes the spin at 2.

For spin 2 the last row is all zeros. Firing times of `[2, 0, 1]`
and `[0, 1, 1]` seconds both work. We can also share the work between
the first two thrusters, as in `[1, 0.5, 1]`.
```

</div>

<div class="dl-world" data-world="space-scenes">

Two probes follow straight paths across a star chart. One follows
$y = 0.5x + 1$ and the other $y = -x + 7$. Where do their paths
cross? Is that enough to say the probes will meet?

You could sketch the paths or use the empty cell to solve the two
equations together.

```python exec
id: systems-world--space-scenes
```

```hint
The first equation can be written as $-0.5x + y = 1$. How would
you write the second with the $x$ and $y$ terms on the left?
```

```solution
{{include: setup/matrices/solve.py}}

print(solve([[-0.5, 1, 1], [1, 1, 7]]))
---
The solution prints `[4.0, 3.0]`. At $x = 4$ both equations give
$y = 3$. The paths cross at $(4, 3)$, but the equations give no
arrival times. The probes could pass through that point hours apart.
```

</div>

## From earlier

**9.** Suppose we keep a matrix `M` to check our answer later.
What would happen to it if `eliminate` started with `rows = M`
instead of `rows = [list(row) for row in M]`?

<details class="dl-answer"><summary>answer</summary>

With `rows = M`, both names refer to the same list. Swapping or
replacing rows changes `M` too. In problem 3, for instance, the
first row would now be `[1, 1, 1, 4]`. Making a fresh list with a
copy of each row keeps the original equations available.

</details>

**10.** How could you use `multiply` to check all three equations
from problem 2 at once? Which column would you expect back?

<details class="dl-answer"><summary>answer</summary>

The first matrix holds just the coefficients. The second holds the
proposed solution as a column.

`multiply([[1, 1, 1], [2, -1, 3], [1, 2, -1]], [[2.2], [1.2], [2.6]])`

The result is `[[6.0], [11.000000000000002], [2.0]]`. Allowing for
rounding, that's the column of right-hand sides, 6, 11 and 2.

</details>

**11.** Without finding $x$ or $y$, how could we tell that problem 1
has exactly one solution?

<details class="dl-answer"><summary>answer</summary>

The coefficient matrix has determinant $3(4) - (-2)(1) = 14$.
Since it's non-zero, the matrix has an inverse. Just one point
maps to $(5, -3)$.

</details>
