---
title: "Algorithms, pseudocode and your first Python"
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  what-is-an-algorithm:
    covers: [MIT-6.1, PDP-LO2]
  pseudocode-planning-before-coding:
    covers: [PDP-LO5, PDP-LO6]
  a-few-more-things-python-can-do:
    covers: [PDP-LO4]
---

# Algorithms, pseudocode and your first Python

Our first example is a single line of Python. What output do you expect
to see beneath the code cell?

```python exec
id: hello-1
print("Hello, world!")
```

```predict
What will appear under the cell?

- Hello, world!
  - `print` shows the text inside the quotes.
- "Hello, world!"
  - The quotes tell Python where the text starts and ends. Are they part
    of the text?
- print("Hello, world!")
  - This is what you would see if Python displayed the source code rather
    than executing the line.
```

To run a cell, press its **Run** button, or hold Ctrl and press Enter. The
first run on a page takes a few seconds, while Python starts.

That single line is a complete program. A *program* is a set of instructions
written in a language that a computer can follow. Here we use a *function*
called `print()`: a named tool for displaying values. The parentheses
hold the value we want to display, and the quotes identify that value as text.
The output is the text itself: Hello, world!

This is our starting point for programming, whatever experience we have
with computers or maths. Over the coming weeks, we'll explore how the two
subjects relate: a mathematical formula, for example, can describe a
calculation that we might express as a program.

We'll begin by experimenting with Python's arithmetic operators. By the
end of this page, we'll have planned a small program in ordinary language
and expressed that plan in Python.

## How this page works

Between the explanations are *cells*: small boxes of Python that we can
edit and run. The result appears beneath each cell. Python runs inside
this browser tab, so we can begin experimenting without installing anything.

The "Choose a world" box beneath the title lets you explore programming
through either of two contexts:

- Secret messages: codes, ciphers and hidden messages.
- Pixel art: pictures made of small squares.

Both worlds share the same explanations, with different problems to solve.
Your work in each world is saved separately, so you're welcome to explore
both and return to an earlier task at any point.

The next cell contains three calculations. Above them is a *comment*:
a note for people reading the code. In Python, a `#` outside a string
marks the beginning of a comment, which continues to the end of the line.
Comments help us explain our thinking.

What result do you expect from the final calculation?

```python exec
id: how-this-page-works-1
# Python can do arithmetic too.
print(2 + 3)
print(10 * 7)
print(100 / 4)
```

```predict
What will the last line show?

- 25
  - 100 shared into 4 is 25, a whole number.
- 25.0
  - Division in Python always gives a number with a decimal point.
- 100 / 4
  - Without quotes, Python evaluates the division rather than displaying
    the expression.
```

Compare these calculations with `print("Hello, world!")`. Quotes identify
text, whereas numbers in a calculation are written directly. The expression
`100 / 4` produces `25.0`: dividing integers with `/` produces a
floating-point number, even when the mathematical answer is whole.
We'll explore the difference between these kinds of number on the next page.

{{include: setup/when-a-cell-does-not-do-what-you-expect.md}}

## A few more things Python can do

Python does a calculation in a fixed order, the same one you may
know from school as BODMAS or PEMDAS: brackets first, then powers, then
multiplication and division, then addition and subtraction.

```python exec
id: order-of-operations-1
print(2 + 3 * 4)
```

```predict
type: number

What number will this cell display?
```

The result is 14: Python multiplies 3 by 4 to get 12, then adds 2.
Brackets let us change the order of operations. With `(2 + 3) * 4`,
the addition happens first and the result is 20.

The next cell introduces four more arithmetic expressions. How do their
results change when we use different numbers? The table below gives us
a reference for the operators as we experiment.

```python exec
id: more-operators-1
print(2 ** 3)      # a power: 2 to the power of 3
print(17 / 5)      # division
print(17 // 5)     # floor division: how many whole 5s fit into 17
print(17 % 5)      # remainder: what is left over
```

| Operator | What it does | Example | Result |
|---|---|---|---|
| `+` | addition | `17 + 5` | `22` |
| `-` | subtraction | `17 - 5` | `12` |
| `*` | multiplication | `17 * 5` | `85` |
| `/` | division | `17 / 5` | `3.4` |
| `//` | floor division: divides, then rounds down to a whole number | `17 // 5` | `3` |
| `%` | remainder, also called modulo | `17 % 5` | `2` |
| `**` | power | `2 ** 3` | `8` |

