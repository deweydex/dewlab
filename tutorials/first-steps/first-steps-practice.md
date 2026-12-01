---
title: "Algorithms, pseudocode and your first Python — Practice"
practice_for: first-steps
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Algorithms, pseudocode and your first Python — Practice

A short expression can be the beginning of a surprisingly large
investigation. We can use Python to examine patterns in arithmetic,
and we can describe a computation without yet knowing how to write
all of its steps in Python.

The questions on this page give us opportunities to do both. The
cells offer a place to try examples of our own as well as those
provided.

## 1. Which comes first

Consider the following expression. What calculation does Python
perform first?

```python exec
id: which-comes-first-1
print(20 - 6 / 3)
```

```predict
type: number
tolerance: 0.01

What output do you expect?
```

There are several related expressions we can investigate in the
same *cell*{.term}: `9 + 4 * 2`, `(9 + 4) * 2`, and
`(20 - 6) / 3`. Could we make two expressions with the same
numbers and operators whose results differ only because of the
position of their brackets?

<details class="dl-answer"><summary>answer</summary>

The original expression gives 18.0. Python divides 6 by 3
before subtracting the result from 20. The other three results
are 17, 26 and approximately 4.667.

Multiplication and division take precedence over addition and
subtraction. Parentheses allow us to express a different grouping.
For ordinary integer operands, `/` produces a floating-point
result, even if the answer is a whole number.

</details>

## 2. Hours and minutes

A cinema wants to display the duration of a film in whole hours
and remaining minutes. This film lasts 143 minutes.

How might we develop a calculation that could also be used for a
film lasting exactly 120 minutes, or one lasting just 45 minutes?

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

Imagine trying to make groups of 17 objects from a collection of
five. How many complete groups can we make?

```python exec
id: when-it-does-not-fit-1
print(5 // 17)
```

```predict
type: number

What output do you expect?
```

The remainder tells us what was left outside those groups. What
would the quotient and remainder be for a collection of 17 or
18 objects?

<details class="dl-answer"><summary>answer</summary>

Five objects give zero complete groups and a remainder of 5.
Seventeen objects give one complete group and a remainder of 0;
eighteen give one group with a remainder of 1.

</details>

## 4. A remainder below zero

The quotient and remainder of two positive integers have a
relationship: multiplying the whole quotient by the divisor and
adding the remainder recovers the original number.

What happens to that relationship when we start with a negative
integer?

```python exec
id: a-remainder-below-zero-1
print(-7 % 3)
```

```predict
type: number

What output do you expect?
```

<details class="dl-answer"><summary>why</summary>

The result is 2. Python's integer division rounds towards
negative infinity, so `-7 // 3` is −3. The remainder is the
number we need to add to −9 to recover −7.

For integer operands and a nonzero divisor, Python maintains
the relationship `(a // b) * b + (a % b) == a`. Its remainder
is zero or has the same sign as the divisor.

Different programming languages can make different decisions about
negative operands. We can use examples like this one to understand
the decision made by a language.

</details>

## 5. Powers

The operator `**` lets us express powers in Python. We might
begin by predicting the results of four expressions:
`2 ** 10`, `10 ** 2`, `2 ** 0.5` and `2 ** -1`.

```python exec
id: powers-1
print(2 ** 10)
```

<details class="dl-answer"><summary>answer</summary>

The results are 1024, 100, approximately 1.4142 and 0.5.

For a positive real base, an exponent of one half gives its
square root, and a negative exponent gives the reciprocal of
the corresponding positive power. Squaring the third result,
or multiplying the fourth result by 2, offers a way to check
those relationships.

[Number types, powers and logarithms](tutorial:numbers-and-their-families)
develops these mathematical ideas.

</details>

## 6. Powers of powers

There are two possible ways of grouping the powers in this
expression. Which one does Python use?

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

Python groups consecutive powers from the right, so the expression
means `2 ** (3 ** 2)`, giving 512. The expression
`(2 ** 3) ** 2` instead gives 64.

How would we write a third power of a third power, making the
grouping clear to somebody reading the expression?

</details>

## 7. Text, or a sum

A printed line might show a calculation itself or the result
of that calculation. The next cell uses quotation marks.

```python exec
id: text-or-a-sum-1
print("5 + 3")
```

```predict
What output do you expect?

- 8
  - Python calculates a sum when it sees one without quotes.
- 5 + 3
  - Inside quotes, the plus sign is just a character in the text.
```

<details class="dl-answer"><summary>why</summary>

The quotation marks delimit a string whose contents are the
characters 5, a space, a plus sign, another space and 3.
Python passes that text to `print()`.

Without the quotation marks, Python would evaluate the addition
before passing its result, 8, to the function.

</details>

## 8. Let Python do the sum

We want the output `The answer is 42`, with the number
calculated from `6 * 7`. How could a single call to
`print()` combine the text and the calculated value?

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

