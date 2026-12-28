---
title: "Debugging: from a report to the line that caused it — Practice"
practice_for: finding-where-it-went-wrong
year: "2026-2027"
version: 2026.12.28.1
---

# Debugging: from a report to the line that caused it — Practice

A program can pass a test for the wrong reason. What could we try
next to find out?

You can start with any of the four reports. The comment lines in
each investigation give you space for a guess, a test and what
happened. For the last puzzle you’ll design a way to count paths
and test the answer yourself.

## 1. One pixel, a whole column

**Report.** Only the top middle pixel should light up. The whole
middle column lights up instead.

Here 0 means dark and 1 means lit. The first index selects a row
and the second selects a column, both counting from 0. What would
you expect if we also lit the bottom right pixel?

[Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids)
looks at how we build rows.

```python exec
id: one-pixel-a-whole-column-1
# Guess:
# Test:
# What happened:

grid = [[0] * 3] * 3
grid[0][1] = 1

for row in grid:
    print(row)
```

```hint
Try `print(grid[0] is grid[2])`. Are the two rows separate lists
with matching values, or are we looking at the same list twice?
```

```inputs
grid
```

```solution
grid = [[0] * 3 for row in range(3)]
grid[0][1] = 1

for row in grid:
    print(row)
---
The outer `* 3` repeats a reference to the same row three times.
Changing that row shows up in all three places. The comprehension
builds a fresh list on each pass.

With the repair, adding `grid[2][2] = 1` before the printing loop
lights the bottom right pixel and leaves the middle row dark.
```

## 2. Every period counts once

**Report.** A museum list includes fossils from three geological
periods. The program returns just `{'Cretaceous': 1}`. Three fossils
belong to that period.

We could move a Jurassic fossil to the end or try a list with just
one fossil. Which test would tell us more about the missing periods?

The program uses a dictionary to keep a count for each period.

```python exec
id: every-period-counts-once-1
# Guess:
# Test:
# What happened:

fossils = ["Jurassic", "Cretaceous", "Jurassic", "Triassic",
           "Cretaceous", "Cretaceous"]

def count_periods(periods):
    for period in periods:
        counts = {}
        counts[period] = counts.get(period, 0) + 1
    return counts

print(count_periods(fossils))
```

```hint
Try `print(counts)` just after the count changes, inside the loop.
When the second Jurassic fossil arrives, what has become of the first?
```

```inputs
count_periods(fossils)
count_periods(["Triassic"])     # one fossil
count_periods([])               # no fossils
```

```solution
def count_periods(periods):
    counts = {}
    for period in periods:
        counts[period] = counts.get(period, 0) + 1
    return counts

print(count_periods(fossils))
---
Each pass starts with an empty dictionary, so only the last fossil
survives. Putting a Jurassic fossil last changes which period
appears. A single fossil gives the expected result either way.

Moving `counts = {}` before the loop also gives us an answer for
an empty list. The original function skips the loop and tries to
return a local variable that has no value, raising `UnboundLocalError`.
The repaired function returns `{}`.
```

## 3. Heads every time

**Report.** Changing the seed can turn a whole row of heads into
a whole row of tails. We want to replay a ten-flip experiment and
still let the coin vary from one flip to the next.

A [seed](tutorial:leaving-it-to-chance) lets us return to a starting
point in the sequence. Where does this program start again?

```python exec
id: heads-every-time-1
# Guess:
# Test:
# What happened:

import random

flips = []
for flip in range(10):
    random.seed(42)
    flips.append(random.choice(["heads", "tails"]))

print(flips)
```

```predict
type: choice

What will the ten flips look like when we run the cell twice?

- A mix of heads and tails, different on every run
  - Each call makes a choice. Which line runs immediately before each choice?
- A mix of heads and tails, the same on every run
  - Setting the seed once before the loop would replay the whole sequence. Where is the seed set here?
- Ten of the same
  - Where the seed is set may matter.
```

```hint
Try changing 42 to 0 without moving the line. Compare the first
flip with the other nine. Now try setting the seed just once,
before the loop.
```

```inputs
len(flips)
flips.count("heads")
```

```solution
import random

random.seed(42)
flips = []
for flip in range(10):
    flips.append(random.choice(["heads", "tails"]))

print(flips)
---
Setting the seed inside the loop repeats the first choice ten
times. Here seed 42 gives ten heads and seed 0 gives ten tails.

With `random.seed(42)` before the loop, Python makes ten successive
choices. We get eight heads and two tails, in the same order each
time we run the cell. Even a fair coin can land heads ten times.
The clue here is the restart before every flip.
```

## 4. A cipher that crashes

**Report.** A shift of three turns `hello` into `khoor`. A longer
sentence stops the program with `IndexError: string index out of range`.

The rule moves each lower-case letter three places along the alphabet,
wrapping back to `a` after `z`. Spaces stay in place. Does the length
of the sentence explain the error?

Run the first cell to define `alphabet` and `shift`. Those definitions
are available to the next cell even after the error.

```python exec
id: a-cipher-that-crashes-1
alphabet = "abcdefghijklmnopqrstuvwxyz"

def shift(text, steps):
    coded = ""
    for letter in text:
        if letter in alphabet:
            position = alphabet.index(letter)
            coded = coded + alphabet[position + steps]
        else:
            coded = coded + letter
    return coded

print(shift("hello", 3))
print(shift("the quick brown fox jumps over the lazy dog", 3))
```

