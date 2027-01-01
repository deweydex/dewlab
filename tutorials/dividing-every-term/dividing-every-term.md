---
title: "Dividing: a closer look at (2x + 6) / 2"
year: "2026-2027"
version: 2026.12.31.1
---

# Dividing: a closer look at (2x + 6) / 2

Which value of $x$ makes $2x + 6$ zero?
We’ll use your answer to check a step
in [Rearranging formulae](tutorial:rearranging-formulae#the-moves).

When we divide both sides of an equation by 2, one side might look
like $\frac{2x + 6}{2}$. Here are two ways we might try to simplify
the fraction.

**Idea A.** Halve $2x$ and keep the 6. We get $x + 6$.

**Idea B.** Halve both parts of the sum. We get $x + 3$.

## An experiment

The first calculation on each line halves the whole sum. The next
two show what ideas A and B give for the same $x$.

```python exec
id: an-experiment-1
for x in [0, 1, 5, 10]:
    print("x =", x, " (2x + 6) / 2 =", (2 * x + 6) / 2,
          " x + 6 =", x + 6, " x + 3 =", x + 3)
```

```predict
type: choice

Which expression will give the same number as (2x + 6) / 2 on all four lines?

- x + 6
  - Idea A halves the part with x and keeps the full 6.
- x + 3
  - Idea B takes half of the 6 as well as half of 2x.
- Neither
  - A single line where the numbers differ rules out a match on all four lines.
```

For $x = 5$, half of 16 is 8. Python prints `8.0` for the division
and `8` for $x + 3$. Both mean eight. In fact, $x + 3$ matches on
all four lines.

Idea A gives 11 when we expected 8. How far off is idea A on the
other three lines?

## Can we close the gap? {#what-the-line-under-the-fraction-does-under-each-idea}

The slider lets us try negative numbers too. Each **gap** is the
answer from one idea minus the result of halving the whole sum.
A gap of zero means the answers agree.

Once you run the cell, you can try your value of $x$ from the opening
puzzle. Half of zero is still zero. Which expression passes the test?

```python exec
id: what-the-line-under-the-fraction-does-under-each-idea-1
x = slider("x", -10, 10, step=1, value=5, id="x").value

direct = (2 * x + 6) / 2
print("x =", x)
print("(2x + 6) / 2 =", direct)
print("idea A, x + 6 =", x + 6, " gap from direct:", x + 6 - direct)
print("idea B, x + 3 =", x + 3, " gap from direct:", x + 3 - direct)
```

<details class="dl-answer"><summary>A value that makes the sum zero</summary>

At $x = -3$, the sum is $-6 + 6 = 0$. Idea B gives $-3 + 3 = 0$.
Idea A gives $-3 + 6 = 3$.

</details>

Could idea A work for a number we can’t try on the slider? We can settle the question by writing the sum
as two equal parts.

$$2x + 6 = (x + 3) + (x + 3)$$

Half the sum is $x + 3$ for **every** $x$. Idea A keeps an extra 3,
so changing $x$ can never close the gap.

We can also write the two equal parts as $2(x + 3)$. Now we can
cancel the two factors of 2 in $\frac{2(x + 3)}{2}$ because the 2
on top multiplies everything inside the brackets.

## A different gap {#where-else-it-happens}

This time we’re adding 4 instead of 6. Can you predict the gap
without calculating either answer?

```python exec
id: where-else-it-happens-1
print((6 + 4) / 2)
print(6 / 2 + 4)
```

The first line prints `5.0` and the second prints `7.0`. Keeping all
of the 4 instead of half leaves an extra 2.

To try subtraction, you could replace both `+` signs with `-`.
Which line will give the larger number now?

<details class="dl-answer"><summary>Checking the subtraction</summary>

Half of $6 - 4$ is 1. The second line gives $3 - 4 = -1$.
Subtracting the full 4 takes away 2 too much, so the second answer
is now **below** the first.

</details>

## Where to read more

[Eedi](https://eedi.com/) uses questions where the different answers
can help us work out how someone approached a problem.
