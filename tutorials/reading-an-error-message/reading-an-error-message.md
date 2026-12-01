---
title: "Reading an error message"
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  three-kinds-of-wrong:
    covers: [PDP-LO9]
  errors-python-catches-before-it-starts:
    covers: [PDP-LO9]
  errors-that-happen-while-it-runs:
    covers: [PDP-LO9]
  reading-a-traceback:
    covers: [PDP-LO9]
  when-nothing-looks-wrong:
    covers: [PDP-LO9]
---

# Reading an error message

What happens when Python encounters a name that has not been
defined? In the following example, we can investigate both what
Python does when the problem arises and what happens to the
operations we intended to perform afterwards.

How far do you expect the program to get?

```python exec
id: a-first-error-1
count = 3
message = "Hello"
print(mesage)
```

The report includes `NameError: name 'mesage' is not defined`,
and some versions of Python may suggest `message`. We can see
that the third line contains a spelling different from the one
we used in the assignment on the previous line. Python has
successfully executed the first two assignments, but cannot
find a value associated with the name used in the third.

As we develop larger programs, we will encounter many situations
in which the code we have written behaves differently from what
we expected. Learning to interpret an error message gives us
one way of investigating such a situation, rather than having to
guess which part of our program needs attention. In this tutorial,
we will explore several kinds of error, including the ones for
which Python cannot give us a message at all.

## Three kinds of wrong

When a *program*{.term} behaves unexpectedly, our investigation
will depend in part on whether Python was able to interpret
and execute the code. We can distinguish three useful categories.

A *syntax error* concerns the grammatical rules of the language:
a missing colon after an `if`, for example, prevents Python
from interpreting the structure of the statement. Because
Python detects such problems while parsing the cell, none of
the statements in that cell can begin to execute.

A *runtime error* arises when Python has been able to interpret
the code but encounters an operation that cannot be performed
with the supplied values. A division by zero or an attempt to
convert the string `"hello"` into an integer might produce
such an error. Unless the resulting exception is handled,
execution stops and Python produces an error report.

A *logical error*, or logic error, gives us a different problem:
the code may be grammatically correct and may run successfully,
but the calculation or decision does not correspond to what
we intended. We therefore need some way to compare the
program's behaviour with our understanding of the problem.

| Kind | What happens | How we discover the error |
|---|---|---|
| syntax error | nothing in the cell runs | Python, during parsing |
| runtime error | execution stops if the error is unhandled | Python, during execution |
| logical error | the program can finish with an unintended result | tests, observation or review |

## Errors Python catches before it starts

We can begin with a small example in which Python cannot parse
an `if` statement. What information does the resulting message
provide, and how might that information help us identify the
part of the code that needs attention?

```python exec
id: errors-python-catches-before-it-starts-1
hours = 12
if hours > 10
    print("That is a long day")
```

Three parts of the report are particularly useful:

- The **line number**, which gives us a starting point.
- The **source line**, often with a marker identifying an
  expression or position.
- The **kind of error**, here `SyntaxError`, and its description.

In recent versions of Python, the description may be as specific
as `expected ':'`. We can compare the marked line with the
structure of an `if` statement from our previous tutorial to
understand why Python expected a colon at that point.

Sometimes the reported location will be a little further along
in the program than the actual cause of the problem, because
the parser may discover a difficulty only when trying to
interpret a subsequent character or line. If the marked part
of the code appears correct, the preceding lines may provide
a useful place to continue our investigation.

### Your turn

Each of the next four programs contains a syntax error, and
we have a chance to investigate the kinds of information
Python provides in different circumstances. For each example,
we might work through the following stages:

1. Examining the error message and locating the relevant part
   of the code.
2. Forming an explanation of the problem and considering what
   change would address the cause.
3. Trying the change and comparing the resulting behaviour
   with our explanation.

```python exec
id: syntax-your-turn-1
# 1. A misspelled keyword
hours = 12
iff hours > 10:
    print("That is a long day")
```

```python exec
id: syntax-your-turn-2
# 2. A string that is never closed
name = "Alice
print(name)
```

```python exec
id: syntax-your-turn-3
# 3. A line that is not indented
hours = 12
if hours > 10:
print("That is a long day")
```

