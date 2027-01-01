---
title: "When Python says no: reading error messages"
year: "2026-2027"
version: 2026.12.29.1
covers:
  the-last-line-first:
    covers: [PDP-LO9]
  a-move-from-another-space:
    covers: [PDP-LO9]
    touches: [PDP-LO4]
  following-the-trail-back:
    covers: [PDP-LO9]
    touches: [PDP-LO5]
  mistakes-python-finds-before-it-starts:
    covers: [PDP-LO9]
  compilers-linkers-and-python:
    covers: [PDP-LO9]
  which-question-is-the-error-asking:
    covers: [PDP-LO9]
---

# When Python says no: reading error messages

A display is meant to show the last digit of 2026. Python stops
on the second line, before a single digit appears. How much can
we find out from the message alone?

We’ll follow a missing letter, a number stored as text and a
screen with a width of zero. Several cells contain deliberate
mistakes. Each time, we can use the message to choose one change
and test the result.

> **The space we’re in.** Python checks the grammar of the whole
> cell before running any lines. Once the cell starts, an error
> can stop the run partway through. Watch for anything the cell
> managed to print before stopping.

## Warm-up

We’ll use a row of pixels and two ways of dividing numbers.

```question
id: when-python-warm-up-1
type: fill-in-the-blank

In [Everything is ones and zeros](tutorial:everything-is-ones-and-zeros),
`pixel_row(5)` gives the string "{.#.#}".
```

```question
id: when-python-warm-up-2
type: multiple-choice
answer: 2

In [Numbers a computer can hold](tutorial:numbers-a-computer-can-hold),
what kind of number does Python give for `7 / 2`?

- an int
  - Two slashes give us `7 // 2`, which is the integer `3`.
- a float
  - `7 / 2` gives `3.5`. Even `8 / 2` gives a float, `4.0`.
- a string
  - `7 / 2` gives a number. The quotes in `"3.5"` would make the result text.
```

## The last line first

The remainder after dividing 2026 by 10 gives us the ones
digit. Before running the cell, see if you can spot which
name Python will have trouble finding.

```python exec
id: when-python-last-line-1
number = 2026
ones = numbr % 10
print(ones)
```

A *traceback* shows how the program reached the point where
Python stopped. Here’s one way the report can look. The marks
under the code and the spelling suggestion can vary.

<div class="dl-drawn dl-traceback">
<p class="dl-tb-edge">The top says a report is starting.</p>
<div class="dl-tb-body">
<div class="dl-tb-row"><code>Traceback (most recent call last):</code></div>
<div class="dl-tb-row"><code>  File "&lt;cell when-python-last-line-1&gt;", line 2, in &lt;module&gt;</code><span class="dl-tb-note">which cell, and which line</span></div>
<div class="dl-tb-row dl-tb-failed"><code>    ones = numbr % 10</code><span class="dl-tb-note">a copy of that line</span></div>
<div class="dl-tb-row dl-tb-failed"><code>           ^^^^^</code><span class="dl-tb-note">the part Python could not use</span></div>
<div class="dl-tb-row dl-tb-error"><code>NameError: name 'numbr' is not defined. Did you mean: 'number'?</code></div>
</div>
<p class="dl-tb-edge">The last line says what went wrong. Read it first.</p>
</div>

Let’s start at the bottom. **NameError** tells us Python
couldn’t find a name. After the colon we can see the exact
spelling Python looked for, `numbr`. Sometimes Python also
suggests a similar name.

Now look just above the message. Line 2 tells us where Python
needed `numbr`. Line 1 gave a value to `number`. A single missing
letter makes those two different names.

What about `ones`? Python has to work out the right-hand side
before assigning the result. On this run, `ones` never gets
a new value.

<aside class="dl-note" id="when-python-note-bug">

**The first bug.** Engineers called faults "bugs" long before
computers. Thomas Edison used the word in the 1870s. In 1947, the team
working on the Harvard Mark II computer found a real moth stuck in one
of its switches. They taped it into their logbook, under the words
"First actual case of bug being found." The page is now in the
Smithsonian's National Museum of American History.

</aside>

### Your turn

1. With the spelling corrected, does the cell print `6`?
2. Try changing `print` to `Print`. Which name does Python say
   is missing now? Switching back to a small `p` lets us check
   whether capital letters matter even for built-in names.

## A move from another space

In [Four questions for any puzzle](tutorial:four-questions),
`*` could multiply numbers or repeat text. The meaning of `+`
also depends on the values on either side. We can add two
numbers or join two *strings*{.term}.

Here we want the display to read `Ones digit: 6`. What kinds
of value will `+` have to work with?

```python exec
id: when-python-other-space-1
ones = 6
print("Ones digit: " + ones)
```

The last line gives us a word for joining text.

```text
TypeError: can only concatenate str (not "int") to str
```

**Concatenate** means join end to end. Python calls a string
`str` and a whole number *int*{.term}. Here the `TypeError`
tells us we’ve tried to join text to an integer.

We have a choice. To make one string, we can convert the digit
to text with `str()` and join the two strings. To show both
values on screen, we can pass them separately to `print`.

Both lines below give the same spacing. Where does the space
after the colon come from in each line?

```python exec
id: when-python-other-space-2
ones = 6
print("Ones digit: " + str(ones))
print("Ones digit:", ones)
```

The first line of output gets its space from inside the quotes.
In the second, `print` puts a space between the values by default.

Now suppose we read `2026` from a text box. The digits look
familiar, but the quotes make a difference. Will the remainder
calculation still give us `6`?

```python exec
id: when-python-other-space-3
number = "2026"
print(number % 10)
```

Python reports a problem with *formatting*.

```text
TypeError: not all arguments converted during string formatting
```

With integers, `%` gives a remainder. With a string on the
left, `%` looks for places to insert values into text. For
example, `"Digit %s" % 6` fills the gap marked `%s` and gives
`"Digit 6"`. In `"2026"` there’s no gap for the `10`.

### Your turn

We can keep the text from the box and convert the digits with
`int("2026")`. Where would you put the conversion so the display
shows `6`? You could change the assignment or the calculation.

For text such as `"2.5"`, `float()` lets us keep the fractional
part.

## Following the trail back

Can two screens of different widths put *pixel*{.term} 37 in
the same row? Let’s number the pixels from 0, going from left
to right across each row. The top row is row 0.

As in [Numbers a computer can hold](tutorial:numbers-a-computer-can-hold),
`row_of` counts how many full rows come before the pixel.
`show_position` calls `row_of` and prints the result.

The last line gives the screen a width of 0. Where will Python
first need the width for a calculation?

```python exec
id: when-python-trail-1
def row_of(pixel, width):
    return pixel // width


