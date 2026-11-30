---
title: "Algorithms, pseudocode and your first Python — Practice"
practice_for: first-steps
year: "2026-2027"
version: 2026.10.10.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Algorithms, pseudocode and your first Python — Practice

These problems revisit operators, `print()`, *algorithms*{.term} and
*pseudocode*{.term}. We can use each small program to investigate an
idea: predict a result, compare it with Python's output and work out
why the two agree or differ. Some questions invite us to invent a new
example or consider what happens at a boundary.

## 1. Which comes first

```python exec
id: which-comes-first-1
print(20 - 6 / 3)
```

```predict
type: number
tolerance: 0.01

What will it print?
```

We can compare `9 + 4 * 2`, `(9 + 4) * 2` and `(20 - 6) / 3` in the
*cell*{.term}. How do the brackets change the calculation? Could we
invent two expressions with the same numbers and operators but different
results because of where the brackets go?

<details class="dl-answer"><summary>answer</summary>

`20 - 6 / 3` is 18.0. The division happens first, 6 / 3 is 2.0, and 20 −
2.0 is 18.0. The others are 17, 26 and 4.666…

Multiplication and division happen before addition and subtraction, unless
brackets say otherwise. For ordinary integer operands, `/` returns a floating-point result,
even when the mathematical answer is a whole number.

</details>

## 2. Hours and minutes

A film is 143 minutes long. How could we display that duration in whole
hours and remaining minutes? Our result should also work for a film of
exactly 120 minutes, or a short film of 45 minutes. What would each give?

```python exec
id: hours-and-minutes-1
# How many whole hours in 143 minutes, and how many minutes left over?

```

```hint
There are 60 minutes in an hour. Which operator counts the whole 60s, and
which gives what is left?
```