```python exec
id: syntax-your-turn-4
# 4. A bracket that is opened and not closed
result = (5 + 3
print(result)
```

In the first example, the marker may appear near `hours`
even though the underlying problem is the preceding word
`iff`. Because Python treats `iff` as a name rather than
as the keyword `if`, the two names together do not form
a valid statement.

The third example concerns indentation, which in Python
expresses the structure of a program. An `IndentationError`
is a kind of `SyntaxError`, and the message here may refer
either to the `if` on line 3 or to the statement on line 4
that should have been part of its body. The initial
*comment*{.term} counts as line 1.

The final example gives us another way to see why the location
of an error can differ from its cause. Since an open parenthesis
allows an expression to continue over several lines, Python
may read further into the cell before discovering that the
parenthesis was never closed. Recent versions can identify
the opening parenthesis directly, whereas another version or
language might indicate the later position where parsing failed.

## Errors that happen while it runs

When an error occurs during execution, the program may have
performed a number of operations before reaching the one
that cannot be completed. Looking at the following example,
which of the two calls to `print()`, if any, would you expect
to produce output?

```python exec
id: runtime-errors-1
price = 12
print("The price is", price)
print("With delivery:", price + delivery)
```

The first call displays the price, because the name `price`
has already been associated with a value. To make the second
call, Python needs to evaluate the expression
`price + delivery`, but has no value associated with
`delivery`. The resulting error interrupts the program at
that point, without undoing the output of the earlier call.

There are several kinds of runtime error that we can already
encounter using the operations we have met:

| Error | What it means |
|---|---|
| `NameError` | Python could not find a value associated with a name. |
| `TypeError` | The operation does not support the type or combination of types supplied, such as adding an integer to a string. |
| `ValueError` | The operation accepts the type of the supplied value, but not that particular value, as when `int("hello")` cannot interpret the text as an integer. |
| `ZeroDivisionError` | A division or remainder operation used zero as its divisor. |

In the case of a misspelled name, Python might offer a
suggestion such as `Did you mean: 'score'?`. Since the
similarity between two names does not establish that they
refer to the same intended information, we can treat that
suggestion as a possible explanation and check the values
involved.

### Your turn

Each of the next four cells raises an exception of one of
the kinds in the table. The comment at the end of each
cell provides a place to record a prediction and, perhaps
more importantly, our reasoning about the operation that
might fail. Once we have compared those predictions with
Python's messages, could we develop working versions of
the programs? The appropriate changes may depend on the
results we want the programs to produce.

```python exec
id: runtime-your-turn-1
number = "10"
print(number + 2)
# I think it raises:
```

```python exec
id: runtime-your-turn-2
count = int("not a number")
print(count)
# I think it raises:
```

```python exec
id: runtime-your-turn-3
animal = "OTTER"
print(anmal)
# I think it raises:
```

```python exec
id: runtime-your-turn-4
distance = 480
hours = 0
print("Speed:", distance / hours)
# I think it raises:
```

Although the first two examples both involve strings,
the exceptions tell us about different problems. We can
investigate the distinction by introducing a conversion
before the addition in the first example.

```python exec
id: runtime-the-fix-1
number = "10"
print(int(number) + 2)
```

```predict
type: number

What output, if any, do you expect?
```

The result is 12, because `int()` interprets the digits
as an integer before Python adds 2. Comparing the earlier
examples helps us distinguish the two errors:

- `"10" + 2` raises a `TypeError` because addition of
  a string and an integer is not defined.
- `int("not a number")` raises a `ValueError` because
  the function accepts strings, but the supplied text
  cannot be interpreted as an integer.

If our intention had been to display the text `102`,
rather than the number 12, we would have needed a different
conversion. Choosing an appropriate repair depends on
understanding the intended behaviour, not merely finding
an expression that runs successfully.

This consideration becomes particularly important in an
interactive program, where the value we receive may be
someone's typed response to a question. A call such as
`int(input("How old are you? "))` interprets the response
as an integer, but a person might enter the word
`thirty` instead of a sequence of digits. In that case,
the conversion produces a `ValueError`.

