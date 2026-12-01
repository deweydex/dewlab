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

Our first example is a single line of Python. What do you expect to see
beneath the cell when the program runs?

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

To run the cell, we can press its **Run** button, or hold Ctrl and press
Enter. The first run on a page takes a few seconds while Python starts.

That single line is a complete program. A *program* describes operations
in a language that a computer can follow, and here the only operation
involves a *function* called `print()`, a named tool for displaying
values. The parentheses contain the value we want to display, while the
quotation marks identify that value as text. The output is Hello, world!

This is our starting point, whatever experience we bring to programming
or mathematics. Over the coming weeks, we will explore the relationship
between the two subjects, considering how a mathematical formula can
describe a calculation and how a program might express that same
calculation. By the end of this page, we will have experimented with
Python's arithmetic operators and used them to turn a plan of our own
into a small program.

## How this page works

Among the explanations on these pages are *cells*: boxes of Python code
that we can edit and run, with the result appearing beneath each box.
Python runs inside the browser tab, which means we can experiment with
the language without installing anything on our computers.

The "Choose a world" box beneath the title lets you explore programming
through either of two contexts:

- Secret messages: codes, ciphers and hidden messages.
- Pixel art: pictures made of small squares.

Although the explanations are the same in both worlds, many of the
problems will relate to the world you choose. Your work is saved
separately for each one, so you can explore both and return to an earlier
task whenever you like.

The next cell contains three calculations, preceded by a *comment*,
a note for the people reading the code rather than an operation for
Python to perform. A `#` outside a string begins a comment that extends
to the end of the line. As our programs develop, comments will give us
a place to record our reasoning and explain the purpose of a calculation.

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

Notice the difference between these expressions and our earlier
`print("Hello, world!")`: we use quotation marks around text, whereas
numbers and operators allow us to express a calculation directly.
Dividing 100 by 4 gives `25.0`, a floating-point number, even though
the mathematical result is a whole number. We'll explore that
distinction on the next page, when we consider the different kinds of
values we can represent in Python.

{{include: setup/when-a-cell-does-not-do-what-you-expect.md}}

## A few more things Python can do

When an expression contains several arithmetic operators, Python
interprets them according to rules of precedence, much like the
conventions you may have encountered in mathematics as BODMAS or
PEMDAS. For our examples, we can think of brackets first, then powers,
then multiplication and division, and finally addition and subtraction.

```python exec
id: order-of-operations-1
print(2 + 3 * 4)
```

```predict
type: number

What number will this cell display?
```

The result is 14, because multiplication takes precedence over addition:
Python multiplies 3 by 4, then adds 2. If we wanted the addition to
happen first, we could group the two numbers using parentheses, as in
`(2 + 3) * 4`, which gives 20.

The next cell introduces several more arithmetic operators, some of
which may be unfamiliar even if we recognise the calculations they
express. We can use the table below as a reference while experimenting
with different numbers.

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

The conventions around powers and floor division are worth investigating
in more detail, particularly if we are accustomed to different notation
on calculators or have not considered division of negative numbers.
The closer looks at [powers](tutorial:powers-in-python) and
[dividing](tutorial:dividing-in-python) develop these questions.

For now, consider floor division (`//`) and remainder (`%`) together.
If we arrange 17 objects in groups of five, we can make three complete
groups with two objects left over. The two operators express different
parts of that same calculation: `17 // 5` gives the number of groups,
and `17 % 5` gives the number of objects remaining.

This relationship gives us a way to recognise patterns, as well as a
way to count objects. An even integer, for instance, leaves no remainder
when divided by two, and the remainder after division by 24 can
represent an hour on a clock that returns to zero at midnight.

What remainder would you expect when we divide 100 by seven?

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

Seven goes into 100 fourteen times, using 98 of the objects if we
imagine them in groups of seven. That leaves two.

### Your turn

The following problems give us a chance to use arithmetic in a particular
context, choosing the operators that describe each calculation and
using `print()` to display the two answers.

<div class="dl-world" data-world="secret-messages">

Imagine a spy sending a message by tapping a key: one tap represents A,
two represent B, and so on through the alphabet, with 26 taps for Z.
How many taps would the spy need to send CAB, and how many for HELLO?
For the second word, H is the eighth letter, E the fifth, L the twelfth
and O the fifteenth.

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

A screen represents a picture using small squares called pixels.
Suppose an old games console has a screen 320 pixels wide and 240
pixels tall, while a modern phone produces photographs that measure
4000 by 3000 pixels. How many pixels does the console screen contain,
and how many times as many pixels does the photograph contain?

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

An *algorithm* is a procedure consisting of precisely described steps
for solving a problem or carrying out a task. Many of the things we
do every day involve procedures that we can describe in this way,
though we might discover when writing them down that we have been
making some decisions without thinking about them. Here is a possible
procedure for making a cup of tea:

