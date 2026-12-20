---
title: "Running Python in a cell"
year: "2026-2027"
version: 2026.12.16.1
---

# Running Python in a cell

Would you trust an estimate of π based on ten darts? What if we threw
100,000?

The box below is a *cell*, a place where we can edit and run Python.
This cell simulates darts landing at random on a square board. For
a first run, all we need is the **Run** button. Five estimates will
appear below the code. How do they compare with π, about 3.14159?

```python exec
id: a-trailer-1
import random

inside = 0
for dart in range(1, 100001):
    x = random.random()
    y = random.random()
    if x * x + y * y <= 1:
        inside = inside + 1
    if dart in [10, 100, 1000, 10000, 100000]:
        print(dart, "darts: pi is about", 4 * inside / dart)
```

The first estimate uses ten darts. The second includes those same ten
and another ninety. Does each new estimate get closer to π? A second
run gives us another set of results to compare.

How can a square board tell us about π? Imagine drawing an arc from
the top left corner of the square to the bottom right, with the bottom
left corner as the centre. The program counts how many darts land
inside this quarter-circle. In [Estimating π with random darts](tutorial:counting-darts)
we’ll explore why multiplying that fraction of the darts by four
gives us an estimate of π.

## How a cell works

Python runs in the browser, so there’s nothing to install. Holding
Ctrl and pressing Enter with the cursor in a cell also runs it.

The next cell has two lines. The first uses `print` to display a message.
The second is a calculation. In Python, `2 ** 10` means two to the
power of ten.

```python exec
id: first-run
print("Running Python in a cell")
2 ** 10
```

```predict
What will the last line of output be?

- 1024
  - Dewlab shows the result of the calculation on the last line.
- 2 ** 10
  - What would we put around `2 ** 10` to display it as text?
- Nothing
  - Only the first line calls `print`. What does Dewlab do with
    the calculation on the line below?
```

An *expression* is a piece of code with a value, such as `2 + 3`.
Here the cell ends with the expression `2 ** 10`, so Dewlab shows
its value, `1024`, after the printed message.

What if we want to use the result later? We can replace the last line
with `total = 2 ** 10` and run the cell again. The message still
appears. Where did the number go?

<details class="dl-answer"><summary>One way to check</summary>

We’ve given the result the name `total`. If we add `total` on a line
of its own at the end and run the cell, we’ll see `1024` again.

In a longer program, `print(total)` lets us see the value at the point
where we’re using it, even if more code follows.

</details>

## Reading code that is not a cell

Some examples are here to read. This one adds three numbers.

```python
total = 0
for value in [1, 2, 3]:
    total = total + value
```

There’s no **Run** button beside this *illustration*. We can still
try the code by copying it into a cell. Which line could we add to
show the total? There’s a space to try this in
[practice question 8](tutorial:first-steps-cm-practice#8-an-illustration-made-to-show-something).

If we only want to remove the output, **Reset** keeps our code.
Before using **Clear**, it’s worth copying any edits we’d like to keep.

{{include: setup/when-a-cell-does-not-do-what-you-expect.md}}

## Looking back

We can test the dart simulation against a result we know from a
picture. What if we replace the arc with a straight line from the top
left corner to the bottom right? What fraction of the square lies
below that line?

In the starter below, `x` measures how far across the square a dart
lands and `y` measures how far up. Both start at 0 and go up to 1.
On the diagonal, `x + y` equals 1. A dart lands on or below it when
`x + y <= 1`. So far the program throws the darts but leaves the count
at zero.

The starter opens in the Notebook. How could we adapt the two lines
that count darts in the first cell?

```python challenge
import random

darts = 100000
below = 0
for dart in range(darts):
    x = random.random()
    y = random.random()
    # Count the darts where x + y <= 1.
print(below / darts)
```

<details class="dl-hint"><summary>Where could the count change?</summary>

In the first cell, the line beginning with `if` decides whether to add
one to `inside`. Here we want to add one to `below`. Which condition
would make that happen?

</details>

<details class="dl-answer"><summary>Comparing the result with the picture</summary>

The diagonal cuts the square into two equal triangles, so we expect
about half the darts to land below it. A result like `0.498` makes
sense. If every run gives exactly zero, where in the loop does
`below` change?

</details>

## Where to go next

The next page asks [what Python makes of `2 ^ 3`](tutorial:powers-in-python).
If you’d like to try a few calculations first, there’s a
[table of arithmetic operators](tutorial:first-steps#a-few-more-things-python-can-do)
with examples we can run.

If you’ve already met some Python, the dart program can help you choose
where to start.

- **How do we keep count?** [Variables](tutorial:storing-and-computing)
  let us name a value. [Division](tutorial:dividing-in-python) turns our
  count into a fraction of all the darts.
- **Which darts count?** [Decisions](tutorial:making-decisions) let us
  test a condition. [The equals sign](tutorial:equals-three-ways) shows
  how `=` gives a name a value and `==` compares two values.
- **What happens on each throw?** [Loops](tutorial:repeating-yourself)
  repeat the steps. [Starting a total](tutorial:a-total-that-starts-again)
  explores why `inside = 0` comes before the loop.
- **How could we compare several runs?** A [function](tutorial:writing-your-own-functions)
  can give us one estimate per call. A [list](tutorial:lists-and-sequences)
  can keep the estimates together.

[Reading an error message](tutorial:reading-an-error-message) can help
whenever a cell stops unexpectedly. When we start making pictures,
we’ll use [grids](tutorial:comprehensions-and-grids) and investigate
[what happens when two names refer to one list](tutorial:two-names-one-list).
Later we’ll use [dictionaries](tutorial:looking-things-up-by-name) to
keep track of which words follow one another in a book.

## Where to read more

Python Software Foundation. *The Python Tutorial*, section 3.1, “Using
Python as a Calculator”. <https://docs.python.org/3/tutorial/introduction.html>.
The examples show how Python handles arithmetic and text.

Khan Academy. *Intro to Python Fundamentals*.
<https://www.khanacademy.org/computing/intro-to-python-fundamentals>.
This course offers more practice with calculations and short programs.
