---
title: "Repeating steps with loops"
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  while-loops-repeat-until-done:
    covers: [PDP-LO6]
  for-loops-when-you-know-how-many-times:
    covers: [PDP-LO6, MIT-6.7]
  sigma-notation-mathematics-meets-loops:
    covers: [MIT-6.4]
  nested-loops:
    covers: [PDP-LO6]
  building-up-gradually-counting-with-conditions:
    covers: [MIT-6.7]
---

# Repeating steps with loops

<div class="dl-world" data-world="secret-messages">

In [Variables, data types and text](tutorial:storing-and-computing), we
shifted letters three places along the alphabet. Encoding an entire word
meant repeating the calculation for each letter. A *loop*{.term} lets us
express that repetition once. Before running the cell below, can you work
out how `coded` will grow as each letter of `CAT` is processed?

```python exec
id: a-loop-that-codes-1--secret-messages
word = "CAT"
coded = ""
for letter in word:
    position = ord(letter) - ord("A")
    coded = coded + chr((position + 3) % 26 + ord("A"))
print(coded)
```

```predict
type: text

What will `coded` contain at the end of the loop?
```

The output is `FDW`. Following the value of `coded` helps us see how the
result was assembled:

| Letter | Shifted letter | `coded` after this iteration |
|---|---|---|
| C | F | `F` |
| A | D | `FD` |
| T | W | `FDW` |

Each repetition of the loop body is called an *iteration*. The name
`letter` refers to a different character on each iteration. How many times
would the body run if `word` were your own name in capitals? What about an
empty string? We can investigate both using the cell above.

</div>

<div class="dl-world" data-world="pixel-art">

In [Variables, data types and text](tutorial:storing-and-computing), we
worked with individual pixels. What if we wanted to transform an entire
row, perhaps hundreds of pixels wide? A *loop*{.term} can create its
negative: every `#` becomes `.` and every `.` becomes `#`. Before running
the next cell, what would `negative` contain after the first three pixels?
What would `negative` contain at the end?

```python exec
id: a-loop-that-flips-1--pixel-art
row = "##..#."
negative = ""
for pixel in row:
    if pixel == "#":
        negative = negative + "."
    else:
        negative = negative + "#"
print(negative)
```

```predict
type: text

What will `negative` contain at the end of the loop?
```

The negative grows from `.` to `..` to `..#` and eventually `..##.#`.
Each repetition of the loop body is called an *iteration*. During an
iteration, `pixel` refers to the next character of the row, and one of
the two branches adds its opposite to `negative`.

What would happen if we gave the cell above a longer row of our own,
using `#` and `.`? An interesting experiment is to use the output as the
new input. What picture would we get after applying the operation twice?

</div>

So far, our *programs*{.term} have used sequence (steps in order) and
selection (choosing between paths). Repetition gives us a third way of
organising those steps. We'll explore loops controlled by a condition,
loops that visit the items in a sequence, and what happens when we place
one loop inside another.

## While loops: repeat until done

A *while loop* checks a condition before each iteration and runs its body
while that condition is `True`. In the next example, a length called
`side` doubles as long as the new length will be at most 64. Which values
will satisfy the condition, and which value will bring the loop to an end?

```python exec
id: while-loops-repeat-until-done-1
side = 1
while side * 2 <= 64:
    side = side * 2
    print(side)
print("Done")
```

```predict
type: number

What is the final number displayed by the loop?
```

The values displayed are 2, 4, 8, 16, 32 and 64, followed by `Done`. Once
`side` reaches 64, the next check compares 128 with 64. The condition is
`False`, so Python continues with the unindented line after the loop.

For this kind of while loop, three parts work together:

1. a starting state: `side = 1`
2. a condition that Python checks before each time round: `side * 2 <= 64`
3. a change inside the body that, in the end, makes the condition `False`:
   `side = side * 2`

The third part makes progress towards the stopping condition. What would
happen if `side` stayed at 1? Would the condition ever become `False`?
This is an example of an *infinite loop*.

We can explore stopping conditions safely by changing the initial value
in the first cell of this section to 32, 64 or 100. How many iterations
would each produce? A `while` loop can run zero times. If a cell ever
continues running unexpectedly, its **Stop** button (or reloading the
page) allows us to interrupt it.

### Trace it by hand

Tracing a program means following changes in its state during execution. In the next cell,
the *comments*{.term} at the bottom provide space for a trace of both
`total` and `n`. Before running the code, can you fill in those values
for each iteration? Which value of `n` finally makes the condition false?