Which lines perform a computation, and which are comments describing
the code?

```python exec
id: hidden-lines-1
# print("first")
print("second")  # print("third")
```

```predict
What output do you expect?

- first, second and third
  - Each of the three prints runs.
- second and third
  - The first line starts with #, so it does not run.
- second
  - A # outside a string begins a comment that continues to the end of the line.
```

Would a # inside the string passed to `print()` also begin a comment?

## 10. A toast algorithm

Suppose we are describing how a machine should make toast.
Here is a first version of the plan.

```
1. Put bread in the toaster
2. Wait
3. Take out the toast
```

Which steps would the machine need more information to carry
out?

<details class="dl-answer"><summary>one good answer</summary>

The second step does not say how long to wait, or how to
recognise that the toast is ready. A rule such as "wait until
the toaster pops" might be useful if the machine can detect
that event. We might also want a way to handle the case where
the toaster fails to pop.

The first version does not tell the machine to turn the
toaster on. Thinking through a particular example of the
algorithm can help us discover missing operations and
decisions.

</details>

## 11. The largest number

A friend reads a collection of numbers aloud, one at a
time. We want to identify the largest, but we have room
to remember only one number. Assume that the collection
contains at least one number.

Can we describe a procedure for finding the answer?
How could we check it using a collection consisting entirely
of negative numbers?

<details class="dl-answer"><summary>one good answer</summary>

```
1. Look at the first number and remember it as the largest so far
2. For each number after it:
3.     If it is bigger than the largest so far, remember it instead
4. The largest so far is the answer
```

At every stage, the number we remember is the largest of
those we have heard so far. We can therefore rely on that
number when we reach the end of the collection.

Starting with the first value rather than zero is important
if all the values are negative. In Python, we could store
that information in a variable. The built-in function
`max()` also gives us the largest value in a non-empty
collection.

</details>

## 12. Two ways to make tea

One person boils the kettle and then gets a cup. Another
gets a cup and then boils the kettle. Both can end up with
a cup of tea, but their procedures differ.

Could we rearrange every step in making tea? Which operations
depend on the results of earlier ones?

<details class="dl-answer"><summary>one good answer</summary>

Getting the cup and waiting for the water to boil are two
activities whose progress could overlap. Pouring the water
into the cup, however, requires both activities to have
reached a particular point.

Programming also involves identifying relationships between
operations. Some must happen in a particular order;
*concurrency* offers ways of organising activities whose
progress can overlap.

</details>

## 13. From a plan to Python

The next plan describes a calculation using a few named values.
We can express its successive stages in Python, as we did with
`width` and `height` in the tutorial.

<div class="dl-world" data-world="secret-messages">

Imagine arranging the alphabet in a circle. A is numbered 0,
B is 1, and Z is 25. We want to move a letter five positions
along the circle, returning to A after Z.

This operation is the basis of a Caesar shift. Here is a plan
for moving the letter X.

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
The output is 2, representing C: X moves through Y and Z, then wraps
around to A, B and C. The remainder calculation gives us that cycle. What shift
would bring X back to X?
```

Once we can move X, what happens to other letters? Could we
move every letter forward and then backwards by the same
amount, recovering the letter we began with?

</div>

<div class="dl-world" data-world="pixel-art">

Some games allow a character that leaves one edge of the
screen to reappear at the opposite edge. On a row of 800
pixels, the positions run from 0 to 799. We can explore the
calculation that keeps a moving point on that row.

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
The output is 20. The dot passes pixel 799, reappears at the left edge
at pixel 0 and continues to 20. The remainder calculation makes the
positions repeat in a cycle. What would happen if the dot moved left by 30 instead?
```

What would happen if the point moved further than the width
of the screen in a single step? The same calculation might
give us a way to handle movements of many different sizes.

</div>

## 14. Why plan at all

What might a description in pseudocode offer us that a
finished Python program does not? Consider our examples of
finding the largest number and moving around a circle.

<details class="dl-answer"><summary>one good answer</summary>

A plan gives us an opportunity to consider an algorithm independently
of any programming language. We can discuss the steps with somebody
else, examine the assumptions and revise our plan as our understanding
develops.

The size and form of the plan can depend on the *program*{.term}
we want to write. A few lines may be enough for a small
calculation. A larger project may benefit from several plans
for different operations.

</details>

## 15. Even or odd

We have used a remainder to describe the objects left
over after forming groups. Could we use the same operation
to determine whether 1234567 is even?

```python exec
id: even-or-odd-1

```

```solution
print(1234567 % 2)
---
The remainder is 1, so the number is odd. Displaying the word "odd"
instead of the remainder involves a decision, and
[Making decisions with if, elif and else](tutorial:making-decisions)
teaches decisions, two pages from now.
```

What other integers would help us investigate the relationship
between divisibility by 2 and parity? A later program could
use that relationship to produce a description of a number.

