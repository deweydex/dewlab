---
title: "Starting a total: a closer look at total = 0"
year: "2026-2027"
version: 2026.11.04.3
---

# Starting a total: a closer look at total = 0

In [Repeating steps with loops](tutorial:repeating-yourself#sigma-notation-mathematics-meets-loops),
we placed `total = 0` before each *loop*{.term} that accumulated a sum.
What difference would it make if that line were inside the loop instead?
Two possible interpretations of assignment give us different predictions.

**Idea A.** `total = 0` establishes the initial value of `total` once,
even if Python reaches that line again.

**Idea B.** Python runs a line each time it reaches it. A line inside a
loop is reached every time round.

## An experiment

Imagine that we're adding 10 to a total on each of three days. In the
cell below, both ideas agree about the first day but differ about the
second and third:

- Under idea A, the starting totals are 0, 10 and 20; the final total is 30.
- Under idea B, each day starts at 0; the final total is 10.

Which sequence do you expect Python to display?

```python exec
id: an-experiment-1
for day in range(1, 4):
    total = 0
    print("day", day, "starts at", total)
    total = total + 10
print("at the end:", total)
```

```predict
type: choice

Which will you see?

- 0, 10, 20, and 30 at the end
  - This is what idea A predicts.
- 0, 0, 0, and 10 at the end
  - This is what idea B predicts.
- Something else
```

Each day starts at 0, which supports idea B. By the end of the third day,
only that day's contribution remains in `total`.

How might we rearrange the lines in the cell above so that the total
accumulates across all three days? The position of a single line makes
the difference.

<details class="dl-answer"><summary>one change that does it</summary>

With `total = 0` above the `for` line, the assignment happens once, before
the loop begins. The starting totals become 0, 10 and 20, with 30 at the end.

</details>

## What the line does under each idea

Idea A treats `total = 0` as a declaration of a starting value. That
interpretation can feel familiar from maths, where "let $t = 0$" fixes a
value for the duration of an argument.

Idea B treats the same expression as an assignment: associate `total`
with 0 whenever this line runs. Because the assignment is in the body of
the loop, Python returns to it at the beginning of each iteration and
resets the value.

The two ideas differ in what happens on the second day. Idea A leaves
`total` at 10. Idea B sets it to 0 again before adding 10. The cell below
lets us change the number of days and watch the end total.

```python exec
id: what-the-line-does-under-each-idea-1
days = slider("days", 1, 10, step=1, value=3, id="days").value

for day in range(1, days + 1):
    total = 0
    print("day", day, "starts at", total)
    total = total + 10
print("at the end:", total)
print("if the line ran only once, the end would be:", days * 10)
```

What happens to the final total as we vary the number of days using the
slider above? Could we change the code so that the result depends on the
number of days?

## Where else it happens

The position of an assignment matters when we accumulate text as well as
numbers. In the following cell, what string do you expect to have built
by the end of the loop?

```python exec
id: where-else-it-happens-1
letters = ""
for letter in "SEA":
    letters = ""
    letters = letters + letter
print(letters)
```

```predict
type: text

What will `letters` hold at the end?
```

The result is `A`. At the beginning of every iteration, `letters = ""`
resets the string, leaving only the last letter at the end. How could we
change the cell above so that it accumulates all three letters?

## Where to read more

Python Tutor, by Philip Guo, runs a program one line at a time and draws
each name and its value as it changes. Paste either loop from this page
into [pythontutor.com](https://pythontutor.com/) and watch `total`
become 0 again.
