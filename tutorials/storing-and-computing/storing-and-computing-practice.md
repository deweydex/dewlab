---
title: "Variables, data types and text — Practice"
practice_for: storing-and-computing
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Variables, data types and text — Practice

The operations available to us depend on how a value is represented. In these problems we will examine the distinction between
numbers, text and Boolean values, and explore ways of naming and
displaying the information in a program.

## 1. Allowed names

We want to choose a *variable*{.term} name from the following
possibilities:

`total`, `2nd_place`, `first name`, `_hidden`, `class`, `Total`,
`total_2`, `my-name`

Which could Python interpret as a single name? We can compare
our reasoning with what happens when we try an assignment.

```python exec
id: allowed-names-1
# Try a name here, and see what Python says
total = 1
```

<details class="dl-answer"><summary>answer</summary>

The names `total`, `_hidden`, `Total` and `total_2` are valid.

- `2nd_place` begins with a digit.
- The space in `first name` separates two names.
- `class` is a keyword used by Python.
- The hyphen in `my-name` is interpreted as subtraction.

Python distinguishes uppercase from lowercase letters in names.
We could therefore associate `Total` and `total` with different
values and display both.

</details>

## 2. A copy, or a link

A name can acquire a different value as a program runs.
What happens to the value associated with another name?

```python exec
id: a-copy-or-a-link-1
x = 5
y = x
x = 10
print(y)
```

```predict
type: number

What output do you expect?
```

<details class="dl-answer"><summary>why</summary>

When `y = x` runs, both names refer to the integer 5.
The next assignment changes the object that `x` refers to,
without changing the association between `y` and 5.

Changing the order of the assignments would change the
result. We can trace which integer each name refers to
after each line.

</details>

## 3. Swap them

Suppose we want the two names below to exchange their values:
`a` should become `"right"` and `b` should become `"left"`.

How can we retain both original values long enough to make
that exchange?

```python exec
id: swap-them-1
a = "left"
b = "right"
# swap them here

print(a, b)
```

```inputs
a
b
```

```solution
title: with what you've met so far
a = "left"
b = "right"
spare = a
a = b
b = spare
print(a, b)
---
Without `spare`, the line `a = b` would come first and wipe out the value
of `a` that you still need.
```

```solution
title: a shorter way you'll meet later
a = "left"
b = "right"
a, b = b, a
print(a, b)
---
Python can exchange the values associated with two names in one line.
Both expressions on the right are evaluated before either name receives
a new value.
```

Performing the same operation twice should recover the
original arrangement. That gives us another way to test
the two approaches.

## 4. Names that explain

The numbers in the next calculation could represent the
dimensions of a picture, the price and quantity of an
item, or many other things.

We can choose a context and explore whether different names
would make the purpose of the calculation clearer.

```python exec
id: names-that-explain-1
x = 64
y = 48
z = x * y
print(z)
```

<details class="dl-answer"><summary>one good answer</summary>

```python
width = 64
height = 48
area = width * height
print(area)
```

The names describe the dimensions and area of a rectangle.
If the calculation represented something else, we would
choose names suited to that situation.

</details>

## 5. What type is it

The values and expressions below may resemble one another,
but Python distinguishes their types:

`42`, `42.0`, `"42"`, `True`, `4 / 2`, `4 // 2`,
`"4" + "2"`.

We can predict each type, then investigate using `type()`
in the *cell*{.term}.

```python exec
id: what-type-is-it-1
print(type(4 / 2))
```

<details class="dl-answer"><summary>answer</summary>

In order, the types are `int`, `float`, `str`, `bool`,
`float`, `int` and `str`.

The two divisions produce numerically equal values, 2.0
and 2, of different types. The last expression produces
the string "42".

</details>

## 6. A number times some text

What operation does multiplication represent when one
operand is an integer and the other is a string?

```python exec
id: a-number-times-some-text-1
print(5 * "3")
```

```predict
What output do you expect?

- 15
  - This reads "3" as the number it looks like.
- 33333
  - A string times a whole number is the string repeated.
- An error
  - This treats text times a number as an operation Python does not define.
```

We can also investigate `"5" + "3"` and `"5" + 3`.
What distinguishes the cases in which Python produces
a value from the case in which it reports an error?

<details class="dl-answer"><summary>why</summary>

