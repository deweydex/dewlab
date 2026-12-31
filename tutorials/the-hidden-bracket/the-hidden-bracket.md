---
title: "The fraction line: a closer look at v - u / a"
year: "2026-2027"
version: 2026.12.31.1
---

# The fraction line: a closer look at v - u / a

Can a formula with missing brackets give the right number?

A space probe is moving away from a station at 5 m/s. The probe fires
a thruster and gains 2 m/s every second until it reaches 13 m/s.
We can work out how long the thruster fired by counting the steps
from 5 to 13.

In [Rearranging formulae](tutorial:rearranging-formulae#the-same-formula-four-ways),
we used $t = \frac{v - u}{a}$. The change in speed is $v - u$ and
$a$ is the acceleration, the gain in speed each second. In Python
we wrote `(v - u) / a`.

## An experiment

The second `print` leaves out the brackets around `v - u`.
As you read the code, consider whether Python divides the whole
change in speed by `a` or just the starting speed `u`.

```python exec
id: an-experiment-1
v = 13     # final speed, m/s
u = 5      # starting speed, m/s
a = 2      # acceleration, m/s each second
print((v - u) / a)
print(v - u / a)
```

```predict
type: number

What number will appear on the second line of output?
```

The first line prints `4.0`. Four seconds of thrust take the speed
from 5 to 7, then 9, 11 and finally 13 m/s.

Without the brackets, Python
[divides before subtracting](tutorial:first-steps#a-few-more-things-python-can-do).
The second line gives $13 - 2.5$ and prints `10.5`.

We can spot the problem from the units too. Dividing a speed by an
acceleration gives a time, so `u / a` represents 2.5 seconds.
We can’t subtract seconds from a speed in metres per second.
Python only sees the numbers.

## When do the answers agree? {#what-the-line-does-under-each-idea}

The fraction line groups everything above it. In Python the brackets
tell us to find the change in speed first.

Let’s keep the same two speeds and vary the acceleration. Once you
run the cell, you can use the slider to look for a setting where
both lines print the same number.

```python exec
id: what-the-line-does-1
v = 13     # final speed, m/s
u = 5      # starting speed, m/s
a = slider("a", 1, 8, step=1, value=2, id="a").value

print("(v - u) / a =", (v - u) / a)
print("v - u / a   =", v - u / a)
```

You could pick any higher setting for a second test. One number
rises and the other falls. Which change makes sense for the time
needed to gain the same 8 m/s?

<details class="dl-answer"><summary>How one test can hide the missing brackets</summary>

At `a = 1` both lines give `8.0`. Dividing by 1 changes nothing,
whether we divide the difference $13 - 5$ or just the 5.

At `a = 8` the probe gains the full 8 m/s in one second. The first
result falls to `1.0`. The second rises to `12.375` because we’re
subtracting a smaller number from 13.

</details>

## Two more ways to check the brackets {#where-else-it-happens}

How would you write $\frac{v + u}{2}$ in Python? The mean of the
two speeds should lie between 5 and 13 m/s. You can try your
expression in the slider cell by adding a third `print` line.

<details class="dl-answer"><summary>Checking the mean against the two speeds</summary>

`print((v + u) / 2)` gives `9.0`, halfway between 5 and 13.
Without the inner brackets, `print(v + u / 2)` gives `15.5`, higher
than either speed.

</details>

A fraction line also groups everything **below** it. Which line
of Python would you use for $\frac{6}{2 \times 3}$?

```python exec
id: where-else-it-happens-1
print(6 / 2 * 3)
print(6 / (2 * 3))
```

Multiplication and division have equal priority in Python. On the
first line Python works from left to right, dividing 6 by 2 and
then multiplying by 3. The result is `9.0`.

On the second line the brackets group the whole divisor, $2 \times 3$.
Dividing 6 by 6 gives `1.0`.

## Where to read more

Python’s table of [operator precedence](https://docs.python.org/3/reference/expressions.html#operator-precedence)
shows which operations take priority. Operations on the same row
have equal priority.
