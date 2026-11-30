---
title: "Variables, data types and text — Practice"
practice_for: storing-and-computing
year: "2026-2027"
version: 2026.10.10.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Variables, data types and text — Practice

These problems explore names, types and text. Several use the same
written value in different ways. Predicting the type as well as the
result can help explain why two expressions behave differently.

## 1. Allowed names

Which of these can be *variable*{.term} names in Python? For the ones that cannot,
can you say why?

`total`, `2nd_place`, `first name`, `_hidden`, `class`, `Total`,
`total_2`, `my-name`

```python exec
id: allowed-names-1
# Try a name here, and see what Python says
total = 1
```

<details class="dl-answer"><summary>answer</summary>

Allowed: `total`, `_hidden`, `Total`, `total_2`.

- `2nd_place`: a name cannot start with a digit.
- `first name`: a name cannot contain a space. Python reads it as two
  separate things.
- `class`: this is a reserved word, which Python keeps for its own use.
- `my-name`: the hyphen is a minus sign, so Python reads it as `my - name`.

`Total` and `total` are distinct names because Python is case-sensitive.
Could we give them different values and display both to test that idea?

</details>

## 2. A copy, or a link

```python exec
id: a-copy-or-a-link-1
x = 5
y = x
x = 10
print(y)
```

```predict
type: number

What will it print?
```

<details class="dl-answer"><summary>why</summary>

`y` still refers to 5. The line `y = x` associates `y` with the object
that `x` refers to when the assignment runs. Reassigning `x` afterwards
does not change that association. Unlike an equation used as a constraint,
this is an operation that happens at a particular point in execution.
What would change if the final assignment came before `y = x`?

</details>

## 3. Swap them

Could we swap the values of `a` and `b` without losing either original
value? We can trace the assignments and check that `a` ends up as
`"right"` and `b` as `"left"`. What would happen if we performed the
swap twice?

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
Python can swap two names in one line. It finds both values on the
right before it gives either name a new one.
```

## 4. Names that explain

The arithmetic in the next cell could represent several different
situations. Could we choose one and rename the three variables to
communicate what each value represents?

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

The calculation is unchanged, but these names describe the dimensions
and area of a rectangle. Another context might call for different names.

</details>

## 5. What type is it

Could we predict the types of the following expressions and check them
with `type()` in the *cell*{.term}? `42`, `42.0`, `"42"`, `True`, `4 / 2`, `4 // 2`, `"4" + "2"`.

```python exec
id: what-type-is-it-1
print(type(4 / 2))
```

<details class="dl-answer"><summary>answer</summary>

`int`, `float`, `str`, `bool`, `float`, `int`, `str`.

Look closely at `4 / 2`. For these integer operands, `/` returns a float even when the result
is a whole number: `2.0` rather than `2`.

</details>

## 6. A number times some text

```python exec
id: a-number-times-some-text-1
print(5 * "3")
```

```predict
What will it print?

- 15
  - This reads "3" as the number it looks like.
- 33333
  - A string times a whole number is the string repeated.
- An error
  - This treats text times a number as an operation Python does not define.
```

What would `"5" + "3"` and `"5" + 3` do? We can compare their behaviour
with the multiplication above. What determines which operation Python
performs?

<details class="dl-answer"><summary>why</summary>

`5 * "3"` repeats the text five times: `33333`. `"5" + "3"` joins two
pieces of text: `53`. And `"5" + 3` stops with a `TypeError`. `+` with one
string and one number has no clear meaning, so Python stops rather than
guess. (There is
more on errors in
[Reading an error message](tutorial:reading-an-error-message).)

</details>

## 7. Text that looks like a number

Why does `int("3.7")` stop with an error, when `int(3.7)` gives 3?

<details class="dl-answer"><summary>answer</summary>

`int(3.7)` takes a number and drops the part after the decimal point.
`int("3.7")` takes a *string* and tries to read it as a whole number, and
"3.7" is not a whole number written down. `float("3.7")` works, and
`int(float("3.7"))` gets to 3 by doing the two steps in order.

</details>

## 8. Cutting, or rounding

```python exec
id: cutting-or-rounding-1
print(int(-3.7))
```

```predict
type: number

What will it print?
```

<details class="dl-answer"><summary>why</summary>

−3. `int()` cuts off the part after the decimal point, which moves the
number towards zero. That is called truncating. Rounding would give −4,
and `round(-3.7)` does. Truncation and rounding can differ for either sign: `int(3.7)` is 3,
whereas `round(3.7)` is 4. Floor division rounds towards negative
infinity, giving us another behaviour to compare.

</details>

## 9. The word False

```python exec
id: the-word-false-1
print(bool("False"))
```

```predict
What will it print?

- True
  - Text that is not empty counts as true, whatever it says.
- False
  - This reads what the text says.
```

<details class="dl-answer"><summary>why</summary>

`True`. In Python, numeric zero and empty strings are false in a
Boolean context. A non-empty string is true regardless of its contents,
so `"False"` counts as true. `bool(0)`, `bool("")` and `bool(-5)` offer
three useful comparisons. Would `bool()` be a suitable way to interpret
a person's typed answer of "yes" or "no"?

</details>

## 10. 25 plus 1 is 251

A *program*{.term} asks somebody to type their age with `input()`, then adds 1. It
prints `251` instead of `26`. What happened?

<details class="dl-answer"><summary>answer</summary>

If the result was `251`, the program probably concatenated `"25"` and
`"1"`. The expression `"25" + 1` would instead raise a `TypeError`.
For arithmetic we need to convert the input to an integer, for example
with `int(input(...))`, then add the integer 1. What happens if the
person types a word instead of digits?

