---
title: "Making decisions with if, elif and else — Practice"
practice_for: making-decisions
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Making decisions with if, elif and else — Practice

These problems investigate the conditions that determine a program's
behaviour. We can predict which values make a condition true, compare
that prediction with the output and look for examples that distinguish
one condition from another.

Several cells display a name such as `between` before it has been
assigned a value. The space before `print()` is where we can develop
that calculation. Once a condition works for the supplied starting
values, we can change them to investigate its boundaries.

## 1. Capitals and small letters

```python exec
id: capitals-and-small-letters-1
print("Apple" < "apple")
```

```predict
What will it print?

- True
  - Capital letters have smaller numbers than small letters.
- False
  - They are the same word, so neither comes first.
```

What would `"apple" < "banana"`, `10 == 10.0` and `"10" == 10` return?
What does each comparison tell us about the types involved?

<details class="dl-answer"><summary>why</summary>

`True`. Python compares strings character by character, using each
character's Unicode code point; the English uppercase letters A–Z
precede a–z. That is why a
simple sort puts `Zoe` before `adam`. `"apple" < "banana"` is `True` too.
`10 == 10.0` is `True`, because both are the number ten, and `"10" == 10`
is `False`, because one is text and the other a number.

</details>

## 2. One equals sign or two

What is the difference between `=` and `==`?

<details class="dl-answer"><summary>answer</summary>

`=` is used for assignment; `==` compares values for equality. In these
examples the comparison returns `True` or `False`. Python rejects
`if x = 5:` with a syntax error. Some other languages allow assignment
inside a condition, where its result may also determine the branch.
Which of the two operators would we use to change `x`, and which to
check its value?

</details>

## 3. Strictly between

Could we set `between` to `True` precisely when `n` is greater than 10
and less than 20? The values 10 and 20 themselves are excluded. Which
values would distinguish this rule from one that includes the endpoints?

```python exec
id: strictly-between-1
n = 15

print(between)
```

```inputs
between
```

```solution
title: with what you've met so far
n = 15
between = n > 10 and n < 20
print(between)
```

```solution
title: a shorter way you'll meet later
n = 15
between = 10 < n < 20
print(between)
---
Python's chained comparison checks both inequalities, with the middle
expression evaluated once. For this simple variable, both versions
produce the same result.
```

## 4. Three ifs instead of elif

The tutorial picked a word for a temperature with one `if` and some `elif`s. Here the same three tests are three separate `if` statements.

```python exec
id: three-ifs-instead-of-elif-1
temperature = 20
if temperature >= 5:
    print("cool")
if temperature >= 15:
    print("warm")
if temperature >= 25:
    print("hot")
```

How many lines will it print for a temperature of 20? And for 30?

<details class="dl-answer"><summary>why</summary>

Two lines for 20, `cool` and `warm`, and three for 30. Separate `if`
statements are separate questions, and Python asks each one in turn.
Within an `if`/`elif` chain, Python selects the first true branch. If
our goal is one category per day, testing the largest threshold first
would give a different result from the three independent statements.
Could the three independent checks be useful if we wanted to display
all thresholds reached?

</details>

## 5. Positive, negative or zero

The sign of a real number falls into three categories. Could we set
`sign` to `"positive"`, `"negative"` or `"zero"` as appropriate? What
would we expect for values just below and just above zero?

```python exec
id: positive-negative-or-zero-1
n = 0

print(sign)
```

```inputs
sign
```

```solution
n = 0
if n > 0:
    sign = "positive"
elif n < 0:
    sign = "negative"
else:
    sign = "zero"
print(sign)
---
There are three cases, and zero has to be one of them. With
`if n >= 0: sign = "positive"`, zero gets the name `"positive"`, so zero is a particularly useful boundary test.
```

## 6. Even and positive

Could we describe an integer using both its parity and its sign? The
result `description` might be `"even and positive"` or `"odd and negative"`.
What description should zero receive?

```python exec
id: even-and-positive-1
n = -7

print(description)
```

```inputs
description
```

```solution
title: with what you've met so far
n = -7
if n % 2 == 0:
    parity = "even"
else:
    parity = "odd"
if n > 0:
    sign = "positive"
elif n < 0:
    sign = "negative"
else:
    sign = "zero"
description = parity + " and " + sign
print(description)
---
Even or odd, and the sign, are two separate questions, so the code makes
two separate decisions. One long `if` would need six paths.
```

```solution
title: a shorter way you'll meet later
n = -7
parity = "even" if n % 2 == 0 else "odd"
sign = "positive" if n > 0 else "negative" if n < 0 else "zero"
description = parity + " and " + sign
print(description)
---
`"even" if n % 2 == 0 else "odd"` is an if-else that fits on one line: it
gives `"even"` when the condition is true, and `"odd"` when it is not.
```

