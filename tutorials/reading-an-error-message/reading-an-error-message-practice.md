---
title: "Reading an error message — Practice"
practice_for: reading-an-error-message
year: "2026-2027"
version: 2026.10.09.1
---

# Reading an error message — Practice

These problems use small programs to investigate different kinds of
error. A prediction gives us a hypothesis to check against Python's
output or traceback. When they disagree, what does the evidence tell
us about the operation or value involved?

## 1. Which kind

For each of these, is it a *syntax error*{.term}, a *runtime error*{.term}, a *logical error*{.term},
or no error at all?

- (a) `if total > 10` followed by an indented `print(total)`
- (b) `result = 10 + "5"`
- (c) `age = int("thirty")`
- (d) `average = total / count`, where `count` is 0

<details class="dl-answer"><summary>answer</summary>

(a) A syntax error: the colon is missing after `10`, so Python cannot read
the line, and runs nothing. (b) A runtime error, a `TypeError`: the line is
valid Python, but Python will not add a number to a string. (c) A runtime
error, a `ValueError`: `int()` can convert suitable strings to integers,
but `"thirty"` is not a valid integer representation. (d) A runtime error, a `ZeroDivisionError`. In real
programs, this error usually comes from a count that is zero when the
code expected it not to be.

</details>

## 2. Five times two

A program is intended to double the number five. What result will
the expression actually produce, and why?

```python exec
id: five-times-two-1
doubled = "5" * 2
print(doubled)
```

```predict
What will it print?

- 10
  - 5 times 2 is 10.
- 55
  - `*` with a string repeats it.
- An error
  - You cannot multiply text.
```

<details class="dl-answer"><summary>why</summary>

The output is `55`. Multiplication of a string by an integer repeats
the string. Relative to the intended calculation, this is a logical
error. A response returned by `input()` is also a string. Which
conversion would let us perform numeric multiplication instead?

</details>

## 3. A number from text

```python exec
id: a-number-from-text-1
price = int("12")
print(price * 2)
```

```predict
type: number

What will it print?
```

## 4. Name the error

Each cell has a *comment*{.term} for our prediction. Could we identify
the exception and the operation that causes it, then use the actual
message to check our explanation?

```python exec
id: naming-the-error-early-1
value = "12"
print(value + 3)
# I think it raises:
```

```python exec
id: naming-the-error-early-2
count = int("twelve")
# I think it raises:
```

```python exec
id: naming-the-error-early-3
message = "OTTER"
print(mesage)
# I think it raises:
```

```python exec
id: naming-the-error-early-5
print(17 % 0)
# I think it raises:
```

<details class="dl-answer"><summary>answer</summary>

A `TypeError`: Python cannot add a string and a number, though `value * 3`
would work and give `121212`. A `ValueError`: the string cannot be interpreted as an integer. A
`NameError`: `mesage` has not been defined. Some Python versions may
also suggest the spelling `message`. And a `ZeroDivisionError`, described as
`integer modulo by zero`. A remainder is a kind of division, and nothing
divides by zero.

</details>

## 5. A decimal comma

In many countries, people write a decimal comma: 12,50, not 12.50.

```python exec
id: naming-the-error-early-4
typed = "12,50"
price = float(typed)
print(price)
# I think it raises:
```

<details class="dl-answer"><summary>answer</summary>

A `ValueError`. Python's built-in `float()` expects a decimal point in
this representation. A person using a program may reasonably use a
comma instead. We could specify the accepted input format or support
locale-aware conversion. Why might replacing every comma with a point
be unsuitable for a value such as `1,234`?

</details>

## 6. Where to look first

In a *traceback*{.term}, where do you find the error that stopped the *program*{.term}? And
when a syntax error puts its marker under a word that looks fine, where do
you look?

<details class="dl-answer"><summary>answer</summary>

The last line usually identifies the exception and describes the
problem. The frames above it identify the relevant calls and lines of
code. A syntax-error marker identifies where the parser detected a
problem; the cause can occur earlier, for example an unclosed bracket
on a previous line.

</details>

## 7. The line that failed, and the line responsible

```python exec
id: reading-a-short-traceback-1
letters = 45
extra = "5"
total = letters + extra
print("Total:", total)
```

