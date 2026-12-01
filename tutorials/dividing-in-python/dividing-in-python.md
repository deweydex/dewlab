---
title: "Dividing: a closer look at //, / and 0.1"
year: "2026-2027"
version: 2026.11.30.1
---

# Dividing: a closer look at //, / and 0.1

In [Algorithms, pseudocode and your first Python](tutorial:first-steps#a-few-more-things-python-can-do),
`17 // 5` gave 3: the number of whole fives in 17. With positive numbers, removing the part after the decimal point gives
the same answer as rounding down. Which of these operations does Python
actually perform?

**Idea A.** `//` divides, then removes everything after the decimal point.
`7 / 2` is 3.5, so `7 // 2` is 3.

**Idea B.** `//` divides, then rounds down to the greatest whole number less than or equal to
the answer. 3.5 rounds down to 3.

For 7 and 2, both ideas give 3. We need a case where they give different
answers.

## An experiment

Negative numbers give us a way to distinguish the two ideas. The expression
`-7 / 2` gives -3.5. Removing the decimal part would give -3; rounding down
on the number line would give -4. Which result do you expect from the
second line of the cell below?

```python exec
id: an-experiment-1
print(-7 / 2)
print(-7 // 2)
```

```predict
type: number

What will the last line print?
```

The second line displays -4, as idea B predicts. On a number line, rounding
down means moving towards smaller numbers (to the left). For a negative
number such as -3.5, that means moving further from zero.

The cell above gives us a way to test other divisions. Can you find:

- A case where `//` agrees with removing the decimal part?
- A case where the two operations give different answers?

What distinguishes the two cases?

<details class="dl-answer"><summary>how floor division rounds</summary>

For a positive quotient, rounding down and truncating towards zero give
the same integer: `7 // 2` is 3. A negative, non-integer quotient reveals
the difference: `-7 // 2` is -4, whereas truncating -3.5 gives -3. When
the quotient is already an integer, neither operation changes its value:
`-8 // 2` is -4.

</details>

## What each idea does

Both ideas can be understood as operations on the mathematical quotient.
Idea A moves towards zero by removing the fractional part: 3.5 becomes 3,
and -3.5 becomes -3. Idea B moves towards smaller values, leaving whole
numbers unchanged: 3.5 becomes 3, and -3.5 becomes -4.

For a positive number, "towards zero" and "to the left" are the same
direction, so the two ideas give the same answer. For a negative number
that is not whole, they are opposite directions, and the answers differ by 1.

In the next cell, the slider varies the numerator (`top`) while the
denominator (`bottom`) stays at 4. We can compare ordinary division,
removing the fractional part with `int()`, and floor division with `//`.

```python exec
id: what-each-idea-does-1
top = slider("top", -20, 20, step=1, value=-7, id="top").value
bottom = 4

answer = top / bottom
cut_off = int(answer)
rounded_down = top // bottom

print("top / bottom       =", answer)
print("idea A (cut off)   =", cut_off)
print("idea B (round down) =", rounded_down)
print("top // bottom      =", top // bottom)
```

As we explore negative values of `top` with the slider above, when do the
results for idea A and idea B differ? Which line matches `//` every time?

Python's rule also fits with `%`. `-7 // 2` is -4 and `-7 % 2` is 1, and
$-4 \times 2 + 1 = -7$, the number we started with. Multiplying the quotient by the divisor and adding the remainder reconstructs
the original number. With a positive divisor, Python's remainder is always
zero or positive. With idea A, `-7` would split into -3 and a
remainder of -1.

## Where else it happens

Decimal arithmetic gives us another opportunity to compare an expectation
with Python's behaviour. Do you expect the two lines in the following cell
to display the same number?

```python exec
id: where-else-it-happens-1
print(0.1 * 3)
print(0.3)
```

```predict
type: choice

Will the two lines be the same?

- Yes
  - Three tenths are 0.3.
- No
```

The first line displays 0.30000000000000004; the second displays 0.3.
Python's usual floating-point format represents numbers using binary.
Just as one third has an endlessly repeating decimal representation
(0.333…), one tenth has an endlessly repeating binary representation.
Python stores a nearby representable value instead. The approximation and
the rounding involved in multiplication explain the difference between the
two displayed results.

So two calculations that should give the same decimal can differ in the
last few digits. Later pages compare *floats*{.term} by asking whether they are
close, not whether they are exactly the same.

## Where to read more

The Python tutorial has a short page on why 0.1 is not exact:
[Floating-point arithmetic: issues and limitations](https://docs.python.org/3/tutorial/floatingpoint.html).