def show_position(pixel, width):
    print("Pixel", pixel, "is in row", row_of(pixel, width))


show_position(37, 0)
```

Three places appear in the traceback.

```text
Traceback (most recent call last):
  File "<cell when-python-trail-1>", line 9, in <module>
    show_position(37, 0)
    ~~~~~~~~~~~~~^^^^^^^
  File "<cell when-python-trail-1>", line 6, in show_position
    print("Pixel", pixel, "is in row", row_of(pixel, width))
                                       ~~~~~~^^^^^^^^^^^^^^
  File "<cell when-python-trail-1>", line 2, in row_of
    return pixel // width
           ~~~~~~^^~~~~~~
ZeroDivisionError: integer division or modulo by zero
```

The last line names a **ZeroDivisionError**. The message mentions
both integer division (`//`) and modulo (`%`, the remainder).
Neither works with zero on the right. Which operation did we use?

Reading upwards from the error takes us back through the calls.

1. On line 2, `row_of` tried to divide 37 by zero.
2. On line 6, `show_position` passed the width to `row_of`.
3. On line 9, `show_position(37, 0)` supplied the zero. The label
   `<module>` means we’re outside the functions.

The division on line 2 works for a screen with a positive whole
number of pixels per row. We can test that idea by changing
just the width on line 9.

### Your turn

With 10 pixels per row, pixel 37 is in row 3. How many other
whole-number widths would put pixel 37 in row 3? You could vary
the width in the cell or sketch where rows 3 and 4 begin.

<details class="dl-answer"><summary>Where the row changes</summary>

Two other widths work. At 11 pixels across, row 3 runs from
pixel 33 to 43. At 12 across, row 3 runs from 36 to 47.

At 9 across, row 4 has already started by pixel 37. At 13
across, row 3 only starts at pixel 39. Narrower screens put
pixel 37 in row 4 or later, and wider screens put the pixel
in row 2 or earlier.

</details>

Let’s follow a call into the *toolkit*{.term}. The third
argument (the third value we pass to `digit_at`) sets the base.
Can you trace the divisor back to a value in the call below?

```python exec
id: when-python-trail-2
print(digit_at(2026, 1, 0))
```

The reference function divides by the base raised to the
power of the place. Here the divisor is zero to the power
of one, which is zero.

For decimal digits the base is 10. Place 0 gives the ones, so
`digit_at(2026, 1, 10)` gives the tens digit, `2`. If your saved
function behaves differently, you can choose **Reference** beside
**My code** above the first code cell, then run the call again.
Switching back restores the use of your own functions.

## Mistakes Python finds before it starts

So far the mistakes have come to light while the code was
running. Here the last line is incomplete. Will we see
`Starting the display` before the error?

```python exec
id: when-python-before-1
print("Starting the display")
digit = 7
print("Showing:", digit
```

The first line prints nothing. Python points to line 3.

```text
  File "<cell when-python-before-1>", line 3
    print("Showing:", digit
         ^
SyntaxError: '(' was never closed
```

*Syntax* is the grammar of a language. In this cell an opening
bracket has no closing partner. Python finds the `SyntaxError`
before the cell starts, so there are no calls to trace back.

We can test the difference with one more change. Once the
bracket is closed, try spelling `digit` as `digt` on line 3
only. Which line of output now appears before the error?