## 7. And, or, not

This cell prints every result of `and` and `or`. It uses a *loop*{.term}, which is
in [Repeating steps with loops](tutorial:repeating-yourself). We can focus on the four pairs of inputs and the two corresponding
outputs, then use them as a reference for our own predictions.

```python exec
id: boolean-operators-1
for p in [True, False]:
    for q in [True, False]:
        print(p, q, "   and:", p and q, "   or:", p or q)
```

Can you say what each of these gives: `True and False`, `True or False`,
`not True`, `not (5 > 3)`, `(5 > 3) and (2 > 4)`, `(5 > 3) or (2 > 4)`?

<details class="dl-answer"><summary>answer</summary>

`False`, `True`, `False`, `False`, `False`, `True`.

</details>

## 8. Half price

A cinema offers half price to anyone under 16 or over 65. Could we
express that rule as `half_price`? How would we test ages 15, 16, 65 and
66 to distinguish the strict boundaries from inclusive ones?

```python exec
id: half-price-1
age = 70

print(half_price)
```

```inputs
half_price
```

```solution
age = 70
half_price = age < 16 or age > 65
print(half_price)
---
With `and`, nobody would get half price: no age is both under 16 and over
65. When a condition comes out `True` for nothing, or for everything, look
at the operator first.
```

## 9. A good password

For this exercise, a password meets our example rule if it has at
least eight characters and contains a digit. The cell supplies
`has_digit` as a Boolean rather than calculating it. Could we combine
it with `len(password)` to determine `acceptable`? When testing a
different password, we would also need to update `has_digit`.
This simple rule is an exercise in conditions, not a complete password
security policy.

```python exec
id: a-good-password-1
password = "otter2026"
has_digit = True

print(acceptable)
```

```inputs
acceptable
```

```solution
password = "otter2026"
has_digit = True
acceptable = len(password) >= 8 and has_digit
print(acceptable)
---
There is no `== True` on the end. `has_digit` is already `True` or
`False`, so comparing it with `True` adds a step and says nothing new.
```

## 10. A leap year

In the Gregorian calendar, a year is a leap year if divisible by 4,
except that a century year must also be divisible by 400. So 2024 is, 1900 is not, and 2000
is. Can you set `is_leap` for any `year`?

```python exec
id: a-leap-year-1
year = 1900

print(is_leap)
```

```inputs
is_leap
```

```hint
Build it in two parts: "divided by 4 and not a century", or "divided by
400". Can you write each part on its own first?
```

```solution
year = 1900
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(is_leap)
---
Python does not need the brackets, because it does `and` before `or`.
They are there for the reader. Try 2024, 2000, 2023 and 1600 too.
```

## 11. Two opposites

For ordinary real numbers, could we express `not (a > b)` as a single
comparison? For Boolean values, what expression is equivalent to
`not (a and b)`? We can check the latter against all four input pairs.

<details class="dl-answer"><summary>answer</summary>

`a <= b`. The opposite of "greater than" is "less than *or equal to*".
Equality is the boundary case that distinguishes `<=` from `<`.