```python exec
id: your-turn-1
total = 0
n = 1

while n <= 4:
    total = total + n
    n = n + 1

print(total)

# Your trace:
# n=1: total becomes ?, n becomes ?
# n=2: total becomes ?, n becomes ?
# n=3: total becomes ?, n becomes ?
# n=4: total becomes ?, n becomes ?
```

The sum grows through 1, 3, 6 and 10. Meanwhile, `n` advances to 5, ending
the loop. This is the *accumulator pattern*: a value begins in an initial
state and grows or changes as we process more information. The string in
the opening example was also an accumulator, built from characters rather
than numbers.

Would changing the order of the two assignments inside this loop change
the answer? A trace can help us predict how the order affects the result.

### Your turn

<div class="dl-world" data-world="secret-messages">

A *Caesar shift* moves each letter the same number of places along the
alphabet. E tends to be the most frequent letter in English text, so a
code-breaker might guess that the most frequent letter in an encrypted
message represents E. This is a useful clue, rather than a guarantee.

Suppose Q is the most frequent encrypted letter. In the cell below, can
we find a candidate shift by starting at 0 and increasing `shift` until
moving Q backwards gives E? How could we tell whether this guess actually
decodes the message correctly?

```python exec
id: your-turn-2--secret-messages
letter = "Q"
shift = 0

print(shift)
```

```inputs
shift
```

```hint
What condition needs to remain true for the loop to continue? Could you
express that condition in a sentence beginning "Keep going while…"?
```

```hint
after: 12 errors
title: some steps
Moving back is the Caesar shift from the first cell with `- shift` in place
of `+ shift`. The condition is true while that moved letter is not "E". The
change inside the loop is `shift = shift + 1`.
```

```solution
letter = "Q"
shift = 0
while chr((ord(letter) - ord("A") - shift) % 26 + ord("A")) != "E":
    shift = shift + 1
print(shift)
---
The shift is 12. A codebreaker can use the shift of 12 to move every letter of the message
backwards. Frequency analysis can suggest a possible shift, which we can
then test by decoding the message.
```

</div>

<div class="dl-world" data-world="pixel-art">

Imagine a pixel pattern growing across a screen 64 pixels wide. The
pattern begins at three pixels and grows by five pixels at a time.
How many steps are needed to reach or exceed the width of the screen? The cell below already has
names for the current `width` and the number of `steps`.

Once the loop works, what happens with an initial width of 64? Would a
pattern beginning at three pixels ever have a width of exactly 64?

```python exec
id: your-turn-2--pixel-art
width = 3
steps = 0

print(steps)
```

```inputs
steps
width
```

```hint
Keep going while `width` is less than 64. Inside the loop, two things
change: `width` and `steps`.
```

```solution
width = 3
steps = 0
while width < 64:
    width = width + 5
    steps = steps + 1
print(steps)
---
Thirteen steps bring the width to 68 pixels. The `while` loop expresses
the stopping condition directly, so we can obtain the step count even
without calculating that count in advance.
```

</div>

## For loops: when you know how many times

When we have a collection of items or a known range of values, a *for loop*
lets us describe what should happen for each one. We saw this with the
characters of a string at the beginning of the tutorial. The next cell
uses `range()` to supply a sequence of integers. Which integers do you
expect to see?

```python exec
id: for-loops-when-you-know-how-many-times-1
for i in range(5):
    print(i)
```

```predict
type: number

What will the last line be?
```

The five numbers supplied by `range(5)` are 0, 1, 2, 3 and 4. The argument
5 marks the exclusive stopping boundary. Starting from zero is a useful
convention that we'll meet again in
[Lists and looping over them](tutorial:lists-and-sequences).

By supplying a starting value and a step, we can describe other sequences,
including a countdown. Before running the three examples below, how many
values do you expect in each sequence?

```python exec
id: for-loops-when-you-know-how-many-times-2
for i in range(1, 6):
    print(i, end=" ")      # end=" " keeps the next print on the same line
print()

for i in range(0, 20, 5):
    print(i, end=" ")
print()

for i in range(10, 0, -1):
    print(i, end=" ")
print("Liftoff!")
```

| Call | Sequence of integers |
|---|---|
| `range(stop)` | from 0 up to, but not including, `stop` |
| `range(start, stop)` | from `start` up to, but not including, `stop` |
| `range(start, stop, step)` | from `start`, advancing by `step` while the values remain below `stop` (positive step) or above it (negative step) |

### Your turn

<div class="dl-world" data-world="secret-messages">

A code-breaker's table shows every letter beside the letter it becomes.
Can you print the whole alphabet, 26 lines, each with a letter and that
letter moved three places along? The first line reads `A D`, the second
`B E`, and so on down to `Z C`.