Multiplying the string "3" by 5 repeats it five times.
Adding two strings joins their contents, so the first
addition produces "53". Adding a string and an integer
is an unsupported operation and raises a `TypeError`.

[Reading an error message](tutorial:reading-an-error-message)
will help us investigate messages like that one.

</details>

## 7. Text that looks like a number

The calls `int("3.7")` and `int(3.7)` have very similar
appearances. One produces an integer and the other raises
an exception. Why?

<details class="dl-answer"><summary>answer</summary>

With a numeric argument, `int()` truncates towards zero.
With a string argument, `int()` tries to interpret the contents as an
integer. The characters in "3.7" do not form an
integer representation.

We can convert that string to a floating-point number
using `float("3.7")`, then convert the number to an
integer using `int()`. These are two distinct operations.

</details>

## 8. Cutting, or rounding

Our previous example converted a positive floating-point
number to an integer. What result will a negative
number produce?

```python exec
id: cutting-or-rounding-1
print(int(-3.7))
```

```predict
type: number

What output do you expect?
```

<details class="dl-answer"><summary>why</summary>

The result is −3. Truncating moves a value towards zero,
while rounding to the nearest integer would give −4.
We can compare the results of `int(-3.7)` and
`round(-3.7)` with their positive counterparts.

Floor division offers another operation, rounding the
quotient towards negative infinity.

</details>

## 9. The word False

A string can contain the characters of a Python keyword.
Would converting that string to a Boolean have the same
effect as writing the keyword without quotes?

```python exec
id: the-word-false-1
print(bool("False"))
```

```predict
What output do you expect?

- True
  - Text that is not empty counts as true, whatever it says.
- False
  - This reads what the text says.
```

<details class="dl-answer"><summary>why</summary>

The result is `True`. In a Boolean context, Python treats
an empty string as false and every non-empty string as true.
Numeric zero is also false in that context.

What results would we expect from `bool(0)`, `bool("")`
and `bool(-5)`? This gives us a reason to consider how
a program should interpret a person's typed answer of
"yes" or "no".

</details>

## 10. 25 plus 1 is 251

A *program*{.term} receives a person's age from `input()`
and tries to calculate their age next year. The person
types 25, and the program displays 251.

What operation might the program have performed?

<details class="dl-answer"><summary>answer</summary>

The output suggests that the program joined the strings
"25" and "1". Adding the string "25" to the integer 1
would instead raise a `TypeError`.

The result of `input()` is a string. We could use
`int()` to interpret a suitable response as an integer
and then perform the arithmetic. We would also need to
consider what happens when the response is something
other than an integer representation.

</details>

## 11. Going round

<div class="dl-world" data-world="secret-messages">

ROT13 is a Caesar shift that moves letters thirteen places
along the alphabet. Using the calculation we developed in
the tutorial, we can find the letter `new_letter` that
results from applying this shift to N.

```python exec
id: thirteen-places-along-1--secret-messages
letter = "N"
shift = 13

```

```inputs
new_letter
```

```solution
letter = "N"
shift = 13
position = ord(letter) - ord("A")
moved = (position + shift) % 26
new_letter = chr(moved + ord("A"))
print(new_letter)
---
N becomes A, and A moved 13 places becomes N again. There are 26 letters,
so two moves of 13 go all the way round: ROT13 decodes itself. People once
used it online to hide the end of a joke or a spoiler.
```

What happens when we apply the shift again? We could try a
few different starting letters and look for a relationship
between the length of the alphabet and the size of the
shift.

</div>

<div class="dl-world" data-world="pixel-art">

Imagine an effect in which pixel brightness cycles around
from 255 to 0. The value in the next cell starts at 200
and moves forward by 128.

Our result, `new_brightness`, should remain in the range
0 through 255. What happens when we apply the same
transformation a second time?

```python exec
id: going-round-1--pixel-art
brightness = 200
step = 128

```

```inputs
new_brightness
```

```solution
brightness = 200
step = 128
new_brightness = (brightness + step) % 256
print(new_brightness)
---
Adding 128 with wraparound changes 200 to 72. Repeating the operation
recovers 200. Two additions of 128 complete a cycle of 256 values. A paint program that intends to brighten a pixel might cap the value
at 255 instead of wrapping around. [Making decisions with if, elif and
else](tutorial:making-decisions) shows how.
```

</div>

