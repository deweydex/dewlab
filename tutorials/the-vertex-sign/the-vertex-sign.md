---
title: "Parabolas: a closer look at the sign in (x - h)²"
year: "2026-2027"
version: 2026.12.31.1
---

# Parabolas: a closer look at the sign in (x - h)²

Two parabolas pass through $(0, 10)$. One has its lowest point to
the left of the vertical axis and the other to the right.

$$y = (x - 3)^2 + 1 \qquad y = (x + 3)^2 + 1$$

Suppose you could ask for the height of each curve at just one more
value of $x$. Which value would you choose to tell the curves apart?

## An experiment

Let’s start with the minus sign. The table gives us the height $y$
at each integer from $-5$ to $7$.

```python exec
id: an-experiment-1
def y(x):
    return (x - 3) ** 2 + 1

for x in range(-5, 8):
    print("x =", x, " y =", y(x))
```

```predict
type: choice

Which row will have the smallest value of y?

- x = -3
  - At x = -3, the bracket becomes -3 - 3. What happens when we square -6?
- x = 3
  - At x = 3, the bracket becomes 3 - 3. Only the 1 outside the square remains.
```

At $x = -3$ the height is 37. The smallest value in the table
is 1, at $x = 3$. Could the curve dip lower
between two rows?

A square can never be negative. The lowest we can get from
$(x - 3)^2 + 1$ is therefore 1, and we reach 1 when $x - 3 = 0$.
The point $(3, 1)$ is the **vertex**, where the curve turns.

Back to the puzzle. You could use the two formulae to compare
heights at your chosen $x$. Or you could note one row of the table,
change `x - 3` to `x + 3` in the cell and check the same row again.

<details class="dl-answer"><summary>One choice and a way to check the rest</summary>

At $x = 1$ the first curve has height $(-2)^2 + 1 = 5$ and the
second has height $4^2 + 1 = 17$.

In fact, **any non-zero value** works. The two vertices are at
$(3, 1)$ and $(-3, 1)$. Each curve rises by the square of the
horizontal distance from its vertex. Only $x = 0$ is equally far
from $3$ and $-3$.

</details>

## Moving the vertex {#moving-the-bracket-ourselves}

