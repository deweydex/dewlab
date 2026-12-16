---
title: "Numbers a computer can hold"
year: "2026-2027"
version: 2026.12.16.1
covers:
  the-row-and-column-of-a-pixel:
    covers: [PDP-LO4]
    touches: [MIT-1.1]
  families-of-numbers:
    covers: [MIT-1.1]
  two-kinds-of-number-in-python:
    covers: [PDP-LO4, MIT-1.1]
  which-comes-first:
    covers: [PDP-LO4]
  powers-and-how-many-times:
    covers: [MIT-1.1]
  taking-a-number-apart:
    covers: [PDP-LO4]
---

# Numbers a computer can hold

A microwave timer has 150 seconds left. The display reads 2:30.
How does the timer get those three digits from a single number?

We can work it out with two questions. How many full minutes
fit into 150 seconds? How many seconds are left over? The same
two questions will help us find a pixel on a screen and pick
a digit out of a longer number.

Along the way we’ll see how Python stores numbers, how it decides
which part of a calculation to do first and how many patterns a
display can show. By the end we’ll have a function, `digit_at`,
that we can use again on the next page.

> **The space we’re in.** On paper we might write 2½ minutes.
> On a timer showing whole minutes and seconds, we’d write
> 2:30. Which numbers suit each job?

## Warm-up

```question
id: numbers-warm-up-1
type: fill-in-the-blank

Suppose we run `cups = 2`, then `water = cups * 250`. If we now
change `cups` to 3 with `cups = 3`, `print(water)` shows {500}.
```

```question
id: numbers-warm-up-2
type: multiple-choice
answer: 2

What does `print(3 * "7")` show?

- `21`
  - This is the result of `3 * 7`. What do the quotes change?
- `777`
  - The quotes make `"7"` a piece of text. Python repeats it three times.
- An error, because `"7"` is not a number.
  - Python can multiply text by a whole number. It uses that number
    as the count of how many copies to make.
```

## The row and column of a pixel

Imagine a screen just two pixels wide. Each tiny square of light is
a *pixel*. Let’s number them from left to right, starting with 0 in
the top left corner and continuing on the next row.

```text
 0  1
 2  3
 4  5
 6  7
```

We’ll number the rows and columns from 0 as well. That puts
pixel 7 in row 3, column 1.

Suppose all our program knows is the pixel number, 7, and the
width, 2. Which of the three calculations in the next *cell*{.term}
might give us the row? Which might give us the column?

```python exec
id: numbers-pixel-1
print(7 / 2)
print(7 // 2)
print(7 % 2)
```

Seven pixels come before pixel 7. Six of them fill three rows,
leaving one pixel to its left in the next row.

- `7 / 2` gives `3.5`. That’s how many rows the first seven
  pixels cover, including the half row.
- `7 // 2` gives `3`, the number of complete rows. We call this
  *floor division*. We divide, then round down to
  an integer. An exact integer stays as it is.
- `7 % 2` gives `1`, the *remainder*. That tells us how far
  along the next row to go. You may hear `%` called “modulo”
  or “mod”.

With this numbering system, `pixel // width` gives the row and
`pixel % width` gives the column. We can check by putting the
answer back together. Three rows of two pixels, plus one more,
give $3 \times 2 + 1 = 7$.

### Your turn

Later in this unit we draw digits on a grid 4 pixels wide and 7 pixels
tall. Its pixels are numbered from 0 to 27.

Which row and column would you expect for pixel 25? The cell
below still has the numbers for the first screen. You can change
both lines to check your prediction on the new grid.

```python exec
id: numbers-pixel-your-turn
print(7 // 2)
print(7 % 2)
```

## Families of numbers

For a row number we need 0, 1, 2 and so on. To say how much of
the screen we’ve filled we might need a fraction. In maths we
have *names*{.term} for the families of numbers we can draw on.

The *natural numbers*, written $\mathbb{N}$, are the counting
numbers. We include 0 here, though some books start at 1.
Adding or multiplying two natural numbers always gives another
natural number. What happens when we try $3 - 5$?

