---
title: "How a computer stores a number"
context_for:
  - numbers-a-computer-can-hold
  - everything-is-ones-and-zeros
  - running-a-formula-backwards
  - does-it-work
year: "2026-2027"
version: 2026.12.30.1
---

# How a computer stores a number

A flash of light starts one second into an experiment. Could a
computer store the duration of the flash but give us exactly the
same time for the start and the end?

Let’s try a model clock. We’ll record the time in seconds using
a Python `float`. Each float has room for a limited number of
binary digits. The gaps between the values we can store also
explain a puzzle from
[Everything is ones and zeros](tutorial:everything-is-ones-and-zeros#why-01-02-is-not-03).
When Python prints `0.30000000000000004` for `0.1 + 0.2`, where
does the last 4 come from?

You can follow the calculation from a third to a tenth below,
or go straight to [Reading e-16](#reading-e-16) to try the clock experiment.

## A third, in four digits

Suppose we have room for four places after the decimal point.
One third is $0.3333\ldots$, with the threes continuing forever.
We write `0.3333`. If we add three of these shortened numbers,
how close will we get to 1?

```python exec
id: stores-a-third
third = 0.3333
print(third + third + third)
```

Python prints `0.9999`. On paper, three lots of 0.3333 fall short
of 1 by one ten-thousandth.
The difference between an exact value and its rounded version
is a *rounding error*.

We chose the four-place limit ourselves. Try changing `0.3333`
to `1 / 3` and running the cell again. Does the sum tell us
whether Python stored a third exactly?

<details class="dl-answer"><summary>What the sum tells us</summary>

This time the sum prints as `1.0`. Python still has to round
a third to store it in binary. The final addition lands halfway
between two available values and rounds to 1. We’ll see how
Python settles a tie when we add tenths.

</details>

## What Python really keeps for 0.1

After the binary point the columns are worth a half, a quarter,
an eighth and so on. We can make three quarters with a half and
a quarter. For one tenth we’d need a repeating pattern of bits.

A **bit** is a binary digit, 0 or 1. In Dewlab, Python uses 64 bits
to represent a float. Some of those bits tell us where the binary
point goes. For numbers like `0.1` we get 53 significant binary
digits, roughly 16 significant decimal digits. We count from the
first non-zero digit, wherever the point happens to be.

For a finite float, `.as_integer_ratio()` gives the exact fraction
Python stored as a pair of integers.
The top number comes first.
You might start by predicting the pair for `0.75`. When you run
the cell, look for a number that appears on both of the first
two lines.

```python exec
id: stores-the-real-tenth
print((0.1).as_integer_ratio())
print(2 ** 55)
print((0.75).as_integer_ratio())
```

The last line gives `(3, 4)`. Python can store three quarters exactly.
The first line gives us a much larger pair. Written as a fraction,
the stored value of `0.1` is

$$\frac{3602879701896397}{36028797018963968}.$$

The number on the bottom matches the second line, $2^{55}$.
Every finite float can be written as a fraction with a power of 2
on the bottom. For this particular fraction we can tell which way
Python rounded without doing any division.

<details class="dl-hint"><summary>Is the fraction above or below a tenth?</summary>

Imagine ten copies. If the fraction were exactly one tenth,
ten times the top number would equal the bottom number.
Look at the last two digits of each result.

</details>

<details class="dl-answer"><summary>Ten copies of the fraction</summary>

Ten times the top number ends in 70. The bottom number ends in
68, and all the earlier digits match. So the stored fraction is
slightly **above** one tenth. We’ve compared the integers on paper.
Multiplying `0.1` by 10 in Python would round the result again.

</details>

## Why 0.1 + 0.2 lands on a neighbour

`format` with `".30f"` shows 30 places after the decimal point.
Changing the display gives us a closer look at the same stored
values. Will the last two lines look alike?

```python exec
id: stores-three-neighbours
print(format(0.1, ".30f"))
print(format(0.2, ".30f"))
print(format(0.1 + 0.2, ".30f"))
print(format(0.3, ".30f"))
```

The first two lines show values just above one tenth and two tenths.
Now compare the last two lines.

- The sum starts with `0.30000000000000004`.
- The value stored for `0.3` starts with `0.29999999999999998`.

These are neighbours. There’s no float between them. The exact
sum of the first two stored values falls **halfway** between the
neighbours, so the addition needs a way to break the tie.

<details class="dl-answer"><summary>How Python settles a tie</summary>

On a tie, the rule here is to choose the neighbour whose last
stored binary digit is 0. We can see which one wins using whole
numbers.

Measure the two neighbours in units of $1/2^{55}$, using the
bottom number we found for `0.1`. The sum needs one more binary
digit than we have room for. The two nearest counts we can store
are two units apart.

| Value | Number of units |
|---|---:|
| Lower neighbour | `10808639105689190` |
| Exact sum of the two stored values | `10808639105689191` |
| Upper neighbour | `10808639105689192` |

You can check the middle row by tripling the top number of the
fraction for `0.1`. The float for `0.2` is exactly twice as large.

Count the units in pairs. The lower neighbour has an odd number
of pairs and the upper one has an even number. An even count
written in binary ends in 0, so the upper neighbour wins.

</details>

Why do we see a 4 when we print the sum in the usual way? Python
looks for a short decimal that would give us the same float if we
typed the number back in. `0.3` would take us to the lower neighbour.
`0.30000000000000004` takes us to the upper one.

## Reading e-16

Back to the flash of light. Suppose the flash lasts `1e-16` seconds.
The `e` in this *scientific notation* means “times ten to the power
of”, so `1e-16` means $1 \times 10^{-16}$. That’s 100 **attoseconds**.
One attosecond is $10^{-18}$ seconds.

Physicists use [pulses of light on this scale](https://www.nobelprize.org/uploads/2023/10/press-physicsprize2023.pdf)
to study electrons. Our clock is a model. We’ll assume we know
the duration and see what happens when we add it to the start time.

The first line asks whether the end time equals the start time.
The second tries a flash ten times as long. Predict the two
answers before running the cell. The third line measures the gap
between the neighbours from the addition puzzle.

```python exec
id: stores-e-minus-16
print(1 + 1e-16 == 1)
print(1 + 1e-15 == 1)
print((0.1 + 0.2) - 0.3)
```

The first two results are `True` and `False`. From 1 second to
the next float above 1, the gap is about $2.22 \times 10^{-16}$
seconds. The shorter flash takes us less than halfway across
the gap, so the end time rounds back to 1. The longer flash
takes us past the halfway mark.

What if the short flash **ends** at 1 second? In the first line,
change `1 + 1e-16` to `1 - 1e-16`. Will the two times still match?

<details class="dl-answer"><summary>A closer neighbour below 1</summary>

The comparison now gives `False`. The calculated start time is
`0.9999999999999999`. The gap immediately below 1 is half the
size of the gap immediately above 1. Subtracting the same
duration takes us closer to the number below 1 than to 1 itself.

We could keep the duration separately, or count time from the
start of the flash. The choice of where to put zero can change
which time differences survive.

</details>

The last line prints `5.551115123125783e-17`, the gap between the
two neighbours near `0.3`. Here we expected zero because the exact
fractions add up to three tenths. In the clock experiment we gave
the flash a genuinely tiny duration. The exponent alone can’t
tell us which kind of number we’re looking at.

## The square root of 2

A square with side 1 has a diagonal of length $\sqrt{2}$.
Halfway along the diagonal we’ve travelled $\sqrt{2}/2$.
Squaring that length gives $2/4$, exactly a half.

We call $\sqrt{2}$ *irrational* because no fraction of two integers
can equal $\sqrt{2}$. So no finite float can hold the exact length.
[Numbers a computer can hold](tutorial:numbers-a-computer-can-hold#families-of-numbers)
explores where irrational numbers fit among the number families.

The cell prints the half-diagonal, its square and the difference
between the square and 0.5. What do you expect on the last line?

```python exec
id: stores-root-two
import math

half_root_two = math.sqrt(2) / 2
print(half_root_two)
print(half_root_two ** 2)
print(half_root_two ** 2 - 0.5)
```

The middle line gives `0.5000000000000001`, the next float above
0.5. The last line tells us how far above, about $1.11 \times 10^{-16}$.
We can use this difference and the smaller gap near `0.3` to test
one rule for deciding when two numbers are close enough.

## How big can a number be?

`10 ** 400` is an integer, a 1 followed by 400 zeros. Python can
use more memory as an integer grows. There’s no fixed number of
digits for an `int`, though the computer can run out of memory.

A float has a fixed budget of 64 bits. One bit records the sign,
11 bits encode the scale and 52 store the fraction part. For
ordinary values such as `0.1` the leading binary 1 is understood,
giving us the 53 significant binary digits we met earlier.

The largest finite float here is just under $1.8 \times 10^{308}$.
The first line checks whether the integer is positive. The next
two start with a float near the limit. What will multiplying by
10 do?

```python exec
id: stores-running-out
print(10 ** 400 > 0)
print(1e308)
print(1e308 * 10)
```

Python prints `True`, `1e+308` and `inf`. The last calculation
has gone beyond the finite range, an *overflow*. Here `inf`
stands for positive infinity. Other operations can signal overflow
differently. For example, `2.0 ** 1024` raises `OverflowError`.

## When rounding errors add up

Suppose a clock ticks three times per second. We could count the
ticks and divide by 3 when we need the time. Or we could use our
first approximation and allow `0.3333` seconds for each tick.

After 30,000 ticks, how far apart would the two readings be?
You can work from the first cell’s result of `0.9999` seconds
for every three ticks.

<details class="dl-answer"><summary>Comparing the two clocks</summary>

There are 10,000 groups of three ticks. Each group loses 0.0001
seconds, so the second method gives 9,999 seconds instead of
10,000. The clock ticked at the right rate. We lost a second
when we converted the count to a time using a rounded value.

</details>

A conversion error also mattered in a very different clock.
In 1991 a Patriot system at Dhahran failed to track an incoming
missile. The missile struck a barracks and killed 28 people.
The [investigation](https://www.gao.gov/assets/imtec-92-26.pdf)
describes how the system counted tenths of a second as integers
but lost precision when converting the count to seconds.
The longer the system ran, the larger the timing error became.

## So what do we do? Close enough

For a count of ticks we might need an exact match. For two
estimates of a length we might accept a small difference.
The largest difference we agree to accept is our **tolerance**.

In the last cell, `==` tests equality. The next two lines use
`abs` to find the size of each difference, whichever value is
larger. The `<=` test accepts a difference up to and including
the tolerance. [Does it work?](tutorial:does-it-work#close-enough)
uses this idea in the function `close_enough`.

The last line needs `half_root_two`. If you skipped the cell in
[The square root of 2](#the-square-root-of-2), run that cell first.
With a tolerance of `1e-9`, one billionth, which comparisons
will print `True`?

```python exec
id: stores-close-enough
tolerance = 1e-9

print(0.1 + 0.2 == 0.3)
print(abs((0.1 + 0.2) - 0.3) <= tolerance)
print(abs(half_root_two ** 2 - 0.5) <= tolerance)
```

The results are `False`, `True` and `True`. Now try to find a
tolerance that accepts the sum of the tenths but rejects the
squared half-diagonal. You can use the gaps we measured earlier.

<details class="dl-hint"><summary>Putting the gaps on the same scale</summary>

The smaller gap is about $0.56 \times 10^{-16}$. The larger one
is about $1.11 \times 10^{-16}$. Choose a number between them.

</details>

<details class="dl-answer"><summary>One possible boundary</summary>

With `tolerance = 1e-16` the results are `False`, `True` and
`False`. Changing the tolerance changes the decision. Both
calculations still produce the same numbers as before.

</details>

A tolerance only makes sense alongside the units and the purpose
of a comparison. A billionth of a second would hide the entire
flash. How would you record the start and end times if you
needed to measure the duration in attoseconds?

<details class="dl-answer"><summary>Changing the unit</summary>

We could count whole attoseconds from the start of the experiment.
The flash begins at $10^{18}$ and ends at $10^{18} + 100$. With
Python integers the difference is exactly 100. We’d need to start
with the original timing information. Changing units after both
times have rounded to 1 can’t bring the missing interval back.

</details>

## Where to read more

The [Python tutorial on floating-point arithmetic](https://docs.python.org/3/tutorial/floatingpoint.html)
explores the stored value of a tenth and ways of comparing results.

For an exact tenth, Python’s [fractions module](https://docs.python.org/3/library/fractions.html)
offers `Fraction(1, 10)` after `from fractions import Fraction`.
`Fraction(0.1)` gives the exact fraction for the float we saw
earlier. Try comparing the two fractions. Which is larger?

David Goldberg’s *What Every Computer Scientist Should Know About
Floating-Point Arithmetic* (1991) goes further into rounding and
the gaps between representable numbers.

The video [How Floating-Point Numbers Are Represented](https://www.youtube.com/watch?v=bbkcEiUjehk)
shows how the sign, digits and power of two fit together.