`(not a) or (not b)`. The opposite of "both" is "at least one is not". This
is De Morgan's law. Its other half says the opposite of "either" is "neither".
We meet it again in
[Logic: truth tables, XOR and De Morgan's laws](tutorial:logic-and-truth).

</details>

## 12. A condition that protects

```python exec
id: a-condition-that-protects-1
n = 0
if n != 0 and 10 / n > 1:
    print("yes")
else:
    print("no")
```

```predict
What will it print?

- yes
  - 10 divided by something is more than 1.
- no
  - The first half is `False`, so the whole `and` is `False`.
- An error
  - Dividing by zero stops Python.
```

<details class="dl-answer"><summary>why</summary>

It prints `no`, with no error. Python stops checking an `and` as soon as
one side is `False`, because nothing on the right could make the whole
thing `True`. This is called *short-circuiting*, and here it guards the
division. Swap the two conditions, and the *program*{.term} stops with a
`ZeroDivisionError`.

</details>

## 13. Opposite signs

Could we set `opposite` to `True` exactly when one of the two real
numbers is strictly negative and the other strictly positive? Zero is
neither. The initial values in the cell help test that boundary.

```python exec
id: opposite-signs-1
a = 0
b = -5

print(opposite)
```

```inputs
opposite
```

```solution
title: with what you've met so far
a = 0
b = -5
opposite = (a < 0 and b > 0) or (a > 0 and b < 0)
print(opposite)
```

```solution
title: a shorter way you'll meet later
a = 0
b = -5
opposite = a != 0 and b != 0 and ((a < 0) != (b < 0))
print(opposite)
---
This version first rules out zero, then compares whether the two
numbers are negative. For real numbers, the two nonzero signs differ
exactly when one is positive and the other negative. Without the zero
checks, the expression would wrongly accept zero paired with a negative.
```

## 14. Near a hundred

Can you set `near` to `True` when `n` is within 20 of 100, or within 20 of
200? `abs()` gives the size of a number without its sign: `abs(-7)` is 7.

```python exec
id: near-a-hundred-1
n = 185

print(near)
```

```inputs
near
```

```solution
n = 185
near = abs(n - 100) <= 20 or abs(n - 200) <= 20
print(near)
---
`abs(n - target) <= 20` is the general shape of "within 20 of". It saves
two comparisons for each target.
```

## 15. One more path

<div class="dl-world" data-world="secret-messages">

Could we extend our Caesar shift to both A–Z and a–z, preserving the
case and leaving other characters unchanged? The cell begins with `q`.
What should happen to `Z`, `z`, a space or an accented letter?

```python exec
id: one-more-path-1--secret-messages
character = "q"
shift = 3

print(moved)
```

```inputs
moved
```

```hint
Three paths: A–Z counts from `"A"`, a–z from `"a"`, and other
characters are preserved. A chained comparison can identify each range.
```

```solution
character = "q"
shift = 3
if "A" <= character <= "Z":
    moved = chr((ord(character) - ord("A") + shift) % 26 + ord("A"))
elif "a" <= character <= "z":
    moved = chr((ord(character) - ord("a") + shift) % 26 + ord("a"))
else:
    moved = character
print(moved)
---
`q` moves to `t`. The two letter paths are the same shift, with a
different starting letter.
```

</div>

<div class="dl-world" data-world="pixel-art">

The tutorial's challenge changed a pixel's brightness. Now the brightness
comes from colour. An RGB pixel has three channels from 0 to 255. For
this exercise, we use their arithmetic mean as a simple brightness
estimate. Could we set `pixel` to `"#"` for a mean of at least 170,
`"+"` for a mean from 85 up to but excluding 170, and `"."` otherwise?
What if the mean is 169.5?

```python exec
id: one-more-path-2--pixel-art
red = 200
green = 40
blue = 90

print(pixel)
```

```inputs
pixel
```

```hint
Which number decides between the three symbols? Can you find it from `red`,
`green` and `blue` first? Then there are three paths: `if`, `elif`, `else`.
```

```solution
red = 200
green = 40
blue = 90
brightness = (red + green + blue) / 3
if brightness >= 170:
    pixel = "#"
elif brightness >= 85:
    pixel = "+"
else:
    pixel = "."
print(pixel)
---
The brightness is 110, so it is `+`. Weighted grayscale conversions often give green a larger weight than
red or blue. Here we are testing the classification rule using a
simple mean.
```

</div>

## 16. Which families

Can you set `summary` to say which number families `value` belongs to,
the way the tutorial's last task does? For example
`"-3 is an integer, and so rational and real"`.

```python exec
id: which-families-1
value = -3

print(summary)
```

```inputs
summary
```

```solution
value = -3
is_integer = value == int(value)
is_natural = is_integer and value >= 0
if is_natural:
    summary = f"{value} is natural, and so an integer, rational and real"
elif is_integer:
    summary = f"{value} is an integer, and so rational and real"
else:
    summary = f"{value} is rational and real, but not an integer"
print(summary)
---
The families sit one inside the next, and that gives the code its shape:
the first test that comes out true gives the most exact answer.
```

## 17. Is every float rational

The tutorial's classifier says every Python *float*{.term} is rational. Is that
true?

<details class="dl-answer"><summary>one good answer</summary>

Every finite Python float represents a rational number: an integer
multiplied by a power of two. Infinity and NaN are special values and
are not rational numbers.

`math.pi` is a finite float approximating the irrational number π.
A computer can also represent π symbolically, for example as a
mathematical expression, rather than as an exact finite binary
floating-point value. What does our classifier tell us about the
stored approximation, rather than the number we intended to represent?

</details>

## 18. A possible triangle

Three positive lengths form a non-degenerate triangle when each is
less than the sum of the other two. Could we express this as `possible`?
The supplied values do not form a triangle. How would we test lengths
such as 3, 4 and 7, or the same three lengths in another order?

```python exec
id: a-possible-triangle-1
a = 1
b = 10
c = 2

print(possible)
```

```inputs
possible
```

```solution
a = 1
b = 10
c = 2
possible = a + b > c and a + c > b and b + c > a
print(possible)
---
Checking only `a + b > c` would accept 1, 10, 2, because the longest
side is `b`. We can check all three inequalities, or identify the
longest side first and compare it with the sum of the other two.
```