In [Four questions for any puzzle](tutorial:four-questions#the-same-move-in-a-different-space),
a lift could go down five floors from floor 3 if the building
had floors below ground. The *integers*, written $\mathbb{Z}$,
give us room for those floors. They include the negative whole
numbers, so $3 - 5 = -2$ has an answer here.

No integer doubles to make 7. For $7 \div 2$ we need the
*rational numbers*, written $\mathbb{Q}$. A rational number
is one we can write as an integer divided by a non-zero integer.
That includes $\frac{7}{2} = 3.5$ and $-\frac{1}{4}$. It also
includes every integer, since we can put it over 1.

The *real numbers*, written $\mathbb{R}$, include every point
on the number line. Some of these numbers are *irrational*.
We can’t write them as a fraction of two integers. Examples
include $\pi$ and $\sqrt{2}$, the positive number whose square
is 2.

| Family | What it adds | A calculation that takes us outside it |
|---|---|---|
| $\mathbb{N}$, natural numbers | 0, 1, 2, … | $3 - 5$ |
| $\mathbb{Z}$, integers | negative whole numbers | $7 \div 2$ |
| $\mathbb{Q}$, rational numbers | fractions such as $7/2$ | $\sqrt{2}$ |
| $\mathbb{R}$, real numbers | all remaining points on the line | $\sqrt{-1}$, which we’ll meet later |

Each family sits inside the next. The symbol $\subset$ means
“is a subset of”, so we can write the whole pattern in one line.

$$\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$$

```question
id: numbers-families-1
type: multiple-choice
answer: 2

What is the smallest family in which $3 - 5$ has an answer?

- $\mathbb{N}$, the natural numbers
  - The answer is −2, and no natural number is below 0.
- $\mathbb{Z}$, the integers
  - The integers include −2. The natural numbers stop at 0 as we count down.
- $\mathbb{Q}$, the rational numbers
  - We can write −2 as −2/1. It also belongs to the smaller family of integers.
- $\mathbb{R}$, the real numbers
  - We can mark −2 on the number line. Which smaller family already includes it?
```

```question
id: numbers-families-2
type: fill-in-the-blank

For each result, which is the smallest family **among the choices shown**?

The result of `7 // 2` belongs to the {integers|rational numbers|real numbers}.

The result of `7 / 2` belongs to the {rational numbers|integers|natural numbers}.
```

## Two kinds of number in Python

On paper, $2$ and $2.0$ name the same number. In Python the
*function*{.term} `type()` tells us how a value is stored. The
first four lines below show the types of two numbers and two
results. Will the last line display `2` or `2.0`?

```python exec
id: numbers-two-kinds-1
print(type(7))
print(type(3.5))
print(type(7 / 2))
print(type(7 // 2))
print(6 / 3)
```

An *int* is an integer, like `7` or `-2`. A *float* is a
floating-point number, like `3.5` or `2.0`. We can use a float
for a measurement that might include a fraction, even when the
particular value we have is a whole number.

Dividing two integers with `/` gives a float. That’s why the
last line shows `2.0`. Using `//` with two integers gives an int.

Which result would you trust to be exact, a product of three
nine-digit numbers or the sum of one tenth and two tenths?

```python exec
id: numbers-two-kinds-2
print(123456789 * 987654321 * 123456789)
print(0.1 + 0.2)
```

The product has 26 digits and every one is exact. Python can
use more memory as an integer grows. The computer’s available
memory still sets a limit.

The second result is `0.30000000000000004`. A float has limited
space for digits. Some values, such as `3.5`, fit exactly. For
others, including `0.1` and `0.2`, Python stores a nearby value.
Here the difference shows up in the sum. The next page looks at
why one tenth is so awkward to store.

## Which comes first

Let’s work backwards from row 6, column 1 on our four-pixel-wide
grid. Six full rows come before this row, then one more pixel
before ours. Which lines below will give us its pixel number?

```python exec
id: numbers-order-1
print(6 * 4 + 1)
print(1 + 6 * 4)
print((1 + 6) * 4)
```

The first two lines give `25`. The third gives `28`, just
outside a grid numbered 0 to 27.

One of our four questions was “What happens when?” It applies
even within a single line. In `1 + 6 * 4`, Python multiplies
6 by 4 first. In `(1 + 6) * 4`, the brackets group 1 and 6
so that Python adds them first.

You may know the *order of operations* as BIMDAS or BODMAS.
For the calculations on this page, we can read it in four stages.

1. Work out what’s inside the brackets.
2. Work out powers, which we’ll meet in the next section.
3. Multiply and divide, from left to right. This includes `//` and `%`.
4. Add and subtract, from left to right.

In `pixel = 6 * 4 + 1` the calculation `6 * 4 + 1` is an
*expression*. Python works it out to get one value. The symbols
`*` and `+` are *operators* that tell Python what to do. The
whole line is a *statement*, a complete instruction that gives
the result the name `pixel`.

### Your turn

A pixel’s brightness ranges from 0 to 255. We want the value
halfway between 255 and 136. Is the result of the next cell
even in that range?

Once you’ve checked, where could you put brackets to get the
midpoint of 195.5?

```python exec
id: numbers-order-your-turn
print(255 + 136 / 2)
```

## Powers, and how many times

Back to the microwave. On a *seven-segment display*, each
digit is made from seven bars of light. We call each bar a
*segment*. In the diagram they’re labelled a to g.

<img src="seven-segments.svg" alt="Three seven-segment digits. The first has its seven bars named: a at the top, b at the top right, c at the bottom right, d at the bottom, e at the bottom left, f at the top left, and g in the middle. The second shows the digit 1, with only b and c lit. The third shows the digit 8, with all seven bars lit.">

To show 1 we light b and c. For 8 we light all seven. How many
patterns could we make if we were free to switch any combination
of segments on or off, including leaving them all off?

One segment gives two possibilities. With a second segment
we get four patterns, since each of the first two can appear
with the new segment either off or on. Every extra segment
doubles the count.

For seven segments that gives
$2 \times 2 \times 2 \times 2 \times 2 \times 2 \times 2$.
We write this *power* as $2^7$, read as “two to the power of
seven”. The *base* is 2. The *exponent*, 7, tells us how many
copies of 2 we’ve multiplied together. In Python we write `2 ** 7`.

```python exec
id: numbers-powers-1
print(2 ** 7)
print(2 * 2 * 2 * 2 * 2 * 2 * 2)
print(2 ** 7 - 10)
```

The first two lines give 128. If we choose one pattern for
each digit from 0 to 9, that leaves 118 other patterns. What
else might you use one of them for?

<aside class="dl-note" id="numbers-note-hello">

**Words on a calculator.** On some seven-segment calculators,
the digits look like letters upside down. What can you read
if you turn `0.7734` upside down?

</aside>

What if we know how many patterns we need, and we’re choosing
how many lights to fit? For 128 patterns we can read the power
backwards. The *logarithm* gives the missing exponent.

$$\log_2 128 = 7 \quad \text{because} \quad 2^7 = 128$$

We read this as “log base 2 of 128 is 7”. How many lights
would give us at least 1,000 patterns? How about enough for
8 billion people to have a pattern each?

Python’s `math` *module* is a collection of mathematical tools.
The first line, `import math`, lets us use them. The cell then
uses `math.log2` to find the exponents for all three targets.

```python exec
id: numbers-powers-2
import math

print(math.log2(128))
print(math.log2(1000))
print(math.log2(8000000000))
```

The first result is `7.0`. The second is about 9.97. Nine
lights give $2^9 = 512$ patterns and ten give $2^{10} = 1024$.
Our target falls between those two powers. We need ten lights
because nine leave us short.

The last result is about 32.9, so 33 lights would be enough.
What if we wanted twice as many patterns again?

### Your turn

A four-digit display can show everything from 0000 to 9999.
How many different patterns of digits is that, including 0000?

You could write your answer as a power of 10 using `**` in
the cell below. How does your exponent compare with the
result of `math.log10(10000)`?

```python exec
id: numbers-powers-your-turn
import math

print(math.log10(10000))
```

## Taking a number apart

Suppose the number to display is 2026. Which digit belongs
in each position?

`2026 % 10` gives the last digit, 6. To reach the next digit,
`2026 // 10` removes the 6, leaving 202. Now `202 % 10` gives us
the 2 in the tens place. In what order will the four digits
appear when we run the cell?

```python exec
id: numbers-digits-1
print(2026 % 10)
print(2026 // 10 % 10)
print(2026 // 100 % 10)
print(2026 // 1000 % 10)
```

The output runs from right to left through the number, giving
6, 2, 0, 2. Let’s call the rightmost place 0. To reach place 3,
we need to remove three digits, so we divide by $10^3 = 1000$
using `//`. That leaves us with `2`.

In `2026 // 10 ** 3 % 10`, Python works out the power first,
then the floor division, then the remainder. For place 0 we’d
divide by $10^0 = 1$, which leaves all the digits in place.

On the last page we used a function to print steps. This time
we want a function to pass a digit back so the rest of the
program can use it. We’ll work with whole numbers from 0 upwards.

```python exec
id: numbers-digits-2
def last_digit(number):
    """Give the last digit of a whole number."""
    return number % 10

print(last_digit(2026))
print(last_digit(7))
```

When Python reaches `return`, it passes the result back to
the code that called the function. Here `last_digit(2026)`
returns 6. The outer `print` then displays that value.

`def` and `return` are *keywords*. Python reserves them for
these jobs, so we can’t use them as names. The text between
triple quotes is a *docstring*. It sets out the function’s
promise for anyone reading the code.

How could we check that promise? In the next cell, `==` asks
whether two values are equal. Each `assert` checks one example.
If the two values agree, Python moves on to the next line.

```python exec
id: numbers-digits-3
assert last_digit(2026) == 6
assert last_digit(7) == 7
print("last_digit keeps its promise.")
```

The message appears only when both checks pass. Notice the
two equals signs in each check. A single `=` gives a value a
name, as in `pixel = 25`.

The next test deliberately expects the wrong digit. Which part
of the line would you change to make it pass?

```python exec
id: numbers-digits-4
assert last_digit(2026) == 2
```

Python stops with an `AssertionError`. The result and the
expected value disagree. Here the function returned the correct
digit, 6. It’s the test that needs changing.

### Your turn: your first toolkit tool

We can now return to the timer. With 1,234 seconds left,
`1234 // 60` gives 20 full minutes and `1234 % 60` gives
34 seconds left over.

In *base 60*, each place is worth 60 times the one to its
right. Counting from the right, the first three places stand
for seconds, minutes and hours. For a time under an hour we
only need the first two.

<aside class="dl-note" id="numbers-note-sixty">

**Why sixty?** Mathematicians in ancient Mesopotamia, in what is now
Iraq, wrote numbers in base 60 about four thousand years ago.
Astronomers kept using it, and our 60 minutes in an hour come from that
tradition.

</aside>

Let’s write `digit_at`, the first function in your *toolkit*.
Later pages can use the functions you build here.

The *parameter*{.term} `base` has a *default value* of 10.
That lets us use the same function for two different jobs.

- `digit_at(2026, 3)` asks for the thousands digit of 2026.
- `digit_at(1234, 1, 60)` asks for the minutes in 1,234 seconds.

In the next cell, replace `...` with a line beginning with
`return`. How could you adapt `2026 // 10 ** 3 % 10` so the
caller can choose the number, the place and the base?

```python exec
id: numbers-toolkit
toolkit: yes
def digit_at(number, place, base=10):
    """Give the digit of a whole number in one place.

    number is a whole number, 0 or more. place counts from 0 on the
    right: place 0 is the ones, place 1 the tens, and so on. base is how
    many digits the counting uses: 10 unless you say otherwise, or 60
    for minutes and seconds.
    """
    ...
```

```python toolkit-reference
for: numbers-toolkit
def digit_at(number, place, base=10):
    """Give the digit of a whole number in one place.

    number is a whole number, 0 or more. place counts from 0 on the
    right: place 0 is the ones, place 1 the tens, and so on. base is how
    many digits the counting uses: 10 unless you say otherwise, or 60
    for minutes and seconds.
    """
    return number // base ** place % base
```

The comparison table runs the same calls on your function and
on a reference version. If a row differs, you can try that call
on its own. What would you expect for place 4 of a number with
only four digits?

```inputs
for: numbers-toolkit
digit_at(2026, 0)
digit_at(2026, 3)
digit_at(2026, 4)
digit_at(1234, 0, 60)    # 1234 seconds: the seconds
digit_at(1234, 1, 60)    # 1234 seconds: the minutes
```

```solution
for: numbers-toolkit
def digit_at(number, place, base=10):
    """Give the digit of a whole number in one place.

    number is a whole number, 0 or more. place counts from 0 on the
    right: place 0 is the ones, place 1 the tens, and so on. base is how
    many digits the counting uses: 10 unless you say otherwise, or 60
    for minutes and seconds.
    """
    return number // base ** place % base
```

```hint
for: numbers-toolkit
after: 3 runs
You could add `print(digit_at(2026, 0))` below the function,
starting at the left margin. Does it give you the final digit?
```

```hint
for: numbers-toolkit
after: 8 runs
title: some steps
1. The digit in place 3 of 2026 was `2026 // 10 ** 3 % 10`.
2. In the function, the number is `number`, the place is `place`, and
   10 is `base`.
3. Put those names where the numbers were, after `return`.

What happens if you divide 2026 by 10,000 using `//`?
```

We can now give our timer a number of seconds as *input* and
read the minutes and seconds as *output*. The cell uses your
`digit_at`, so you’ll need to run your function first.

When `input()` asks for a time, try `150` from the opening
example. For this two-place timer we’ll use whole numbers
from 0 to 3,599.

```python exec
id: numbers-toolkit-input
seconds = int(input("How many seconds? "))
print(digit_at(seconds, 1, 60), "minutes and", digit_at(seconds, 0, 60), "seconds")
```

`input()` returns the text you typed as a *string*{.term}.
`int()` turns the text `"150"` into the number 150.

At 3,600 seconds a full hour has passed. Both the minutes
and seconds are back at zero. What extra call to `digit_at`
would let the timer show the hour as well?

<details class="dl-why"><summary>Why this way?</summary>

I wanted a reason to ask for a logarithm. When we can choose
how many lights go on a display, the question comes from
the design itself. How many lights will give us enough patterns?

The answer Python gives is an exponent. Deciding what to do
with 9.97 when we have to buy whole lights is our part of the
problem. On the next page the lights become bits, and we’ll
have a reason to ask the same question again.

</details>

## Four questions, looking back

| The question | On this page |
|---|---|
| What is named here? | A pixel has a row and a column. Each segment has a letter. |
| What is promised? | `digit_at` returns the digit in the place we ask for. An `assert` checks one case. |
| What happens when? | In `number // base ** place % base` the power comes first, then `//`, then `%`. |
| What does this space let us do? | A fraction can describe how much of a row is full. A row number needs to be a whole number. |

## What we have now

| Term | What it means |
|---|---|
| `/`, `//`, `%` | division, floor division (rounding down) and remainder |
| $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$ | natural numbers, integers, rational numbers, real numbers |
| `int`, `float` | an exact integer and a floating-point number with limited precision |
| order of operations | brackets, powers, multiplication and division, addition and subtraction |
| expression, operator, statement | a calculation with a value, a symbol such as `+`, a complete instruction |
| power, `**` | $2^7$ is a product of seven copies of 2 |
| logarithm | the missing exponent, as in $\log_2 128 = 7$ because $2^7 = 128$ |
| `return`, docstring, `assert` | pass back a value, describe a promise, check a claim |
| `digit_at(number, place, base=10)` | picks out one digit, counting places from 0 on the right |

## Where to read more

Stand-up Maths (2019). *Why didn't GPS crash?*
<https://www.youtube.com/watch?v=iyz7dSnZItw>. GPS counts weeks with only
ten bits, so every 1024 weeks the count returns to zero. Matt Parker
explains what happened when it did, in 2019. Twelve minutes.