```python exec
id: your-turn-3--secret-messages
# 26 lines: each letter, and where a shift of 3 moves it

```

```hint
`range(26)` gives the positions 0 to 25. `chr(position + ord("A"))` turns
a position back into a letter.
```

```solution
for position in range(26):
    letter = chr(position + ord("A"))
    moved = chr((position + 3) % 26 + ord("A"))
    print(letter, moved)
---
Read from the right-hand column back to the left, and the same table
decodes a message.
```

</div>

<div class="dl-world" data-world="pixel-art">

A 16-pixel row of a checkerboard alternates between `#` in even columns
and `.` in odd columns. How could we generate this row in the cell below,
with all 16 characters on one line? Once that works, how might we generate
a row with repeating groups of three lit pixels and three dark pixels?

```python exec
id: your-turn-3--pixel-art
# One row, 16 pixels: #.#.#.#.#.#.#.#.

```

```hint
`range(16)` gives the columns 0 to 15. `print("#", end="")` prints without
starting a new line.
```

```solution
for column in range(16):
    if column % 2 == 0:
        print("#", end="")
    else:
        print(".", end="")
print()
---
The last `print()` ends the line. Without it, whatever the next cell prints
would continue on the same line as this row.
```

</div>

## Sigma notation: mathematics meets loops

Mathematicians have a short way to write sums. Instead of
$1 + 2 + 3 + 4 + 5$, they write:

$$\sum_{i=1}^{5} i$$

The large symbol is the capital Greek letter sigma. Here the notation
means "add the value of the expression for each value of $i$ from 1 to
5." We call $i$ the *index* of the sum.

How does that description relate to our earlier loop with an accumulator?
Both describe a sum of successive terms.

```python exec
id: sigma-notation-mathematics-meets-loops-1
# Computing the sum from i=1 to i=5 of i
total = 0
for i in range(1, 6):     # 1 through 5
    total = total + i
print("Sum:", total)       # should be 15
```

The notation expresses the same accumulation as our Python loop. We can
map the parts of the mathematical expression to the corresponding parts
of the program:

| The decision | In $\sum_{i=1}^{5} i$ | In the loop |
|---|---|---|
| What the index is called | the $i$ under the sigma | the `i` in `for i in ...` |
| First index | the $1$ in $i = 1$ | the `1` in `range(1, 6)` |
| Last index | the $5$ above the sigma | the `6` in `range(1, 6)` |
| What gets accumulated | the $i$ after the sigma | the `+ i` in `total = total + i` |
| Initial total | zero, implicit in the notation | `total = 0`, written out |

The stopping boundary is worth considering. Sigma includes the upper
index 5, whereas `range` excludes 6. Both describe the same five values. The number in `range` marks a
boundary, not an item. We will see the same idea again with slices, in
[Lists and looping over them](tutorial:lists-and-sequences).

The initial value is another important distinction. Sigma notation takes
zero as the starting value of a sum; our program expresses that choice
with `total = 0`. Other kinds of accumulation can require a different
starting value, as we'll see with products.

We can make this more general. $\sum_{i=1}^{n} i^2$ means "add up the
squares of all the *integers*{.term} from 1 to n":

```python exec
id: sigma-notation-mathematics-meets-loops-2
# Sum of squares from 1 to 10
n = 10
total = 0
for i in range(1, n + 1):
    total = total + i ** 2
print("Sum of squares from 1 to " + str(n) + ":", total)
```

There is also a notation for products, using the capital Greek letter
pi: $\prod_{i=1}^{n} i$ means "multiply all the integers from 1 to n."
This is the factorial function, written with `!`:
$5! = 1 \times 2 \times 3 \times 4 \times 5 = 120.$

```python exec
id: sigma-notation-mathematics-meets-loops-3
# Computing 5! (factorial of 5) using the product pattern
n = 5
product = 1               # start at 1 for multiplication, not 0
for i in range(1, n + 1):
    product = product * i
print(str(n) + "! =", product)
```

Why does `product` start at 1 rather than 0? How would an initial product
of zero affect every subsequent multiplication?

A sum starts at 0, because adding 0 changes nothing. A product starts at
1, because multiplying by 1 changes nothing. In mathematics, 0 is called
the identity element for addition, and 1 is the identity element for
multiplication.

### Your turn

Each of the following expressions describes a repeated calculation. In
the three cells below, we can explore how to turn each expression into a
loop, beginning with a short *pseudocode*{.term} plan in comments.

1. $\sum_{i=1}^{100} i$, the sum of the integers from 1 through 100. (There
   is a famous story that the young Gauss found this in moments.)