## Reading a traceback

When an unhandled exception stops execution, Python normally
displays a report called a *traceback*, which describes the
exception and the chain of calls active at the point where
the operation failed. We will begin with a short program,
so the report will contain only a few lines.

In the following example, the same expression appears
twice. What might cause one calculation to succeed and
the other to fail?

```python exec
id: a-short-traceback-1
bill = 60
people = 3
print("Each person pays", bill / people)
people = people - 3
print("Each person pays", bill / people)
```

We can examine the resulting report in a little more
detail using the annotated version below.

<div class="dl-drawn dl-traceback">
<p class="dl-tb-edge">The top says a report is starting.</p>
<div class="dl-tb-body">
<div class="dl-tb-row"><code>Traceback (most recent call last):</code></div>
<div class="dl-tb-row"><code>  File "&lt;cell a-short-traceback-1&gt;", line 5, in &lt;module&gt;</code><span class="dl-tb-note">which cell, and which line</span></div>
<div class="dl-tb-row dl-tb-failed"><code>    print("Each person pays", bill / people)</code><span class="dl-tb-note">the line that failed</span></div>
<div class="dl-tb-row dl-tb-failed"><code>                              ~~~~~^~~~~~~~</code><span class="dl-tb-note">the expression that failed</span></div>
<div class="dl-tb-row dl-tb-error"><code>ZeroDivisionError: division by zero</code></div>
</div>
<p class="dl-tb-edge">The bottom line identifies the exception and is a useful starting point.</p>
</div>

The bottom line gives us a useful place to begin because
we can read both the kind of exception and a description
of the operation that failed. In the preceding lines,
Python identifies the cell, line number and source code,
sometimes including a marker beneath the expression
involved. The words `in <module>` tell us that the code
is at the top level of the program; when we begin writing
our own *functions*{.term}, we may also see several
function calls in the report.

Although the traceback points to the division on line 5,
the preceding lines explain why the same calculation
produced a value on line 3. If we follow the value associated
with `people`, from the assignment of 3 through the first
division and the subtraction on line 4, we can see how
the divisor became zero before the second division.

The distinction between the location where an error becomes
apparent and the operation that produced the problematic
value is worth remembering. Rather than changing the
division immediately, we might consider how the program
should behave when there are no people among whom to split
the bill. Could a conditional statement from our previous
tutorial help us express that decision?

### Your turn

The value in the next cell represents a response that
somebody might have typed after a question such as
`input("How many hours did you work? ")`. We have supplied
the word `seven` ourselves so that we can investigate the
program's behaviour without having to type a response on
each run.

The comments at the end of the cell provide a place to
distinguish three findings: the kind of error, the operation
where execution stopped and the source of the value that
caused the problem. Once we have an explanation, we can
compare the program's behaviour for other inputs, perhaps
`"7"`, `"7.5"` or an empty string.

```python exec
id: a-short-traceback-2
typed = "seven"
hours = float(typed)
pay = hours * 14
print("You earned", pay)

# The kind of error:
# The line that failed:
# The line that is responsible:
```

## When nothing looks wrong

Suppose we want a program to calculate the midpoint between
two positions on a line. Given the positions 100 and 300,
we can determine the intended midpoint independently of
the program and compare that result with the output of the
following cell.

```python exec
id: when-nothing-looks-wrong-1
left = 100
right = 300
middle = left + right / 2
print("The middle is at", middle)
```

```predict
type: number

What output, if any, do you expect?
```

The program produces 250, rather than the intended midpoint
of 200. This is a question of precedence: Python evaluates
the division of `right` by 2 before adding `left`, whereas
we want to divide the sum of the two positions by 2. We
could express the intended grouping as
`(left + right) / 2`.

Notice that if our first example had instead used 0 and
300 as the two positions, the original expression would
have produced the correct midpoint. **A test is particularly
useful when we know what behaviour to expect and can choose
an example that reveals a difference between two possible
implementations.** Which other pairs of positions would
help us investigate the midpoint calculation?

Choosing such examples is part of designing a program, as
a successful run or even a correct result for one input
does not establish that the same calculation will work
for every other input we intend to support.

### Your turn