1. Fill the kettle with water.
2. Switch the kettle on.
3. While the water has not boiled, wait.
4. Pour the water into a cup containing a tea bag.
5. Wait three minutes.
6. Take the tea bag out.

The sequence begins with a kettle, water, a cup and a tea bag, and
describes how we arrive at a cup of tea. Step 3 differs from the
others: rather than describing an operation that happens once, the
step describes waiting for as long as a certain condition remains
true.

This is an example of a *loop*, a step or group of steps that repeats.
In our tea-making algorithm, the water reaching boiling point brings
the loop to an end. Later, in
[Repeating steps with loops](tutorial:repeating-yourself), we will
consider how to express conditions like this one in Python.

When we design an algorithm for a computer, the amount of detail we
need will depend partly on the operations available to us and partly
on what the computer already knows. We can investigate this even
with a familiar activity, such as making breakfast, travelling to
college or logging in to a computer. How would we describe the
activity to someone attempting each step for the first time, and
which decisions would we need to make explicit?

There is room to explore an example of your own on paper, or in
**Your notes** in the **Notes** panel at the top right of the page.

## Pseudocode: planning before coding

Before deciding how to write an algorithm in Python, we can work
through the steps in ordinary language. We call such a description
*pseudocode*: a plan for a program, sometimes written with a little
of the structure of code, but intended for the person designing or
reading the program. One advantage of planning in this way is that
we can investigate the problem before we need to know how to express
every operation in a particular programming language.

Suppose we want to find the point halfway across and halfway down a
wall measuring 320 centimetres by 240 centimetres. Our plan might
look something like this:

```
GET the width and the height of the wall
DIVIDE the width by 2, to find the middle across
DIVIDE the height by 2, to find the middle down
DISPLAY both
```

We can then express the same plan in Python, associating the two
dimensions with the names `width` and `height`. We will explore
these associations in more detail on the next page,
[Variables, data types and text](tutorial:storing-and-computing).

```python exec
id: pseudocode-planning-before-coding-1
# Find the middle of a wall
width = 320
height = 240
print(width // 2, height // 2)
```

Here the comma between the two expressions in `print()` lets us
display both calculated values, separated by a space.

Throughout these tutorials, we will often work in three stages:

1. Considering what a program needs to achieve and what information
   we have available.
2. Describing a possible approach in pseudocode, perhaps with a few
   examples to investigate.
3. Expressing the plan in Python and comparing the program's
   behaviour with our expectations.

The stages need not always happen in that order. Experimenting with
a piece of Python might reveal something about the problem that we
had not considered in our plan. As the problems grow more complex,
pseudocode gives us something to return to and revise when our
understanding changes.

### Your turn

For this next problem, we can use the cell for both planning and
programming, with a comment beginning with `#` for each step of the
plan. Once we have an approach, we can explore how closely the
Python implementation corresponds to that description.

<div class="dl-world" data-world="secret-messages">

Messages have sometimes been transmitted in blocks of five letters
to conceal the lengths of individual words. Given a message containing
47 letters, how many complete blocks can we make, and how many letters
will remain for a shorter final block?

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

Suppose we are filling a row of 50 pixels with tiles that are each
eight pixels wide. We want to know both how many whole tiles fit
and how many pixels remain uncovered at the end of the row.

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

We have explored two ways of expressing division in Python, each of
which answers a different kind of question. Looking back at our
examples, where would ordinary division be useful, and where would
we instead need to know the number of complete groups?

Imagine a clock showing 22:00. We would like to know the time five
hours later, and then forty hours later. Rather than describing
separate calculations for every possible hour, could we use an
arithmetic operator to express the repeating cycle of the clock?

```python challenge
# It is 22:00. What time will it be 5 hours later?
# Can one operator make the hours go back to 0 after 23?
now = 22
later = now + 5
print(later)
```

On the next page,
[Variables, data types and text](tutorial:storing-and-computing),
we will develop ways of giving the values in our calculations names,
so that a program can work with different information without our
having to rewrite the calculation itself.

## Where to read more

Downey, A. B. (2015). *Think Python: How to Think Like a Computer Scientist*
(2nd ed.). Green Tea Press. Free at <https://greenteapress.com/wp/think-python-2e/>.
Chapters 1 and 2 explore the topics from this tutorial in more depth.

Python Software Foundation. *The Python Tutorial*, sections 3.1 and 3.1.1.
<https://docs.python.org/3/tutorial/introduction.html>. The official
reference describes the arithmetic operators and their behaviour,
including `//` and `%`.

Khan Academy. *Intro to algorithms*.
<https://www.khanacademy.org/computing/computer-science/algorithms>. These
lessons explore algorithms with examples and exercises.

CrashCourse (2017). *Intro to Algorithms: Crash Course Computer Science
#13.* <https://www.youtube.com/watch?v=rL8X2mlNHPM>. An eleven-minute video
exploring what makes a procedure an algorithm, using examples of sorting
and route finding.