## 12. Point one plus point two

In decimal arithmetic, one tenth plus two tenths gives
three tenths. The following comparison investigates what
happens when Python uses floating-point approximations.

```python exec
id: floating-point-1
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
```

```predict
What will the last line print?

- True
  - 0.1 and 0.2 do make 0.3. There is
    [a closer look at this](tutorial:dividing-in-python).
- False
  - A computer cannot store 0.1 exactly.
```

<details class="dl-answer"><summary>why</summary>

The displayed sum is `0.30000000000000004` and the
comparison gives `False`.

Neither 0.1 nor 0.2 has a finite binary expansion, just as
one third has no finite decimal expansion. The values used
by Python are nearby representable numbers, and the sum
is rounded to a representable value too.

When an approximate comparison suits the purpose of our
calculation, we can compare the absolute difference with
a tolerance such as `abs(a - b) < 1e-9`. Choosing a
tolerance depends on the scale of the values and the
accuracy the program needs. Python's `math.isclose()`
also supports relative and absolute tolerances.

</details>

## 13. Exact in binary

Which of these numbers can Python's binary floating-point
representation store exactly?

`0.5`, `0.25`, `0.1`, `0.75`, `0.3`

<details class="dl-answer"><summary>answer</summary>

One half, one quarter and three quarters have finite
binary expansions and fit within Python's float precision.
One tenth and three tenths have repeating binary expansions.

A rational number has a finite binary expansion when
its reduced denominator is a power of 2. Whether that
expansion fits within a particular floating-point format
also depends on its precision and magnitude limits.

</details>

## 14. Hours and minutes

A duration of 500 minutes can be expressed in whole hours
and remaining minutes. We want to store those two values
as `hours` and `minutes`, then display them together
using an *f-string*{.term}.

```python exec
id: hours-and-minutes-1
total_minutes = 500

```

```inputs
hours
minutes
```

```solution
total_minutes = 500
hours = total_minutes // 60
minutes = total_minutes % 60
print(f"{total_minutes} minutes is {hours} hours and {minutes} minutes")
---
8 hours and 20 minutes.
```

How could we check our two results by reconstructing the
original duration?

## 15. Counting in cents

Imagine a till adding the prices of fifty items costing
€0.10 each. Using *floats*{.term}, the running total
can end up as €4.999999999999998 rather than €5.00.

Could we choose a representation in which adding these
prices gives an exact result?

<details class="dl-answer"><summary>answer</summary>

Storing each price as an integer number of cents would
make this addition exact: fifty lots of ten cents are
500 cents. We could then format the total for display.

Decimal arithmetic is another option, particularly when
the calculations can produce fractions of a cent and the
program needs a consistent rounding policy.

</details>

## 16. Four answers from two values

The next cell performs four operations using the same two
starting values. What do the conversions change about the
way Python interprets each operation?

```python exec
id: four-answers-from-two-values-1
x = "10"
y = 5
print(x * y)
print(int(x) * y)
print(x + str(y))
print(int(x) + y)
```

```predict
type: number

What will the last line print?
```

<details class="dl-answer"><summary>why</summary>

The first operation repeats a string, displaying
`1010101010`. The second multiplies two integers, giving
50. The third joins two strings, giving "105". The
fourth adds two integers, giving 15.

The displayed characters alone may not tell us the type
of the value that was passed to `print()`. We can also
inspect the result using `type()`.

</details>

## 17. An f-string instead

The greeting below joins several strings, converting the
age into text in the process. Could we express the same
greeting with an f-string?

```python exec
id: an-f-string-instead-1
name = "Aoife"
age = 34
print("Hello, " + name + ". You are " + str(age) + " years old.")
```

```solution
name = "Aoife"
age = 34
print(f"Hello, {name}. You are {age} years old.")
---
The f-string turns `age` into text for you. If you forget the `f`, Python
prints the curly brackets and the names as they are, with no error, so
that slip is easy to miss.
```

## 18. Decimal places

Suppose a report displays the result of a calculation to
a chosen number of decimal places. The next cell uses a
format specification with zero decimal places.

```python exec
id: putting-values-into-text-practice-1
share = 2 / 3
print(f"{share:.0f}")
```

```predict
type: number

What output do you expect?
```

<details class="dl-answer"><summary>why</summary>