We can return to the transformation from the variables
tutorial and use our understanding of the intended result
to investigate a mistake in the implementation. As well as
finding a repair, we would like to identify a test that
would not have revealed the original error.

<div class="dl-world" data-world="secret-messages">

Moving X forward three places should take us through Y and Z
to A. In the following program, however, the calculated
position differs from the intended one. At what stage
does that happen?

We want our repaired version to work both for letters that
wrap around the alphabet and for letters whose shifted
positions remain within the alphabet. Can we choose examples
that distinguish those two situations?

```python exec
id: when-nothing-looks-wrong-2--secret-messages
letter = "X"
shift = 3
position = ord(letter) - ord("A")
moved = position + shift % 26
print(chr(moved + ord("A")))
```

```inputs
chr(moved + ord("A"))
```

```hint
Which happens first, `+` or `%`? What is `3 % 26`?
```

```solution
letter = "X"
shift = 3
position = ord(letter) - ord("A")
moved = (position + shift) % 26
print(chr(moved + ord("A")))
---
`%` happens before `+`, the same as `*` and `/`, so the line calculated
`3 % 26`, which is 3, and added it to 23. The sum was 26, and the program
printed `[`, the character after Z, because nothing sent the count back to
0. The brackets make the remainder apply to the whole sum.
```

</div>

<div class="dl-world" data-world="pixel-art">

Our earlier brightness transformation used a cycle of 256
values, so increasing 250 by 10 should give 4. We can use
that expectation to locate the stage of the calculation
where the next program produces a different value.

The repaired program should also work for increases that
remain below 256. What examples would allow us to compare
the two kinds of input?

```python exec
id: when-nothing-looks-wrong-2--pixel-art
brightness = 250
step = 10
new_brightness = brightness + step % 256
print(new_brightness)
```

```inputs
new_brightness
```

```hint
Which happens first, `+` or `%`? What is `10 % 256`?
```

```solution
brightness = 250
step = 10
new_brightness = (brightness + step) % 256
print(new_brightness)
---
`%` happens before `+`, the same as `*` and `/`, so the line calculated
`10 % 256`, which is 10, and added it to 250. The sum was 260, which is not
a possible brightness, because nothing sent the count back to 0. The
brackets make the remainder apply to the whole sum.
```

</div>

## Looking back

We have investigated problems in the grammar of a program,
problems with the operations performed during execution and
problems in the way we express an intended calculation.
Which of those investigations have you found most interesting
or difficult, and how might testing smaller parts of a
program change the kinds of evidence available to you?

The next program contains an example of each of the three
kinds of error. Since the syntax error prevents the other
operations from being executed, we can explore how the
information available to us changes as we repair different
parts of the program.

```python challenge
# One syntax error, one runtime error and one logical error.
width = 6
length = 4
area = width * length
print("Area:" area)
paint = area * 2
print("Litres of paint:", paint)
average_side = width + length / 2
print("Average side:", average_side)
print("Tins:", tins)
```

<details class="dl-answer"><summary>the three</summary>

The call `print("Area:" area)` is missing the comma between
its arguments, which produces a syntax error and prevents
the cell from running. After addressing that problem, we
can investigate the calculation
`width + length / 2`, which gives 8 rather than the intended
mean of 5 because division takes precedence over addition.
Finally, the call `print("Tins:", tins)` produces a runtime
error because there is no value associated with `tins`.

</details>

An error report and a test offer different kinds of evidence:
one may help us locate an operation that could not be performed,
while the other may reveal that the program's behaviour differs
from what we intended. In both situations, our understanding of
the problem gives us a basis for developing an explanation and
investigating a possible change.

As we begin to organise our programs using loops, lists and
functions, the relationship between the cause of an error and
the point where we discover the error may become less immediate.
We will return to those questions in
[Finding bugs in bigger programs](tutorial:when-it-goes-wrong).

## Where to read more

Corey Schafer (2015). *Python Tutorial: Using Try/Except Blocks for Error
Handling.* <https://www.youtube.com/watch?v=NIWwJbo-9_8>. The video
explores how a program can anticipate and handle exceptions, including
the kinds we have encountered on this page.