In [Parabolas: completing the square](tutorial:parabolas#the-form-that-tells-you-where-the-bottom-is),
the bracket $x + 3$ gave us a vertex at $x = -3$. Let’s see how
the same bracket appears on a graph labelled with $x - h$.

The slider sets $h$ in $(x - h)^2 + 1$. The dotted line through
the moving vertex marks the value of $x$ that makes the bracket
zero. The curve $y = x^2 + 1$ stays fixed for comparison.

```python exec
id: moving-the-bracket-1
import matplotlib.pyplot as plt

h = slider("h", -6, 6, value=3, id="h").value

xs = [step / 10 for step in range(-100, 101)]
fig, ax = plt.subplots()
ax.plot(xs, [x ** 2 + 1 for x in xs], color="grey", alpha=0.4, label="x^2 + 1")
ax.plot(xs, [(x - h) ** 2 + 1 for x in xs], label=f"(x - ({h}))^2 + 1")
ax.axvline(h, linestyle=":", color="black")
ax.plot([h], [1], "o")
ax.set_xlim(-10, 10)
ax.set_ylim(-1, 30)
ax.grid(alpha=0.3)
ax.legend()
print(f"h = {h}: the bracket is 0 when x = {h}")
```

At $h = -3$ the graph label shows `x - (-3)`. Subtracting a negative
number gives us $x + 3$. The printed line confirms that the
bracket is zero at $x = -3$.

**A challenge.** With $h = 4$, where will the moving curve meet
the fixed one? You could try another setting to check your method.

<details class="dl-answer"><summary>Where the curves meet</summary>

The vertices are at $(0, 1)$ and $(4, 1)$. Halfway across, at
$x = 2$, both curves have height $2^2 + 1 = 5$. They meet at
$(2, 5)$.

There’s one special setting. At $h = 0$ the two formulae are the
same, so the curves overlap everywhere.

</details>

## Two numbers, two jobs

In $(x - h)^2 + k$, the second slider lets us choose $k$, the
number we add after squaring. Before running this cell, we need to run
[the previous graph cell](#moving-the-bracket-ourselves) to load
the plotting tools called `plt`.

The first run shows the starting position. To check your prediction,
you can compare the coordinates printed under the sliders before
and after you move $k$.

```python exec
id: two-numbers-two-jobs-1
h = slider("h", -6, 6, value=2, id="h").value
k = slider("k", -10, 10, value=3, id="k").value

xs = [step / 10 for step in range(-100, 101)]
fig, ax = plt.subplots()
ax.plot(xs, [x ** 2 for x in xs], color="grey", alpha=0.4, label="x^2")
ax.plot(xs, [(x - h) ** 2 + k for x in xs], label=f"(x - ({h}))^2 + ({k})")
ax.plot([h], [k], "o")
ax.set_xlim(-10, 10)
ax.set_ylim(-12, 30)
ax.grid(alpha=0.3)
ax.legend()
print(f"turning point: x = {h}, y = {k}")
```

```predict
type: choice

The vertex starts at $(2, 3)$. How will it move if we keep $h = 2$ and change $k$ from 3 to $-5$?

- It moves down 8 and stays at the same $x$
  - From 3 down to zero is 3 units. From zero down to −5 is another 5.
- It moves down 5 and stays at the same $x$
  - The new height is −5. The starting height was 3. How far apart are those heights?
- It moves left 5 and stays at the same height
  - The bracket still reads x − 2. Which value of x makes the bracket zero?
- I am not sure yet
  - You can pause at k = 0 on the way to −5 and compare the three pairs of coordinates.
```

The vertex moves from $(2, 3)$ to $(2, -5)$, a drop of 8 units.
Every other point drops by 8 too. For any $x$, we calculate the
same square as before, then subtract 5 instead of adding 3.

### Your turn

Can you place the vertex at $(-4, 6)$? Before moving the sliders,
try writing a bracket that becomes zero when $x = -4$. The graph
label may show another way of writing the same bracket.

<details class="dl-answer"><summary>Checking both coordinates</summary>

We need $h = -4$ and $k = 6$. The formula is $(x - (-4))^2 + 6$,
or $(x + 4)^2 + 6$. Putting $-4$ in place of $x$ leaves $0^2 + 6$.

</details>

## A curve that keeps rising {#where-else-it-happens}

The graph of $y = x^3$ has no turning point. We can still track
a sideways shift by following the point where the curve crosses
the horizontal axis.

For a setting of your choice, where do you expect $(x - h)^3$
to cross that axis?

```python exec
id: where-else-it-happens-1
import matplotlib.pyplot as plt

h = slider("h", -3, 3, value=1, id="h").value

xs = [step / 10 for step in range(-40, 41)]
fig, ax = plt.subplots()
ax.plot(xs, [x ** 3 for x in xs], color="grey", alpha=0.4, label="x cubed")
ax.plot(xs, [(x - h) ** 3 for x in xs], label=f"(x - ({h})) cubed")
ax.axhline(0, color="black", linewidth=0.5)
ax.axvline(h, linestyle=":", color="black")
ax.set_ylim(-30, 30)
ax.grid(alpha=0.3)
ax.legend()
print(f"h = {h}: (x - h) cubed crosses 0 at x = {h}")
```

At $h = 1$, the curve crosses at $(1, 0)$ and keeps rising.
We can follow another height too. The original curve reaches 8
at $x = 2$. The new one reaches 8 at $x = 3$, because $3 - 1 = 2$.

We can follow any point this way. Suppose the original graph of
$y = f(x)$ passes through $(a, b)$. On the graph of $y = f(x - h)$,
we get the same height $b$ at $x = a + h$, because $(a + h) - h = a$.

So a positive $h$ shifts the graph to the right and a negative $h$
shifts the graph to the left.

## Where to read more

In the [Desmos graphing calculator](https://www.desmos.com/calculator)
you can plot both curves from the opening puzzle together. Try
replacing 3 in both brackets with the same number of your choice.
Where do the curves meet now?
