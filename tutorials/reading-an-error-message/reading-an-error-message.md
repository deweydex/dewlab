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

What happens when Python encounters a name it doesn't recognise? The next
cell gives us a small program to investigate. Can you spot the problem and
predict how far the program will get before comparing your prediction with
Python's response?

```python exec
id: a-first-error-1
count = 3
message = "Hello"
print(mesage)
```

The error report includes `NameError: name 'mesage' is not defined`, and
some versions of Python also suggest `message`. Python has parsed the
*program*{.term} and executed the first two assignments. The third line
contains `mesage`, a name without an associated value. The report
identifies that name and the line where the lookup failed.

Debugging is a normal part of programming. With practice, we become better
at using an error message to form an explanation of what happened. The
message is evidence, rather than a judgement about our ability.

In this tutorial, we'll investigate deliberately broken examples using the
Python we've already encountered. We'll look at how to read an error report,
trace the values in a program, and recognise a problem even when Python
reports no error at all.

## Three kinds of wrong

Three useful categories of programming error help us decide where to look
and what kind of investigation to carry out.

A *syntax error* occurs when code does not follow the grammatical rules of
Python. A missing colon after an `if` is one example. Python detects this
while parsing the cell, before executing any of its statements.

A *runtime error* occurs during execution. An expression can follow Python's grammatical rules, while the actual
values cause the operation to fail. Dividing
by zero and converting `"hello"` to an integer are examples. An unhandled
runtime error stops execution and produces an error report.

A *logical error*, or logic error, occurs when our code expresses the wrong
calculation or decision. Python may complete the program successfully, but
its behaviour differs from what we intended. Discovering this kind of error
requires us to compare the program with the problem it is supposed to solve.

| Kind | What happens | How we discover the error |
|---|---|---|
| syntax error | nothing in the cell runs | Python, during parsing |
| runtime error | execution stops if the error is unhandled | Python, during execution |
| logical error | the program can finish with an unintended result | tests, observation or review |

## Errors Python catches before it starts

The following example has a syntax error. When we run the cell, what can
Python tell us about the problem?

```python exec
id: errors-python-catches-before-it-starts-1
hours = 12
if hours > 10
    print("That is a long day")
```

Three parts of the report can help us locate the problem:

- The **line number**, which gives us a starting point.
- **The source line**, often with a marker identifying the expression or
  position involved.
- The **kind of error**, here `SyntaxError`, and its description.

How do those clues relate to the code in the cell above? Where would we
expect a colon to appear in an `if` statement?

In recent versions of Python, these descriptions have become much more
helpful. They often name the exact fix. This one says `expected ':'`.

The location reported by Python is a clue, rather than a guarantee that
we will find the cause at precisely that position. A parser may discover
that something is wrong only after reading further into the code. When
the marked expression looks correct, the preceding characters or lines
are often worth examining.

### Your turn

Four small programs give us a chance to practise interpreting different
syntax errors. For each cell, we can work through the same investigation:

1. Run the cell and identify the clues in its error message.
2. Form an explanation of the cause. What change would address it?
3. Try that change and run the cell again to see whether the explanation
   was correct.

How does the information in the error report differ between the four cases?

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

In the first cell, the error may be reported near `hours`, even though the
cause is the preceding word, `iff`. Python interprets `iff` as a name
rather than the keyword `if`. Two names in that position do not form a
valid statement.

The third cell raises an `IndentationError`, a kind of `SyntaxError`.
Here the `if` needs an indented body. The report may refer to line 3,
where the `if` begins, or to line 4, where Python expected the body to be.
The *comment*{.term} counts as line 1.

The fourth example demonstrates how an error report can help us trace a
problem back to its source. With an open parenthesis, Python allows an
expression to continue onto subsequent lines. Recent Python versions can
report *'(' was never closed* and identify the opening parenthesis.
Other versions and programming languages may report the later position
where parsing failed instead.

## Errors that happen while it runs

A runtime error occurs after Python has successfully parsed the code.
In the next cell, there are two calls to `print()`. Which of them, if any,
do you expect to produce output?

```python exec
id: runtime-errors-1
price = 12
print("The price is", price)
print("With delivery:", price + delivery)
```

The first call displays the price. Python then attempts to evaluate
`price + delivery` for the second call and encounters the undefined name
`delivery`. This gives us evidence about execution order: the program has
already performed the earlier operations when it reaches the failing one.
A runtime error can also occur on the very first operation.

Here are the runtime errors you can meet with what we know so far, and
what each one is telling you.

| Error | What it means |
|---|---|
| `NameError` | You used a *variable*{.term} that was never created, or whose name is misspelled. |
| `TypeError` | The operation does not support the type or combination of types supplied. Adding an integer to a string is one example. |
| `ValueError` | The type is right, but the content is wrong. `int("hello")` gives `int` a string, which is what `int` wants, but not a string that means anything as a number. |
| `ZeroDivisionError` | A division or remainder operation used zero as the divisor. We may need to investigate how that value became zero. |

A `NameError` for a misspelled name may include a suggestion such as
`Did you mean: 'score'?` Python has found a similar name. We can use that
suggestion as a hypothesis and check whether the name refers to the value
we actually wanted.

### Your turn

Each of the next four cells raises one of the errors in the table. The
comment at the end is a place to record your prediction, with a short
explanation of why that error might occur. Running the cell gives us a
way to compare the explanation with Python's report.

Once we understand the cause, could we produce a working version of each
example? There may be more than one sensible fix, depending on what we
want the program to do.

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