```solution
print(143 // 60, "hours and", 143 % 60, "minutes")
---
2 hours and 23 minutes. This pair comes up all the time: `//` counts how
many whole ones there are, and `%` gives what is left over. A comma between
the pieces inside `print()` puts a space between them.
```

## 3. When it does not fit at all

```python exec
id: when-it-does-not-fit-1
print(5 // 17)
```

```predict
type: number

What will it print?
```

What would `5 % 17` give? We can compare the quotient and remainder
for 5, 17 and 18 divided by 17. How do the two results change as we
cross the boundary?

<details class="dl-answer"><summary>answer</summary>

`5 // 17` is 0, and `5 % 17` is 5. Seventeen does not go into 5 at all, so
the whole part is 0, and *all* of the 5 is left over.

</details>

## 4. A remainder below zero

```python exec
id: a-remainder-below-zero-1
print(-7 % 3)
```

```predict
type: number

What will it print?
```

<details class="dl-answer"><summary>why</summary>

It prints 2, not −1.

For integers in Python and a nonzero divisor, the result of `%` has
the sign of the divisor or is zero. Python ensures that
`(a // b) * b + (a % b)` equals `a`.
And `-7 // 3` is −3, not −2, because `//` rounds down, and down from −2.33
is −3. So (−3 × 3) + 2 = −7.

Other programming languages do not all agree with Python about this. It is
worth knowing before you move code from one language to another.

</details>

## 5. Powers

The operator `**` expresses powers. Before comparing our predictions
with the cell, what do `2 ** 10`, `10 ** 2`, `2 ** 0.5` and `2 ** -1`
mean? Which could we check by multiplying the result by itself or by
the original base?

```python exec
id: powers-1
print(2 ** 10)
```

<details class="dl-answer"><summary>answer</summary>

They give 1024, 100, 1.4142… and 0.5. For positive real bases, a power of 0.5 is a square root, and a
negative exponent gives the reciprocal of the corresponding positive
power. Both are main ideas of
[Number types, powers and logarithms](tutorial:numbers-and-their-families),
and you meet them early here.

</details>

## 6. Powers of powers

```python exec
id: powers-of-powers-1
print(2 ** 3 ** 2)
```

```predict
Will it print 64 or 512?

- 64
  - This calculates `2 ** 3` first, then squares it.
- 512
  - This calculates `3 ** 2` first, then raises 2 to that.
```

<details class="dl-answer"><summary>why</summary>

Powers group from the right, so Python reads this as `2 ** (3 ** 2)`, which
is `2 ** 9`. Unlike consecutive subtraction or division, exponentiation groups
from the right. Parentheses can make the intended grouping explicit.
What would `(2 ** 3) ** 2` produce?

</details>

## 7. Text, or a sum

```python exec
id: text-or-a-sum-1
print("5 + 3")
```

```predict
What will it print?

- 8
  - Python calculates a sum when it sees one without quotes.
- 5 + 3
  - Inside quotes, the plus sign is just a character in the text.
```

<details class="dl-answer"><summary>why</summary>

Quotes mean "this is text, so do not calculate it". Without quotes,
`print(5 + 3)` prints 8. With them, Python has a piece of writing that
happens to contain a plus sign.

</details>

## 8. Let Python do the sum

Could we combine text and a calculation in a single `print()` call?
The desired output is `The answer is 42`, with the number produced by
`6 * 7`. How would the result change if we replaced 7 with 8?

```python exec
id: let-python-work-it-out-1

```

```solution
print("The answer is", 6 * 7)
---
A comma between the pieces inside `print()` puts a space between them in
the output.
[Variables, data types and text](tutorial:storing-and-computing) shows
another way, which joins pieces of text with `+`.
```

## 9. Hidden lines

```python exec
id: hidden-lines-1
# print("first")
print("second")  # print("third")
```

```predict
What will it print?

- first, second and third
  - Each of the three prints runs.
- second and third
  - The first line starts with #, so it does not run.
- second
  - A # outside a string begins a comment that continues to the end of the line.
```

## 10. A toast algorithm

Here is an algorithm for making toast. Where would a machine get stuck
following it?

```
1. Put bread in the toaster
2. Wait
3. Take out the toast
```

<details class="dl-answer"><summary>one good answer</summary>

Step 2 leaves the stopping condition unspecified. A machine could
follow a rule such as "while the toaster has not popped, wait" if it
can detect that event. A complete design would also consider what to
do if the toaster never pops. When we write a *loop*{.term}, we need to
consider when and how it should stop.

Something else is missing too: nobody switches the toaster on.

</details>

## 11. The largest number

Imagine being shown the numbers of a non-empty list one at a time.
Could we describe an algorithm in numbered steps for finding the
largest? How much information would we need to remember as we go?
A list consisting entirely of negative numbers would be a useful test.

<details class="dl-answer"><summary>one good answer</summary>

```
1. Look at the first number and remember it as the largest so far
2. For each number after it:
3.     If it is bigger than the largest so far, remember it instead
4. The largest so far is the answer
```

Because you can see only one number at a time, you have to remember one
number as you go, the "largest so far". That is a variable, which the
next page explains. Python's own `max()` provides this operation. Starting with the first
number rather than zero also lets our algorithm work on lists of
negative numbers.

</details>

## 12. Two ways to make tea

Two algorithms both make tea. One boils the kettle, then gets a cup. The
other gets a cup, then boils the kettle. Are they the same algorithm?

<details class="dl-answer"><summary>one good answer</summary>

These are different sequences of steps that can produce the same result.
If one step depends on the result of another, the order matters. Other
steps may be independent. For instance, getting a cup can overlap with
waiting for the water to boil. Concurrency is a way of organising tasks
so that their progress can overlap. Which other steps in making tea
could happen independently?

</details>

## 13. From a plan to Python

The plans below describe a calculation in stages. Could we express each
stage in Python, using names for the values we want to remember, as we
did with `width` and `height` in the tutorial? Once our first example
works, we can test other starting values to see whether the plan is general.

<div class="dl-world" data-world="secret-messages">

Number the letters from 0: A is 0, B is 1, and so on, up to Z, which is 25.
This plan moves a letter five places along the alphabet, going back to A
after Z. It is the main step of a secret code called a Caesar shift.

```
SET the letter to 23, which is X
ADD 5 to move it along
FIND the remainder after dividing by 26, so it goes back round after Z
DISPLAY the new letter's number
```

```python exec
id: from-a-plan-to-python-1--secret-messages
# One line of Python under each step of the plan

```

```solution
letter = 23
moved = letter + 5
moved = moved % 26
print(moved)
---
It prints 2, which is C: X moves on to Y, Z, then round to A, B and C. The
remainder is what makes the alphabet go round like a clock. What shift
would bring X back to X?
```

</div>

<div class="dl-world" data-world="pixel-art">

Number the pixels along a row from 0. In a row 800 pixels wide, the first
pixel is 0 and the last is 799. This plan moves a dot 30 pixels to the right
along the row, going back to the left edge after the right edge. It is the
way a game character leaves one side of the screen and comes in at the other.

```
SET the position to 790
ADD 30 to move the dot along
FIND the remainder after dividing by 800, so it goes back round after the right edge
DISPLAY the new position
```

```python exec
id: from-a-plan-to-python-1--pixel-art
# One line of Python under each step of the plan

```

```solution
position = 790
moved = position + 30
moved = moved % 800
print(moved)
---
It prints 20: the dot passes pixel 799, then comes in at the left edge, at
pixel 0, and carries on to 20. The remainder is what makes the row go round
like a clock. What would happen if the dot moved left by 30 instead?
```

</div>

## 14. Why plan at all

Can you think of a reason to write pseudocode, when you could write the
Python straight away?

<details class="dl-answer"><summary>one good answer</summary>

Pseudocode gives us a way to discuss an algorithm separately from
Python's syntax. We can trace the plan, compare it with another approach
and revise it as we develop the code. A plan for a short *program*{.term}
might be only a line or two; a larger project may benefit from a more
detailed description. Which part of the toast algorithm would we want
to clarify before translating it into code?

</details>

## 15. Even or odd

An integer is even when its remainder after dividing by 2 is 0. How
could we use Python to investigate whether 1234567 is even? What would
the same calculation return for zero or a negative odd integer?

```python exec
id: even-or-odd-1

```

```solution
print(1234567 % 2)
---
It prints 1, so the number is odd. Making Python print the word "odd" needs
a decision, and
[Making decisions with if, elif and else](tutorial:making-decisions)
teaches decisions, two pages from now.
```
