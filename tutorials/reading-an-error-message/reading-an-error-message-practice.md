---
title: "Reading an error message — Practice"
practice_for: reading-an-error-message
year: "2026-2027"
version: 2026.11.30.1
---

# Reading an error message — Practice

An unexpected result gives us something to investigate. In some
cases Python can tell us which operation failed; in others we need
to compare the result with what we expected the program to do.

On this page we can practise both kinds of investigation.

## 1. Which kind

Consider four pieces of a program. Which ones could Python parse,
and what would happen during execution?

- (a) `if total > 10` followed by an indented `print(total)`
- (b) `result = 10 + "5"`
- (c) `age = int("thirty")`
- (d) `average = total / count`, where `count` is 0

Which would we describe as a *syntax error*{.term}, a
*runtime error*{.term}, a *logical error*{.term}, or no error?

<details class="dl-answer"><summary>answer</summary>

The missing colon in (a) prevents Python from interpreting
the statement. That is a syntax error.

The other three are syntactically valid but raise exceptions
when they run:

- (b) raises a `TypeError` because addition of an integer and a
  string is unsupported.
- (c) raises a `ValueError` because "thirty" is not a string
  that `int()` can interpret as an integer.
- (d) raises a `ZeroDivisionError` because the divisor is zero.

Could we invent a fifth example that runs successfully but
produces a result different from the one we intended?

</details>

## 2. Five times two

Someone wants to double the number five. Before running
their program, we can consider which operation Python will
actually perform.

```python exec
id: five-times-two-1
doubled = "5" * 2
print(doubled)
```

```predict
What output do you expect?

- 10
  - 5 times 2 is 10.
- 55
  - `*` with a string repeats it.
- An error
  - You cannot multiply text.
```

<details class="dl-answer"><summary>why</summary>

The output is 55: the string "5" repeated twice.
The code is valid Python, but the result differs from the intended
numeric calculation. This is a logical error.

We can investigate a similar situation when a program
receives a number written as text through `input()`.
What would the program need to do before multiplying it?

</details>

## 3. A number from text

Here is another calculation, this time using an explicit
conversion before the multiplication.

```python exec
id: a-number-from-text-1
price = int("12")
print(price * 2)
```

```predict
type: number

What output do you expect?
```

Could we choose a different string for the initial value
that would cause an exception instead of producing an answer?

## 4. Name the error

Each of the next four examples includes space in a
*comment*{.term} to record our reasoning. We can examine the
values and the operation, predict what will happen and then
compare the prediction with Python's message.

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

**The addition.** A `TypeError` results from trying to add
a number to a string. Replacing addition with multiplication
would give a valid operation, but would that suit the intended
calculation?

**The conversion.** A `ValueError` indicates that the text
"twelve" cannot be read as an integer by `int()`.

**The name.** Python raises a `NameError` when it encounters
`mesage`, a name that has not been defined. Some versions
also suggest the spelling `message`.

**The remainder.** A `ZeroDivisionError` reports integer
modulo by zero. The quotient and remainder of division by
zero are undefined.

</details>

## 5. A decimal comma

In many countries, writing twelve euro and fifty cents as
12,50 rather than 12.50 is entirely ordinary.

What happens when somebody enters that first representation
into a program that converts the text using `float()`?

```python exec
id: naming-the-error-early-4
typed = "12,50"
price = float(typed)
print(price)
# I think it raises:
```

<details class="dl-answer"><summary>answer</summary>

The conversion raises a `ValueError`: the built-in function
does not recognise this representation as a floating-point
number.

We could explain which format the program expects, or design
a conversion that recognises a particular local number
format. Replacing every comma with a point could introduce
another problem. What might a person mean when they enter
`1,234`?

</details>

## 6. Where to look first

Imagine receiving a *traceback*{.term} several lines long.
Which part tells us about the operation that could not be
performed?

A syntax error might instead mark the position of a word
that appears to be valid. Where else might we investigate?

<details class="dl-answer"><summary>answer</summary>

The last line of a traceback usually names and describes the exception.
The preceding frames help us trace execution to the operation involved.