Which line failed, and which line is *responsible*?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Read the last line first. What kind of error is it?
2. Which line number does the traceback name? That is the line that
   failed.
3. What types are `letters` and `extra`? Which line gave `extra` its type?

</details>

<details class="dl-answer"><summary>answer</summary>

Line 3 raises a `TypeError` because it adds an integer to a string.
Line 2 provides the string. If the intended result is the number 50,
we could change the assignment or convert the string before adding.
Which repair would suit a program where `extra` comes from user input?

</details>

## 8. Some output, then an error

Some of your output appeared above a traceback. What does that tell you?

<details class="dl-answer"><summary>answer</summary>

If both the output and the traceback come from running this same cell,
the output shows that execution reached those earlier statements. A
syntax error in the cell prevents its execution altogether. In a shared
session, output from other cells may still be visible.

</details>

## 9. Up by how much

A price goes from 50 to 60. It goes up by 10, which is 20% of the old price.
Percentage change is measured against the old value. This program runs.
Does it agree?

```python exec
id: when-nothing-looks-wrong-practice-1
old = 50
new = 60
change = (new - old) / new * 100
print("Change:", change, "%")
```

```inputs
change
```

```hint
Which number does the code divide by? Which one should it divide by?
```

```solution
old = 50
new = 60
change = (new - old) / old * 100
print("Change:", change, "%")
---
The original divides by the new value, producing approximately 16.67%
instead of 20%. Comparing against our independently calculated result
reveals the disagreement. What should the program report if the old
price is zero and percentage change is undefined?
```

## 10. Exactly on the line

A gate opens for a weight of 128 or more. For weights 127, 128 and 129,
which results should we expect? We can compare the program's outputs
with that rule and identify which case exposes a disagreement.

```python exec
id: when-nothing-looks-wrong-practice-2
weight = 128
if weight > 128:
    opened = True
else:
    opened = False
print(opened)
```

```inputs
opened
```

```solution
weight = 128
if weight >= 128:
    opened = True
else:
    opened = False
print(opened)
---
With `>`, a weight of exactly 128 does not open the gate. The boundary
itself distinguishes the two conditions, while adjacent values help
check the behaviour on either side.
```

## 11. The habit that catches them

How could we investigate whether a program that runs without an
exception actually does what we intended?

<details class="dl-answer"><summary>answer</summary>

One approach is to choose inputs with independently known results:
halfway between 100 and 300 is 200, and ten percent of 50 is 5. If a
result disagrees, we have a specific example to investigate. Several
contrasting cases can provide stronger evidence than one example.
[Designing and testing good functions](tutorial:building-reusable-tools),
later in the series, turns that habit into tests.

</details>

## 12. Two at once

The following program contains two syntax-related mistakes. Could we
use the messages to investigate them one at a time? After the first
repair, a new message may tell us something about the next problem.

```python exec
id: fixing-early-1
weight = 200
if weight >= 128
    print("open")
else:
print("shut")
```

```hint
Fix only the line the message names, then run it again. Is there a new
message? Which line does it name now?
```

```solution
weight = 200
if weight >= 128:
    print("open")
else:
    print("shut")
---
The `if` line needs a colon, and `print("shut")` needs to be indented under
`else:`. Python told you about the first mistake only: it stops at the
first thing it cannot read. So a new message after a fix does not mean the
fix failed. It can mean Python got further.
```

## 13. Next year

In a real program, `age` would come from `input("How old are you? ")`. Can
you fix the last line?

```python exec
id: fixing-early-2
age = "30"
print("Next year you will be " + age + 1)
```

```solution
age = "30"
print("Next year you will be", int(age) + 1)
---
`age` is a string, so `age + 1` is a `TypeError`. `int(age)` turns it into
a number first, and the comma lets `print` show text and a number side by
side, with no `str()` needed.
```

## 14. Better news

What can an error message tell us that a plausible but incorrect
result cannot? What additional evidence would help us find a logical
error?

<details class="dl-answer"><summary>one good answer</summary>

An error message provides evidence about an operation that Python could
not perform. A logical error may produce output without an exception,
so we need another way to check it: a known result, a property the
answer should satisfy or a comparison with an independent approach.

</details>