2. $\sum_{i=1}^{10} \frac{1}{i}$, the first 10 terms of the *harmonic
   series*. The harmonic series is the sum
   $1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \dots$
3. $10!$, which is 10 factorial.

```python exec
id: your-turn-3
# Pseudocode:
#
#

# 1. Sum of first 100 natural numbers
```

```python exec
id: your-turn-4
# 2. First 10 terms of the harmonic series
```

```hint
`1 / i` gives a float. What would `1 // i` give instead, and why would
the total come out as 1?
```

```python exec
id: your-turn-5
# 3. 10 factorial
```

## Nested loops

A *nested loop* is a loop inside another loop. Imagine visiting every
pixel in a picture: for each row, we visit each column in turn.
Each iteration of the outer loop starts a fresh traversal of the inner loop.

<div class="dl-world" data-world="secret-messages">

How many letters will the next cell display, and where will the second
row begin? A sketch of the grid might help with the prediction.

```python exec
id: nested-loops-1--secret-messages
for row in range(4):
    for column in range(5):
        print(chr(ord("A") + row * 5 + column), end=" ")
    print()   # end the row
```

The output is a grid of letters from A to T, arranged in four rows of
five. The outer loop
runs 4 times, and for each of those the inner loop runs 5 times, so the
`print` inside runs 20 times, once for every letter of the grid.
`row * 5 + column` gives each place its own number, from 0 to 19, and
`chr` turns that number into a letter.

</div>

<div class="dl-world" data-world="pixel-art">

The next cell uses both the row and the column to choose a pixel. Can you
sketch its first two rows before running the code?

```python exec
id: nested-loops-1--pixel-art
for row in range(4):
    for column in range(8):
        if (row + column) % 2 == 0:
            print("#", end="")
        else:
            print(".", end="")
    print()   # end the row
```

The output is a checkerboard with four rows of eight squares. The outer
loop runs four times, and the inner loop runs eight times for each row,
so Python evaluates the condition 32 times. The expression
`(row + column) % 2` alternates between 0 and 1 across a row. Increasing
`row` by one reverses the pattern in the next row, so the squares
alternate vertically as well.

</div>

When the outer loop runs $n$ times and the inner loop runs $m$ times for
each, its innermost body runs $n \times m$ times. A square grid with $n$
rows and columns therefore requires $n^2$ visits. Counting the steps an *algorithm*{.term}
takes matters a great deal when we come to searching and sorting, in
[Searching a list: linear and binary search](tutorial:finding-things) and
[Sorting a list: bubble, insertion and selection sort](tutorial:putting-things-in-order).

### Your turn

<div class="dl-world" data-world="secret-messages">

Can you print a table of the first five letters, A to E, moved by the
shifts 1, 2 and 3, one row for each shift? The first row is `B C D E F`.

```python exec
id: your-turn-6--secret-messages
# One row per shift: 1, 2 and 3

```

```hint
The outer loop picks a shift. The inner loop goes through the positions 0
to 4, and prints each moved letter with `end=" "`.
```

```solution
for shift in range(1, 4):
    for position in range(5):
        print(chr((position + shift) % 26 + ord("A")), end=" ")
    print()
---
Each row is the alphabet slid one place further along. A cipher table
like this, with all 26 rows, was once printed on cards for people who
sent coded messages by hand.
```

</div>

<div class="dl-world" data-world="pixel-art">

Could we use nested loops to draw a hollow 6 by 6 square in the next
cell, with `#` around the edge and `.` inside? How many pixels should
belong to the border? What happens for a square of size 1 or 2?

```python exec
id: your-turn-6--pixel-art
# A 6 by 6 square: # on the edges, . inside

```

```hint
A pixel is on the edge when its row is the first or the last, or its
column is the first or the last. That is four comparisons joined by `or`.
```

```solution
size = 6
for row in range(size):
    for column in range(size):
        if row == 0 or row == size - 1 or column == 0 or column == size - 1:
            print("#", end="")
        else:
            print(".", end="")
    print()
---
Change `size` and the same loops draw a square of any size. The edge is
row 0 and row `size - 1`, because the rows are numbered from 0.
```

</div>

## Building up gradually: counting with conditions

Selection and repetition become particularly useful together. In the
next cell, an `if` inside a loop determines which integers from 1 to 100
contribute to the count. Can you predict which numbers are divisible by
both 3 and 7?

```python exec
id: building-up-gradually-counting-with-conditions-1
count = 0
for i in range(1, 101):
    if i % 3 == 0 and i % 7 == 0:
        count = count + 1
        print(i, end=" ")
print()
print("Total:", count)
```