Two of these hold surprises: `**` is not the only sign people use for a
power, and `//` does something unexpected with negative numbers. The
closer looks at [powers](tutorial:powers-in-python) and at
[dividing](tutorial:dividing-in-python) test both.

Floor division (`//`) and remainder (`%`) work as a pair. Five goes into
17 three times, with 2 left over. The expression `17 // 5` counts those
three groups of five, while `17 % 5` gives us the remaining two.

Remainders help us recognise patterns. Even numbers have a remainder of
zero when divided by two, and the remainder after division by 24 can
describe the hour on a 24-hour clock.

With that in mind, what remainder would you expect from the calculation
in the next cell?

```python exec
id: remainder-1
print(100 % 7)
```

```predict
type: number

What remainder will this cell display?
```

```hint
after: unsure
How many whole 7s fit into 100? Try `100 // 7` first. What is left once
those 7s are taken away?
```

Seven goes into 100 fourteen times, which uses up 98, so 2 is left over.

### Your turn

In the cell for your chosen world, the goal is to calculate both answers
using the operators we've explored and display each result with `print()`.

<div class="dl-world" data-world="secret-messages">

A spy sends a message by tapping a key: one tap for A, two for B, three for
C, and so on, up to 26 taps for Z. How many taps does the word CAB take?
Then, how many does HELLO take, where H is the 8th letter, E the 5th, L the
12th and O the 15th?

```python exec
id: your-turn-1--secret-messages
# How many taps for CAB?

```

```hint
C is the 3rd letter, A the 1st and B the 2nd. Can you add them in one
`print()`?
```

```solution
print(3 + 1 + 2)
print(8 + 5 + 12 + 12 + 15)
---
CAB takes 6 taps, and HELLO takes 52. Writing each letter's number in the
sum, rather than the total you found, shows where the answer came
from.
```

</div>

<div class="dl-world" data-world="pixel-art">

A screen draws a picture out of small squares called pixels. An old games
console had a screen 320 pixels wide and 240 tall. How many pixels is that?
Then, a phone photo is 4000 by 3000 pixels. How many times more pixels is
that?

```python exec
id: your-turn-1--pixel-art
# How many pixels on the old screen?