</details>

## 11. Going round

<div class="dl-world" data-world="secret-messages">

A code called ROT13 moves every letter 13 places along. The cell holds
`letter` and `shift`. Can you use the Caesar shift from the tutorial to find
what `"N"` becomes? Then use that answer as `letter`, and move it 13 places
again. What do you notice?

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

</div>

<div class="dl-world" data-world="pixel-art">

Suppose our pixel values cycle through 0 to 255. Starting at 200, what
value would we reach after advancing by 128? Could we calculate that
as `new_brightness` and then apply the same transformation again?
What is special about 128 in a cycle of 256 values?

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
200 becomes 72, and 72 made 128 steps brighter becomes 200 again. There are
256 steps, so two moves of 128 go all the way round, and the pixel is back
where it began. A paint program that intends to brighten a pixel might cap the value
at 255 instead of wrapping around. [Making decisions with if, elif and
else](tutorial:making-decisions) shows how.
```

</div>

## 12. Point one plus point two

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

0.1 and 0.2 cannot be stored exactly in binary, in the same way that a
third cannot be written exactly in decimal (0.333…). The computer stores
each as the nearest number it can, and the two small differences do not
cancel. The displayed sum is `0.30000000000000004`. The small discrepancy can
matter when testing exact equality or when errors accumulate across
many calculations.

When approximate equality is appropriate, we can compare the absolute
difference with a chosen tolerance, for example `abs(a - b) < 1e-9`.
The tolerance should reflect the scale and purpose of the calculation.
Python's `math.isclose()` also supports relative and absolute tolerances.

</details>

## 13. Exact in binary

Which of these can binary floating point store exactly? `0.5`, `0.25`,
`0.1`, `0.75`, `0.3`

<details class="dl-answer"><summary>answer</summary>

`0.5`, `0.25` and `0.75` are exact. `0.1` and `0.3` are not. A fraction has a finite binary expansion if its reduced denominator
is a power of 2. A tenth has a factor of 5 in its denominator, so its
binary expansion repeats. A third repeats in decimal because 3 is
not a factor of any power of 10. A finite floating-point format also
has limits on precision and magnitude.

</details>

## 14. Hours and minutes

Could we express a duration as whole `hours` and remaining `minutes`,
then display both in an *f-string*{.term}? The next cell starts with 500
minutes. We could check the calculation by reconstructing the original
duration as `hours * 60 + minutes`.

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

## 15. Counting in cents

A shop's till stores prices in euro as *floats*{.term}. Adding up fifty items at
€0.10 gives €4.999999999999998. What should the till store instead?

<details class="dl-answer"><summary>answer</summary>

One approach is to store whole cents as integers. Fifty items at ten
cents give exactly 500 cents, which can be formatted as €5.00 for display.
Decimal arithmetic is another option for financial calculations,
particularly when a calculation involves fractions of a cent and an
explicit rounding policy.

</details>

## 16. Four answers from two values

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

`1010101010`, then `50`, then `105`, then `15`. The same two values give
four different answers, and the types decide every one.

</details>

## 17. An f-string instead

Can you rewrite the last line with an f-string, and without `str()`?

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

```python exec
id: putting-values-into-text-practice-1
share = 2 / 3
print(f"{share:.0f}")
```

```predict
type: number

What will it print?
```

What would the same value look like with `:.2f` and `:.4f`? Could we
use `f"{5:.2f}"` to distinguish formatting from changing the number
itself?

<details class="dl-answer"><summary>why</summary>

`1`. With no decimal places, 0.666… rounds up to 1. `:.2f` gives `0.67`,
`:.4f` gives `0.6667`, and `f"{5:.2f}"` gives `5.00`. So `:.2f` can add places
as well as remove them. That is useful for prices.

</details>

## 19. A price from cents

The till stores `total_cents = 1234`. Could we display it as
`Total: €12.34`? A useful test is a value such as 500 cents, where the
format should still display two decimal places.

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

## 20. From earlier: boxes and what is left

From [Algorithms, pseudocode and your first Python](tutorial:first-steps).
A shop packs eggs in boxes of 6, and it has 83 eggs. How many full boxes can
it fill, and how many eggs are left over? The cell holds `eggs` and
`box_size`. Can you keep the answers in `boxes` and `left_over`, and print
one line with an f-string, like `4 boxes and 3 left over`?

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

## 21. From earlier: the average that came out wrong

From [Algorithms, pseudocode and your first Python](tutorial:first-steps).
Somebody wants the average of two scores, 70 and 90. Their program prints
`115.0`, and the average is 80. Can you change one line so it prints `80.0`?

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
Python divides before it adds, so the first version found `90 / 2`, which is
45.0, and added 70 to it. The brackets make the addition happen first. The
answer is `80.0`, not `80`, because `/` always gives a float.
```

## 22. From earlier: counting every option

From [Powers: a closer look at `**` and `^`](tutorial:powers-in-python).

<div class="dl-world" data-world="secret-messages">

A friend wants to count all four-letter codes using the 26-letter
alphabet, allowing letters to repeat. The cell prints `30`. Could we
use a smaller case, perhaps two letters and two positions, to work out
which operation describes the intended calculation?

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
26 × 26 × 26 × 26. Python accepted `^` without an error, but it does a job
from logic, not a power.
```

</div>

<div class="dl-world" data-world="pixel-art">

An RGB pixel has three channels with 256 possible values each. The
cell is intended to count the combinations, but displays `259`. Could
we test the same idea using only two values per channel, then identify
which operator gives the correct count?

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
256 × 256 × 256. Python accepted `^` without an error, but it does a job
from logic, not a power.
```

</div>