Spaces can also be part of Python’s grammar. We *indent* the
lines of a function by moving them in from the left. Where
should the function body start here?

```python exec
id: when-python-before-2
def ones_digit(number):
return number % 10
```

```text
IndentationError: expected an indented block after function definition on line 1
```

An **IndentationError** is a kind of `SyntaxError`. Four spaces
before `return` put the line inside the function. The repaired
cell defines a function without calling it, so a successful run
prints nothing.

### Your turn

The indentation is in place this time. Can you use the last
line of the message and the `^` mark to find the missing
character? After the repair the call should print `6`.

```python exec
id: when-python-before-3
def ones_digit(number)
    return number % 10


print(ones_digit(2026))
```

```hint
Compare the end of the `def` line with the one in the previous
cell. Which mark introduces the function body?
```

## Compilers, linkers and Python

The same habit of looking for a clue and a location helps
with other languages. In C, a *compiler* checks and translates
source code, often one file at a time. Here’s a message we
might see before the program runs.

```text
display.c:6:5: error: expected ';' before 'return'
```

The compiler reached `return` on line 6, column 5 of `display.c`.
The missing semicolon might belong at the end of line 5.

A *linker* joins compiled pieces of a program. Suppose one file
declares a function called `draw_digt` and calls it, but the
only definition we supply is for `draw_digit`. The linker might
report the name it couldn’t match.

```text
undefined reference to `draw_digt'
```

Python compiles a cell before running it. A missing bracket
can stop the cell at this stage. Python looks up a name like
`numbr` when the calculation runs. A `NameError` and the
linker message both give us a spelling to check, but the
timing is different.

| Clue | Python cell | C program |
|---|---|---|
| Where did the check fail? | Line 3 in the cell | Line 6, column 5 in `display.c` |
| Which mark is missing? | Closing bracket | Semicolon |
| When was a name missing? | While running the calculation | While linking the compiled files |

## Which question is the error asking?

The four questions can lead us to different parts of a
program. Asking “What does this space let us do?” takes us
to the division by zero. Asking “What is promised?” takes us
back to the call where we supplied the width.

A useful first step is to read the kind of error and the
message on the last line. From there, we can find the line
where Python stopped and follow a value back to its source.
Changing one thing at a time lets us see which change helped.

### Your turn

Pixel 13 belongs in row 3, column 1 on a screen four pixels
wide. Both counts start at zero. Three mistakes stand between
us and `Row 3 column 1`.

Before the first run, which mistake do you expect Python to
report first? After each repair, see whether the next message
points to the same line. Once the display works, how could
you check the position by counting pixels?

```python exec
id: when-python-routine-1
width = "4"
pixel = 13
row = pixel // width
column = pixel % width
print("Row", row, "column", colum
```

```hint
Can Python read the whole cell yet? The order of the checks
matters as much as the order of the lines.
```

```hint
after: 10 errors
title: some steps
1. The first message is a SyntaxError. Which bracket was never closed?
2. The next is a TypeError on line 3. What kind of value is `width`?
3. The last is a NameError. Which name did we define on line 4?

Row 3 begins at pixel 12. How far along the row is pixel 13?
```

<details class="dl-why"><summary>Why this way?</summary>

The first message points to the last line. After one repair,
Python stops two lines earlier. Following the messages in
order lets us see when Python checks the grammar and when
the calculation actually starts. We can use the same test
later, even when the program is too long to follow line by line.

</details>

## Four questions, looking back

| Question | On this page |
|---|---|
| What is named here? | `number` and `numbr` are different names. |
| What is promised? | `row_of` expects a positive whole number for the width. |
| What happens when? | Python checks the grammar before running the cell. The traceback lists calls with the most recent last. |
| What does this space let us do? | `%` finds a remainder with integers and fills gaps with text on the left. |

## What we have now

| Term | What it means |
|---|---|
| traceback | The sequence of calls leading to an error. Read back up from the message to follow the calls. |
| `NameError` | Python couldn’t find a name where we used it. |
| `TypeError` | An operation received the wrong kind of value, or a call didn’t match the function’s inputs. |
| `ZeroDivisionError` | We tried to divide by zero or take a remainder with a divisor of zero. |
| `SyntaxError` | In these examples the cell breaks a grammar rule before any line can run. |
| `IndentationError` | The spacing at the start of a line breaks a rule about grouping lines. |
| `str()`, `int()`, `float()` | `str(6)` gives `"6"`, `int("6")` gives `6` and `float("2.5")` gives `2.5`. |
| compiler, linker | A compiler translates source code. A linker joins compiled pieces. |

In the practice problems, a game is meant to double the number
of lives. Can the program run and still give the wrong answer?
The [mixed problems](tutorial:mixed-instructions-for-a-machine)
bring together the ideas from Unit 1.

## Where to read more

[Reading an error message](tutorial:reading-an-error-message)
includes examples where the program runs but gives the wrong
answer.

The Python guide to
[built-in exceptions](https://docs.python.org/3/library/exceptions.html)
groups related errors and explains what can cause them.