The first two examples involve strings, but their errors belong to
different categories. The following cell introduces a conversion before
addition. What result do you expect this time?

```python exec
id: runtime-the-fix-1
number = "10"
print(int(number) + 2)
```

```predict
type: number

What output, if any, do you expect?
```

The result is 12: `int()` converts the text to an integer before Python
adds 2. Compare the reasons for the earlier errors:

- `"10" + 2` raises `TypeError` because `+` cannot combine a string and an
  integer in this way.
- `int("not a number")` raises `ValueError` because `int()` accepts strings,
  but this particular string does not represent an integer.

What if the intended result of the first example was the text `102`
instead of the number 12? That would call for a different conversion.
The right fix depends on the behaviour we want.

How might this conversion arise in an interactive program? A call to
`input()` returns the person's response as a string.
`int(input("How old are you? "))` attempts to interpret that string
as an integer. A response of `thirty` produces a `ValueError`.

## Reading a traceback

When an unhandled exception stops a program, Python normally displays a
*traceback*: a report identifying the active chain of calls and the
operation where the exception occurred. Our short examples produce only
a few lines.

In the following cell, the same calculation appears twice. Will both
calculations succeed? If an error occurs, which line do you expect the
traceback to identify?

```python exec
id: a-short-traceback-1
bill = 60
people = 3
print("Each person pays", bill / people)
people = people - 3
print("Each person pays", bill / people)
```

Here is the same report again, with its parts marked.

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

A useful starting point is the bottom line, where Python names and
describes the error. The preceding lines help us locate the operation:
the cell, the line number, the code itself, and sometimes a marker under
the expression that failed. The words `in <module>` refer to code at the
top level of the program. When we begin writing our own *functions*{.term},
a traceback can show the sequence of function calls as well.

Line 5 fails, even though its calculation is identical to the one on line 3.
What changed between the two divisions? We can trace the value of `people`
from its assignment on line 2, through the first division, to the subtraction
on line 4. By line 5, `people` is zero.

The line that *failed* and the earlier operation that produced the
problematic value are different. A traceback identifies where execution
stopped. Tracing values through the preceding code helps us understand
why execution stopped at that point.

How should a bill-splitting program behave when there are no people left?
Could we use a condition from the previous tutorial to give a meaningful
message instead of attempting the division?

### Your turn

In a real program, the first line would be
`typed = input("How many hours did you work? ")`. Here we set `typed`
ourselves, as if somebody had typed the word `seven`.

The comments at the end of the next cell give us space to record three
findings: the kind of error, the line that failed, and the earlier source
of the problematic value. How does the traceback help us distinguish them?

Which values of `typed` would help us investigate our explanation?
How would the program behave with `"7"`, `"7.5"` or an empty string?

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

Suppose we are writing a program to find the midpoint between two positions
on a line. For the positions 100 and 300, we can work out the intended answer
ourselves. Does the next cell calculate that answer?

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

The program produces 250, whereas the midpoint is 200. Division takes
precedence over addition, so Python divides `right` by 2 before adding
`left`. The expression `(left + right) / 2` groups the addition first.

**A test is most useful when we know what behaviour to expect.** Imagine
we had started with positions 0 and 300. Would that test have revealed the
mistake? Can we choose two or three pairs of positions that would distinguish
the original program from the corrected one? The cell above lets us investigate.

A program can pass one test and still be wrong. Choosing examples that expose
a difference between possible solutions is part of designing a program.

### Your turn

The task in each world returns to a program we met earlier. We have an
expected result and a calculation to investigate. Can we explain the
unexpected behaviour, repair the program, and find a test that would have
missed the error?

<div class="dl-world" data-world="secret-messages">

Our cipher should move X three places forwards: Y, Z, then A. The next
cell has an error in its calculation. Where does the value begin to differ
from our intended result? A working version should give `A` for X and
also handle letters whose shifts stay within the alphabet. Which examples
would help us check both situations?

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

Our brightness experiment uses a scale from 0 to 255 that wraps back to 0.
Increasing 250 by 10 should give 4. The next cell has an error in its
calculation. Where does the value begin to differ from our expectation?
A working version should give `4` for this example and also handle increases
that stay below 256. Which examples would help us check both situations?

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

Which of the three kinds of error has been hardest to investigate so far?
How might testing small parts of a program as we develop them help us
locate a problem earlier?

Our next program contains three different kinds of error. A syntax error
prevents execution, a runtime error interrupts execution, and a logical
error leads to an unintended result. Can we identify each of the three?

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

The syntax error is `print("Area:" area)`, which needs a comma after
`"Area:"`. Python reports the syntax error before executing any line. The logical
error is `width + length / 2`: division takes precedence over addition,
so the expression gives 8 rather than the intended mean of 5. The runtime error is `print("Tins:", tins)`,
because nothing called `tins` exists.

</details>

Every unexpected result gives us an opportunity to investigate. An error
report helps us locate a failing operation, while a test helps us notice a
mismatch between what a program does and what we intended. In both cases,
we can develop and test an explanation, then use the results to improve
the program.

As our programs begin to repeat steps, hold lists and divide their work
among functions, these investigations become more interesting.
[Finding bugs in bigger programs](tutorial:when-it-goes-wrong) returns to
these ideas in more complex examples.

## Where to read more

Corey Schafer (2015). *Python Tutorial: Using Try/Except Blocks for Error
Handling.* <https://www.youtube.com/watch?v=NIWwJbo-9_8>. This video shows
how a program can handle the errors from this page on purpose, instead
of fixing the line that raised them.
