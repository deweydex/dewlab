---
title: "The equals sign: a closer look at =, == and maths"
year: "2026-2027"
version: 2026.11.30.1
---

# The equals sign: a closer look at =, == and maths

In [Making decisions](tutorial:making-decisions), we used `=` to assign a
value to a name and `==` to compare two values. Maths uses a single equals
sign for equality. What happens if we bring that mathematical interpretation
to a line of Python?

**Idea A.** Perhaps `=` expresses equality, as in mathematics. Under that
interpretation, `score = score + 5` claims that two numbers differing by
5 are equal.

**Idea B.** `=` is an instruction. Python calculates the right-hand side,
and then gives the answer the name on the left.

## An experiment

Consider the three lines in the next cell. If Python interprets the second
line as an equation, as idea A suggests, we might expect an error. Under
idea B, we expect Python to add 5 to 10 and associate `score` with the
new value, 15.

```python exec
id: an-experiment-1
score = 10
score = score + 5
print(score)
```

```predict
type: choice

What will happen when this cell runs?

- An error
  - This is what idea A predicts.
- 15
  - This is what idea B predicts.
- 10
```

The output is 15, supporting idea B. The second line is an assignment:
an instruction that changes the value associated with `score`.

We can express the comparison from idea A using `==`, which evaluates
to `True` or `False` according to whether the two values are equal. What
result do you expect from the next cell?

```python exec
id: an-experiment-2
score = 15
print(score == score + 5)
```

```predict
type: choice

Will the comparison in this cell give `True` or `False`?

- True
- False
```

The comparison gives `False` because 15 and 20 are different values.
Using `==` lets us ask the mathematical question directly.

## What each idea does with a line

In idea A, the expression is an equation claiming that both sides are
equal. Idea B treats the line as an assignment, carried out in order:
Python evaluates the expression on the right, then associates the name
on the left with the result. That is the difference between describing
a relationship and changing the state of a program.

In maths, $x = 5$ and $5 = x$ say the same thing. An equation describes a relationship between both sides. An assignment
has a direction: the left side specifies a target for the value from the
right. What happens if we reverse a simple assignment in a Python
*program*{.term}, as in the next cell?

```python exec
id: why-idea-a-feels-right-1
score = 15
15 = score
```

The `SyntaxError` identifies the problem: a number written directly in the
code cannot serve as the target of an assignment. The error message even
suggests `==`, the operator we could use to compare the two sides.

The next cell compares the two operations using the same starting score.
A slider lets us vary `amount`. The first printed line answers the equality
question, while the second reports the value of `score` after assignment.

```python exec
id: what-each-idea-does-1
amount = slider("amount", -10, 20, step=1, value=5, id="amount").value

score = 10
print("the question score == score + amount:", score == score + amount)

score = score + amount
print("score after the instruction:", score)
```

As we explore the slider values above, which value of `amount` makes the
comparison give `True`? How does the assignment behave at that value and
at other values?

Fortran used `=` for this instruction in 1957, and most languages since
have done the same. Some, such as Pascal, write `:=` instead, so that `=`
can keep its maths meaning.

## Where else it happens

An `if` statement needs a condition. When that condition compares two
values for equality, we use `==`. What happens when the next cell uses
a single equals sign instead?

```python exec
id: where-else-it-happens-1
score = 15
if score = 15:
    print("Fifteen!")
```

Python reports a syntax error before executing any statements in the
cell. The message may suggest `==`. What change would make the cell
print `Fifteen!`?

<details class="dl-answer"><summary>one possible change</summary>

The condition `if score == 15:` compares the value of `score` with 15.
When the comparison gives `True`, the indented line runs.

</details>

## Where to read more

Python's own tutorial shows `=` and `==` side by side in its first pages:
[An informal introduction to Python](https://docs.python.org/3/tutorial/introduction.html).