The second cell gives us a shorter test. Can you reduce the text to
one letter that still triggers the error? Try its neighbour too.
To test a repair, you can copy the function into this second cell
above the call and edit the copy.

```python exec
id: a-cipher-that-crashes-2
# Guess:
# Test:
# What happened:

print(shift("the quick brown fox", 3))
```

```hint
Try each half of `"the quick brown fox"` separately. Keep a half
that fails and repeat. Which index would the program need for the
last letter in `"fox"`?
```

```inputs
shift("hello", 3)
shift("xyz", 3)
shift("the quick brown fox jumps over the lazy dog", 3)
shift("abc", 26)     # all the way round
```

```solution
def shift(text, steps):
    coded = ""
    for letter in text:
        if letter in alphabet:
            position = alphabet.index(letter)
            coded = coded + alphabet[(position + steps) % 26]
        else:
            coded = coded + letter
    return coded
---
With a shift of three, `w` reaches `z`. The next letter, `x`, has
index 23, and 23 + 3 gives 26. The last index is 25. Any one of
`x`, `y` or `z` exposes the fault.

`% 26` gives the remainder after division by 26. The indices
26, 27 and 28 wrap round to 0, 1 and 2, so `xyz` becomes `abc`.
A shift of 26 takes every letter back to its starting point.
```

## 5. Symptom or cause?

**a.** A table with three rows shows a total 3 too high. Subtracting
3 just before printing makes the total look right. How could a fourth
row help us decide whether to keep the change?

<details class="dl-answer"><summary>Two explanations to test</summary>

Perhaps the program adds 3 once, or perhaps it adds 1 for every
row. Both fit the first report. With four rows the first mistake
would still add 3 and the second would add 4.

Subtracting 3 hides the symptom in the original table. Comparing
the running total with a hand calculation after each row could
show where the extra amount enters the calculation.

</details>

**b.** A dungeon game sometimes tries to use a room index outside
the list. A particular seed brings the error back on turn four.
After a change the same five turns finish. What have we learnt,
and what would you check next?

<details class="dl-answer"><summary>What one replay can tell us</summary>

The original fault was repeatable. The revised game gets through
that test with the same starting seed. Other sequences might still
fail, and a game that never stops could still favour one room.
We can check which indices the new rule allows and how many ways
each room can be picked.

</details>

## 6. A problem nobody has shown you

A dungeon has four rows of four rooms. We start at the top left
and head for the treasure at the bottom right. Each move takes us
one room to the right or one room down.

Every route takes six moves. A dungeon with three rows of five
rooms also takes six moves to cross. **Do the two dungeons have
the same number of routes?**

Two routes are different if the moves come in a different order.
You could start with a sketch or write a sequence like `RRRDDD`
for three moves right followed by three down.

For a smaller case, try a two-by-two dungeon. In a single room
we’re already at the treasure, so we count one route with no moves.
How many routes can you find on a three-by-three grid?

One way to make a plan is to choose a room and look at the last
move into it. Which rooms could we have come from?

The cell defines `paths` but doesn’t call it. You can replace
`...` with your own method and try `print(paths(4, 4))` on a new
line outside the function. **Compare with a solution** includes
both six-move dungeons.

```python exec
id: a-problem-nobody-has-shown-you-1
# My guess for four by four:

def paths(rows, columns):
    ...
```

```hint
Every room along the top row has one route from the start. The
same goes for the left column. At row 1, column 1, how many routes
arrive from above and how many from the left?
```

```hint
after: 8 runs
title: Building a table of routes
1. Give each room a count of 1 to begin with.
   `counts = [[1] * columns for row in range(rows)]` makes separate rows.
2. Keep the top row and left column as they are. For every other room,
   add the counts of the rooms immediately above and to the left.
3. Working across each row from the top down means both counts will
   be ready when you need them.
4. Return the count in the bottom right room.

Can you check the three-by-three result against your sketch?
```

```inputs
paths(1, 1)
paths(2, 2)
paths(3, 3)
paths(4, 4)
paths(3, 5)    # a dungeon that is not square
```

```solution
def paths(rows, columns):
    counts = [[1] * columns for row in range(rows)]
    for row in range(1, rows):
        for column in range(1, columns):
            counts[row][column] = counts[row - 1][column] + counts[row][column - 1]
    return counts[rows - 1][columns - 1]
---
The square dungeons with sides of 1, 2, 3 and 4 rooms give 1, 2,
6 and 20 routes. Each route into an interior room arrives either
from above or from the left. Adding the two counts includes every
route once.

The three-by-five dungeon has 15 routes. We can check without a grid.
Choose which two of the six moves go down. There are six choices for
one slot and five for the other. We’ve counted each pair twice, so
there are 6 × 5 ÷ 2 = 15 pairs. In the four-by-four dungeon we need
three downward moves instead.
```

**One room closes.** Suppose we block the room at row 1, column 1
in the four-by-four dungeon, counting from 0. How many routes do
we lose? You might give the blocked room a count of zero, or count
the routes that used to pass through it.

Trying smaller cases gave us a way to test a plan before relying
on the result. In *How to Solve It* (1945), George Pólya describes
four stages of problem solving. We can use them here by deciding
what counts as a route, planning how to count, trying the method
and looking back for an independent check.
