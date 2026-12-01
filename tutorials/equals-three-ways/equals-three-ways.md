---
title: "The equals sign: a closer look at =, == and maths"
year: "2026-2027"
version: 2026.11.30.1
---

# The equals sign: a closer look at =, == and maths

In [Making decisions](tutorial:making-decisions), we used two
different expressions involving equals signs: one to associate a
name with a value, and another to compare two values. In mathematics,
a single equals sign describes equality, so we might wonder how to
interpret an expression such as `score = score + 5` when we
encounter it in Python.

**Idea A.** Perhaps `=` expresses equality, as in mathematics.
Under that interpretation, the expression claims that two numbers
differing by five are equal, which cannot be true.

**Idea B.** The symbol expresses an assignment. The two sides of the
expression play different roles: Python evaluates the expression
on the right and associates the name on the left with the result.

## An experiment

If idea A describes Python's interpretation of the equals sign,
we might expect a problem when the program encounters its second
line. According to idea B, however, the second line simply asks
Python to calculate the sum of 10 and 5, then associate `score`
with the new value.

What will the final line display?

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

The output is 15. We can therefore understand the second line
as an assignment, an operation that changes which value is
associated with a name.

To investigate the mathematical interpretation, we can ask Python
whether the values on the two sides are equal, using the comparison
operator `==`. What would we expect from the following expression,
given that `score` is now 15?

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

The comparison gives `False`, because the expression on the right
produces 20 while the expression on the left produces 15. Instead
of assigning a new value to `score`, we have calculated a Boolean
describing the relationship between the two numbers.

## What each idea does with a line

In mathematics, we can write either $x = 5$ or $5 = x$ to express
the same relationship. Assignment, by contrast, has a direction:
we calculate a value from the expression on the right, and the
left side identifies where that value should go.

If we reverse the two sides of a simple assignment in a Python
*program*{.term}, as in the next cell, can Python still interpret
the resulting instruction?

```python exec
id: why-idea-a-feels-right-1
score = 15
15 = score
```

The `SyntaxError` tells us that a number written directly in the
code cannot serve as the target of an assignment. Some versions
of Python suggest `==` in the error message, which would allow
us to express the comparison in either order.

We can continue investigating the distinction using a slider to
vary the amount we add to a starting score. The first printed
line will tell us whether the original score equals the score
plus that amount, whereas the second will tell us what happens
when we actually perform the assignment.

```python exec
id: what-each-idea-does-1
amount = slider("amount", -10, 20, step=1, value=5, id="amount").value

score = 10
print("the question score == score + amount:", score == score + amount)

score = score + amount
print("score after the instruction:", score)
```

For which value of `amount` does the comparison give `True`?
We could then compare the effect of the assignment at that value
with the effect at several other values.

Programming languages have developed different conventions for
expressing these operations. Fortran used a single equals sign for
assignment in 1957, and many later languages followed that approach.
Others, including Pascal, use `:=` for assignment, retaining
`=` for comparison.

## Where else it happens

The distinction becomes particularly important when we begin
writing conditional statements, because Python needs to evaluate
the condition of an `if` before deciding whether to execute
its body. If that condition asks whether two values are equal,
which operator should we use?

```python exec
id: where-else-it-happens-1
score = 15
if score = 15:
    print("Fifteen!")
```

Python reports a syntax error before executing any statements
in the cell. The message may suggest the comparison operator,
but our understanding of the program's purpose gives us another
way to work out what change we need.

<details class="dl-answer"><summary>one possible change</summary>

The condition `if score == 15:` asks whether the value associated
with `score` equals 15. When the result of that comparison is
`True`, Python executes the indented line.

</details>

## Where to read more

The Python tutorial includes examples of both assignment and
comparison in
[An informal introduction to Python](https://docs.python.org/3/tutorial/introduction.html).
