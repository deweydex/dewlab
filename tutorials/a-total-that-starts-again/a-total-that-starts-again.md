---
title: "Starting a total: a closer look at total = 0"
year: "2026-2027"
version: 2026.11.30.1
---

# Starting a total: a closer look at total = 0

In [Repeating steps with loops](tutorial:repeating-yourself#sigma-notation-mathematics-meets-loops),
we used a variable named `total` to accumulate a sum, giving the
variable a value of zero before the *loop*{.term} began. Suppose
we moved that assignment into the body of the loop. How would
the change affect the final sum? We can consider two possible
interpretations of the assignment.

**Idea A.** The line `total = 0` establishes a starting value,
which remains the initial value for the calculation as a whole,
even when Python reaches the same line again.

**Idea B.** Every time Python reaches an assignment, the name
becomes associated with the value calculated on the right.
An assignment within a loop therefore executes on each iteration.

## An experiment

Imagine keeping track of the amount of money somebody saves over
three days, putting aside 10 each day. Both ideas predict that the
total will be zero at the beginning of the first day, but they
give us very different accounts of what happens subsequently:

- Under idea A, the starting totals are 0, 10 and 20, and
  the final total is 30.
- Under idea B, every day begins with a total of 0, and the
  final total is 10.

Which sequence do you expect to see when the following cell runs?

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

Each day starts at zero. Although we add 10 on every iteration,
the preceding assignment resets the total, so only the third
day's savings remain at the end of our calculation.

Could we rearrange the lines so that each day's contribution
becomes part of the sum for the whole three-day period?

<details class="dl-answer"><summary>one possible change</summary>

Moving `total = 0` above the `for` line separates the
initialisation of the total from the operations we want to
repeat. The name receives its starting value just once, before
the loop begins, and each subsequent addition builds on the
previous result. The starting totals become 0, 10 and 20,
with 30 at the end.

</details>

## What the line does under each idea

Idea A treats the assignment much like a declaration we might
make in mathematics: "let $t = 0$" can establish a value for
the duration of an argument. Under that interpretation, we
might expect the line to have a special role as the beginning
of the calculation, regardless of where we place the line.

In Python, however, the meaning of an assignment is independent
of whether we intend the value to be an initial one. When the
assignment appears in the body of a loop, as in idea B, Python
performs the operation whenever another iteration begins. The
position of the line therefore determines whether an addition
builds on the preceding total or on a newly assigned zero.

The slider in the following cell allows us to vary the number
of days and compare the program's final total with the amount
we would expect somebody to have saved.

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

Does the program's final total change as we move the slider?
Once we rearrange the lines to make the program accumulate
the savings, what relationship would we expect between that
total and the number of days?

## Where else it happens

The same distinction between establishing an initial value and
repeatedly updating a value applies when we are working with
text. In the following example, we want to build a string by
adding one character at a time. What will remain when the
loop has visited all three characters?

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

The result is `A`, because each iteration begins by associating
`letters` with an empty string, before adding the current
character. How might we separate the initialisation from the
repeated calculation so that the resulting string contains
all three letters?

## Where to read more

Python Tutor, by Philip Guo, illustrates changes in the
relationships between names and values as a program executes.
Either loop on this page would be an interesting example to
explore in [pythontutor.com](https://pythontutor.com/), where
we can examine the value of the accumulator at each step.