```predict
type: number

How many numbers satisfy the condition?
```

The four matches are 21, 42, 63 and 84. Since 3 and 7 have no common
factor greater than 1, their product 21 is their least common multiple.
The condition `i % 21 == 0` would therefore find the same values.

Would the same reasoning work with 4 and 6? We can test whether replacing
two divisibility checks with a single check using their product always
works. What example might disprove that idea?

### Your turn

<div class="dl-world" data-world="secret-messages">

A code-breaker's first step might be to count the occurrences of a
particular letter. In the cell below, our goal is for `count` to contain
the number of E's in the message. Once the loop works, how would we adapt
it to count a different letter?

```python exec
id: your-turn-7--secret-messages
message = "MEET ME BY THE OLD TREE"
count = 0

print(count)
```

```inputs
count
```

```solution
title: with what you've met so far
message = "MEET ME BY THE OLD TREE"
count = 0
for letter in message:
    if letter == "E":
        count = count + 1
print(count)
---
Six. Counting every letter this way, and finding the most common, is the
first step in breaking a Caesar shift.
```

```solution
title: a shorter way you'll meet later
message = "MEET ME BY THE OLD TREE"
count = message.count("E")
print(count)
---
The string method `.count()` gives us the number of occurrences without
writing the counting loop ourselves.
```

</div>

<div class="dl-world" data-world="pixel-art">

A row of pixels can be described as text, with `#` for a lit pixel and `.`
for a dark one. In the cell below, can we use a loop to count the lit
pixels? How would we test the same code with an entirely dark row, or
with an empty row?

```python exec
id: your-turn-7--pixel-art
row = "..##.###..#"
count = 0

print(count)
```

```inputs
count
```

```solution
title: with what you've met so far
row = "..##.###..#"
count = 0
for pixel in row:
    if pixel == "#":
        count = count + 1
print(count)
---
Six lit pixels.
```

```solution
title: a shorter way you'll meet later
row = "..##.###..#"
count = row.count("#")
print(count)
---
The string method `.count()` gives us the number of occurrences without
writing the counting loop ourselves.
```

</div>

## Looking back

Sigma notation and an accumulator loop describe the same sum in different
ways. What choices are implicit in $\sum_{i=1}^{5} i$ but explicit in
Python? Could we calculate the same sum by visiting the integers in the
opposite order?

<div class="dl-world" data-world="secret-messages">

A challenge: someone has encrypted the message below using a Caesar
shift. We could guess the shift from letter frequencies, or search the
entire space of 26 possible shifts. How can we use nested loops to display
each candidate message beside its shift? Which candidate is readable?
Would this method still identify a unique answer for a message of just
one letter?

```python challenge
# Try every shift. Which one reads as English?
message = "WKLV LV D VHFUHW"
for shift in range(26):
    decoded = ""
    for letter in message:
        # Move each capital back by shift. Leave the spaces alone.
        decoded = decoded + letter
    print(shift, decoded)
```

</div>

<div class="dl-world" data-world="pixel-art">

A challenge: can we design a rule that lights the pixels along one
diagonal of an 8 by 8 picture? A second rule could add the other diagonal,
forming an X. Which pixels satisfy both rules when the size is 7? What
changes when the size is 8?

```python challenge
# Draw the diagonal. Which pixels are on it?
size = 8
for row in range(size):
    for column in range(size):
        # Print "#" for a pixel on the diagonal and "." for the others.
        print(".", end="")
    print()
```

</div>

Some of the loops we've written are useful in several different programs.
In [Writing your own functions](tutorial:writing-your-own-functions), we'll
see how to give a reusable piece of code a name and work with different
inputs each time we use it.

## Where to read more

Khan Academy. *Sigma Notation for Sums.*
<https://www.youtube.com/watch?v=5jwXThH6fg4>. This video shows the maths
side of the accumulator pattern, with the same $\sum$ notation on
paper.

Python Software Foundation. *The Python Tutorial — More Control Flow
Tools.* <https://docs.python.org/3/tutorial/controlflow.html>. This is the official
reference for `for`, `range()`, and the rest of Python's looping tools,
including a few this page does not have room for.

Veritasium (2021). *The Simplest Math Problem No One Can Solve: Collatz
Conjecture.* <https://www.youtube.com/watch?v=094y1Z2wpJg>. The Collatz rule halves an even positive integer or multiplies an odd
one by three and adds one. Every positive starting integer tested so far
has eventually reached 1, but a general proof remains unknown. The rule is a `while` loop in four lines. About twenty-two minutes.