A syntax-error marker shows where the parser encountered a
problem. Sometimes its cause is earlier, such as a bracket
left open on a preceding line.

</details>

## 7. The line that failed, and the line responsible

We want this program to report a total of 50. The following
implementation raises an exception instead.

```python exec
id: reading-a-short-traceback-1
letters = 45
extra = "5"
total = letters + extra
print("Total:", total)
```

What operation fails? Where does the value involved in that
operation come from?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

- The last line of the traceback identifies the type of error.
- The line number helps locate the operation.
- We can trace the names used in that operation back to the
  assignments that determined their values.

</details>

<details class="dl-answer"><summary>answer</summary>

The addition on line 3 raises a `TypeError`. Its second
operand is the string assigned to `extra` on line 2.

There are several possible repairs. If we control the data,
we might represent both values as integers. If the second
value comes from a person's typed response, the program
might need to interpret that text before adding it.

The traceback identifies the failing operation, but the
purpose and structure of the program help us choose a repair.

</details>

## 8. Some output, then an error

Suppose a program produces several lines of output before
we see a traceback. What can we infer about its execution?

<details class="dl-answer"><summary>answer</summary>

If the output belongs to the same run, the program reached
the statements that produced it before the exception stopped
execution.

A syntax error in a cell prevents that cell from running
at all. In an interactive session, however, output from
other cells or previous runs may still be visible. We need
to know which run produced the evidence we are examining.

</details>

## 9. Up by how much

A price changes from 50 to 60. The increase of 10 is 20%
of the original price.

We have an independent calculation with which to compare
the output of this program. Does its value for `change`
describe the increase we intended?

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
Which quantity is the divisor in the original calculation? Which
quantity should be the divisor when calculating the percentage change?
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

Once we understand the calculation, what would we expect
from a price that has fallen rather than risen?

## 10. Exactly on the line

A gate should open when a weight is at least 128 units.
Our program represents that decision with `opened`.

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

Can we find a weight for which the original implementation
and the intended rule disagree? The nearby values 127 and
129 give us two more cases to examine.

## 11. The habit that catches them

A *program*{.term} runs without raising an exception.
What evidence would help us decide whether it performs the
calculation we intended?

<details class="dl-answer"><summary>answer</summary>

One approach is to choose a few inputs whose answers we
can establish independently. For example, halfway between
100 and 300 is 200, and ten percent of 50 is 5.

We might also examine a property that many results should
have, or compare the program with a different way of solving
the same problem. Each gives us a basis for investigating
a disagreement.

[Designing and testing good functions](tutorial:building-reusable-tools)
develops these approaches into tests that we can run again
as our programs change.

</details>

## 12. Two at once

The following program has two syntax-related problems.
Python might identify the second problem only after parsing the first
part successfully.

```python exec
id: fixing-early-1
weight = 200
if weight >= 128
    print("open")
else:
print("shut")
```

```hint
What happens if we repair just the first reported problem and rerun
the cell? A new error message may identify another line.
```

```solution
weight = 200
if weight >= 128:
    print("open")
else:
    print("shut")
---
The `if` line needs a colon, and `print("shut")` needs to be indented under
`else:`. Python reports the first syntax problem encountered while parsing the
code. A new message after a repair may indicate that the parser has
progressed to a different part of the program.
```

What changes in the message after each repair? Once the program runs, a weight below the threshold offers another
way to check the intended behaviour.

## 13. Next year

The following value might have come from a person's
response to an `input()` prompt. We want the program
to calculate their age next year and include it in a
sentence.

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

After repairing the calculation, we could try a different
age or a response that does not represent an integer.
What would a useful message to that person say?

## 14. Better news

We have examined a mixture of exceptions and unexpected
results. When does Python's message give us enough
information to identify a cause, and when do we need
to establish the intended behaviour ourselves?

<details class="dl-answer"><summary>one good answer</summary>

An exception identifies an operation that Python was
unable to complete. A logical error may not give us that
kind of clue.

In either case, our understanding of the program's purpose
matters. A known result, a comparison with another approach
or a property that the output should satisfy gives us
something concrete to investigate.

</details>
