---
title: "Running Python in a cell — Practice"
practice_for: first-steps-cm
year: "2026-2027"
version: 2026.12.16.1
---

# Running Python in a cell — Practice

A cell can finish with nothing on the screen and still change what
happens in the next cell. How could we tell? We’ll start by comparing two ways to
display a result. In question 6, we’ll see what Python remembers
when we run two cells in a different order.

## 1. Two things under one cell

Both lines of code contain quotation marks. Where do you expect to see quotes
in the output?

```python exec
id: what-a-cell-shows-1
print("printed")
"the value of the last line"
```

What changes if we take out the last line and run the cell again?

<details class="dl-answer"><summary>Where the quotes come from</summary>

`print` displays the word `printed` without quotes. On the next line,
Dewlab shows the value of the final expression. Here that value is
text, so Dewlab shows it in quotes. Without the last line, we see
only `printed`.

</details>

## 2. Four versions of one cell {#2-four-cells}

Which of these would show a `5`? We can try each version in the same
cell, replacing the previous code each time.

- (a) `2 + 3`
- (b) `print(2 + 3)`
- (c) `x = 2 + 3`
- (d) `x = 2 + 3`, then `x` on the next line

```python exec
id: four-cells-1
2 + 3
```

<details class="dl-answer"><summary>What happened in (c)?</summary>

We see `5` in (a), (b) and (d). In (c), Python works out the sum
and gives the result the name `x`. The assignment produces no
output. In (d), the extra line lets us see the value of `x`.

What could we add to (c) to display twice that value?

</details>

## 3. Printed, then shown

```python exec
id: printed-then-shown-1
print("one")
print("two")
3 + 4
```

```predict
What will the last line under the cell be?

- 7
  - Dewlab shows the value of `3 + 4` after the two printed lines.
- two
  - That’s the last word we print. Does the cell end there?
- one
  - Which of the two calls to `print` runs first?
```

<details class="dl-answer"><summary>What if we move the calculation?</summary>

The output is `one`, then `two`, then `7`. If we move `3 + 4`
between the two calls to `print`, the calculation still happens,
but the `7` disappears. How could we make `7` appear between the
two words?

</details>

## 4. Different every time?

In one run of the [dart simulation](tutorial:first-steps-cm), we got
`3.1416` after 10,000 darts and `3.13784` after 100,000. Which is
closer to π, about `3.14159`?

What happens in your runs? We could compare the last two estimates
each time, or look for a pair of earlier estimates where more darts
took us further from π.

<details class="dl-answer"><summary>What can one run tell us?</summary>

The estimate after 10,000 darts is closer. A single run can come
very close by chance. Over many runs, the estimates with more darts
tend to be closer to π.

Which would you trust more, one very close estimate or a method
that comes close more often? We can test that idea in
[Estimating π with random darts](tutorial:counting-darts#more-darts-better-on-average).

</details>

## 5. What do Reset and Clear do? {#5-clear-is-not-undo}

Suppose we want to remove the output and keep the code we wrote.
Which button would we use?

<details class="dl-answer"><summary>Keeping our edits</summary>

**Reset** (↺) removes the output and keeps our code. **Clear** (↻)
asks whether to put the starter code back. If we agree, we lose our
edits to that cell. It’s worth copying anything we want to keep first.

</details>

## 6. Two cells in order

What happens if we run the **second** cell first? Where would
Python find a value for `total`?

```python exec
id: two-cells-in-order-1
total = 10
```

```python exec
id: two-cells-in-order-2
total + 5
```

Now we can run the first cell and then the second. What changes if
we edit `10` to `20` but run only the second cell again?

<details class="dl-answer"><summary>Which value does Python remember?</summary>

If `total` has no value yet, the second cell reports a `NameError`.
Once we’ve run `total = 10`, the second cell shows `15`.

Editing the first cell leaves the value in memory at `10`. We’ll
still get `15` until we run the edited first cell. Then the next
run of the second cell gives `25`.

If you’ve already tried question 8, you might have seen a different
result at the start. Which line there also gives `total` a value?

</details>

## 7. Which blocks run?

How can we tell whether a block of code can run where it is?

<details class="dl-answer"><summary>What to look for</summary>

A cell has a **Run** button. An illustration shows code we can read
or copy into a cell, as in the next problem.

</details>

## 8. An illustration, made to show something

What total do you expect from the loop below? We can copy the code
into the cell beneath it. What could we add after the loop to
display the total?

```python
total = 0
for value in [1, 2, 3]:
    total = total + value
```

```python exec
id: reading-code-that-is-not-a-cell-1
# Your version here
```

```solution
total = 0
for value in [1, 2, 3]:
    total = total + value
total
---
The total is 6. The last line is outside the loop, so we see the
total once all three numbers have been added. What would we see
if we put `print(total)` inside the loop instead?
```

## 9. Minutes in a week

How many minutes are there in a week? Could someone reading your
calculation tell what each number stands for?

```python exec
id: minutes-in-a-week-1

```

```solution
7 * 24 * 60
---
Seven days, 24 hours in each day and 60 minutes in each hour give
us 10,080 minutes. How would the calculation change if we wanted
to count only the minutes from Monday to Friday, inclusive?
```