```

```hint
A picture 320 wide and 240 tall is 240 rows of 320. Which operator finds
240 lots of 320?
```

```solution
print(320 * 240)
print(4000 * 3000 / (320 * 240))
---
The old screen has 76,800 pixels, and the photo has 12 million, about 156
times more. The brackets group the calculation of the old screen's pixel count,
which becomes the divisor.
```

</div>

## What is an algorithm?

An *algorithm* is a list of clear steps that complete a task. Each step has
only one meaning. We follow algorithms every day without thinking about
them. Here is one for making a cup of tea:

1. Fill the kettle with water.
2. Switch the kettle on.
3. While the water has not boiled, wait.
4. Pour the water into a cup containing a tea bag.
5. Wait three minutes.
6. Take the tea bag out.

This algorithm begins with a kettle, water, a cup and a tea bag. The
sequence of steps has a clear endpoint: a cup of tea.

Step 3 is different from the others. "While the water has not boiled, wait"
repeats the waiting until the water boils. This is an example of a *loop*: a step, or a
group of steps, that repeats. Here, the water boiling is the condition
that brings the loop to an end. We write loops in
Python in [Repeating steps with loops](tutorial:repeating-yourself).

When we program, we need to express our algorithms precisely enough for
the computer to carry out each step. Even a familiar activity can reveal
how much detail that requires.

What is something you do most days? Making breakfast, getting to college
or logging in to a computer might be a good starting point. Could you
describe that activity as a sequence of numbered steps? How much
detail would somebody attempting the activity for the first time need? You could write
the steps on paper, or in **Your notes**, in the **Notes** panel at the top
right of the page.

## Pseudocode: planning before coding

Before writing Python, we can work out the steps in ordinary language.
*Pseudocode* is a plan for a program, sometimes written with a little
code-like structure. Its audience is the person designing or reading the
program. Planning this way helps us focus on the problem before we think
about the details of Python syntax.

Here is a plan for finding the middle of a wall 320 centimetres wide and 240
centimetres tall:

```
GET the width and the height of the wall
DIVIDE the width by 2, to find the middle across
DIVIDE the height by 2, to find the middle down
DISPLAY both
```

The same plan can be expressed in Python, with the numbers stored under
the names `width` and `height`. The next page,
[Variables, data types and text](tutorial:storing-and-computing), explains
how names like these work.

```python exec
id: pseudocode-planning-before-coding-1
# Find the middle of a wall
width = 320
height = 240
print(width // 2, height // 2)
```

A comma between two values inside `print()` shows both, with a space between
them.

This is the way of working we use all through these pages:

1. We work out what the program needs to achieve.
2. We describe a possible solution in pseudocode.
3. We translate that plan into Python.

As the problems become more complex, a written plan gives us something
to return to when we lose track of how the pieces fit together.

### Your turn

For this task, we'll develop a plan and a program in the cell below.
The plan can take the form of one comment for each step, beginning with
`#`. Once we have a sequence that makes sense, we can translate those
steps into Python. How closely does the finished code follow your plan?

<div class="dl-world" data-world="secret-messages">

Spies used to send messages in blocks of five letters, so nobody listening
could count the words. A message has 47 letters. How many full blocks of
five letters can we make? Then, how many letters are left over for the last one?

```python exec
id: your-turn-2--secret-messages
# Plan first, as comments. Then the Python.

```

```hint
Which operator counts how many whole fives fit, and which one gives what is
left over? Both are in the table above.
```

```solution
# GET the number of letters
# DIVIDE by 5, keeping only the whole blocks
# FIND the remainder, the letters left over
letters = 47
print(letters // 5)
print(letters % 5)
---
Nine full blocks, and two letters left over for a short last block.
```

</div>

<div class="dl-world" data-world="pixel-art">

Suppose we fill a row of 50 pixels with tiles that are each 8 pixels
wide. How many whole tiles fit? Then, how many pixels are left over
at the end?

```python exec
id: your-turn-2--pixel-art
# Plan first, as comments. Then the Python.

```

```hint
Which operator counts how many whole 8s fit into 50, and which one gives
what is left over? Both are in the table above.
```

```solution
# GET the width of the row
# DIVIDE by the width of a tile, keeping only the whole tiles
# FIND the remainder, the pixels left over
row = 50
print(row // 8)
print(row % 8)
---
Six whole tiles, and two pixels left over at the end.
```

</div>

## Looking back

`/` and `//` both divide. When would you want each one? Can you think of
a question on this page where only one of them gives an answer that makes
sense?

A clock shows 22:00. What time will the clock show five hours later?
What about forty hours later? One of the operators on this page can help
us express the cycle of 24 hours in a single calculation.

```python challenge
# It is 22:00. What time will it be 5 hours later?
# Can one operator make the hours go back to 0 after 23?
now = 22
later = now + 5
print(later)
```

The next page, [Variables, data types and text](tutorial:storing-and-computing),
explores how to give values names and work with pieces of text.

## Where to read more

These resources offer different ways to explore Python arithmetic,
pseudocode and algorithms.

Downey, A. B. (2015). *Think Python: How to Think Like a Computer Scientist*
(2nd ed.). Green Tea Press. Free at <https://greenteapress.com/wp/think-python-2e/>.
Chapters 1 and 2 cover this tutorial's topics at greater length, and the book is
written for exactly this audience.

Python Software Foundation. *The Python Tutorial*, sections 3.1 and 3.1.1.
<https://docs.python.org/3/tutorial/introduction.html>. This is the official
reference for the arithmetic operators, including the exact behaviour of `//` and `%`.

Khan Academy. *Intro to algorithms*.
<https://www.khanacademy.org/computing/computer-science/algorithms>. These lessons offer a more gradual introduction, with exercises.

CrashCourse (2017). *Intro to Algorithms: Crash Course Computer Science
#13.* <https://www.youtube.com/watch?v=rL8X2mlNHPM>. The video explores what makes a set of steps an algorithm, using
sorting and route finding as examples.
The video is about eleven minutes long.