Formatting to zero decimal places displays 1.
The format `:.2f` displays 0.67, while `:.4f` displays 0.6667.

These operations produce strings for display; they do not
change the value associated with `share`. Formatting can
also add zeros, as `f"{5:.2f}"` demonstrates.

</details>

## 19. A price from cents

Our till stores the total in integer cents. For the value
1234, we want to display the text `Total: €12.34`.

```python exec
id: a-price-from-cents-1
total_cents = 1234

```

```solution
total_cents = 1234
print(f"Total: €{total_cents / 100:.2f}")
---
Inside the curly brackets, a small calculation works as well as a name.
The `:.2f` matters when the total is a whole number of euro: 500 cents
prints as `€5.00`, not `€5.0`.
```

A total of 500 cents offers a useful test of whether
our formatting includes both decimal places.

## 20. From earlier: boxes and what is left

In [Algorithms, pseudocode and your first Python](tutorial:first-steps)
we used integer division and remainder to describe groups
of objects. A shop now has 83 eggs and packs them into
boxes of six.

Our variables `boxes` and `left_over` should hold the
number of full boxes and the number of unpacked eggs.
An f-string can then report both results.

```python exec
id: boxes-and-what-is-left-1
eggs = 83
box_size = 6

```

```inputs
boxes
left_over
```

```hint
Which operator counts how many whole 6s fit into 83, and which one gives
what is left over?
```

```solution
eggs = 83
box_size = 6
boxes = eggs // box_size
left_over = eggs % box_size
print(f"{boxes} boxes and {left_over} left over")
---
13 boxes and 5 left over. `//` counts the whole boxes and `%` gives the
rest. The f-string puts both numbers into one line, with no `str()`.
```

What would change if the shop began using boxes of twelve?
We could examine how the calculation depends on the two
starting values.

## 21. From earlier: the average that came out wrong

A student wants the mean of two scores, 70 and 90. Their
program displays 115.0 rather than 80.0.

We can trace the expression assigned to `average` and
compare its grouping with the arithmetic we intended.

```python exec
id: the-average-that-came-out-wrong-1
score_one = 70
score_two = 90
average = score_one + score_two / 2
print(average)
```

```inputs
average
```

```hint
Which part does Python calculate first in `score_one + score_two / 2`? Which
part did you want it to calculate first?
```

```solution
score_one = 70
score_two = 90
average = (score_one + score_two) / 2
print(average)
---
Division takes precedence over addition, so the first expression gives
`70 + 45.0`. The brackets group the addition before the division. With
these integer operands, `/` produces the floating-point result `80.0`.
```

## 22. From earlier: counting every option

[Powers: a closer look at `**` and `^`](tutorial:powers-in-python)
introduced two operators that have very different meanings
in Python.

<div class="dl-world" data-world="secret-messages">

How many different four-letter codes can we make using
the 26 English letters if letters are allowed to repeat?

The following calculation produces 30. A smaller version
of the problem, with just two possible letters and two
positions, might help us develop the correct calculation.

```python exec
id: counting-every-option-1--secret-messages
choices = 26
length = 4
codes = choices ^ length
print(codes)
```

```inputs
codes
```

```hint
What does `^` do in Python? Can you find out with small numbers, like
`2 ^ 3`?
```

```solution
choices = 26
length = 4
codes = choices ** length
print(codes)
---
There are 456976 codes: 26 choices for each of 4 places, so
26 × 26 × 26 × 26. Python interprets `^` as bitwise exclusive OR (XOR), rather than
exponentiation.
```

</div>

<div class="dl-world" data-world="pixel-art">

An RGB pixel has three channels, each with 256 possible
values. How many different combinations of channel values
can we represent?

The following calculation gives 259. We can investigate
the relationship between the number of channels and the
number of possibilities in each, then express the count
in Python.

```python exec
id: counting-every-option-1--pixel-art
steps = 256
channels = 3
colours = steps ^ channels
print(colours)
```

```inputs
colours
```

```hint
What does `^` do in Python? Can you find out with small numbers, like
`2 ^ 3`?
```

```solution
steps = 256
channels = 3
colours = steps ** channels
print(colours)
---
There are 16777216 colours: 256 steps for each of 3 values, so
256 × 256 × 256. Python interprets `^` as bitwise exclusive OR (XOR), rather than
exponentiation.
```

</div>
