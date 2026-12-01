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

How can we express a rule in Python so that a program behaves as
we intend? The questions on this page give us opportunities to
examine comparisons, combine conditions and investigate the
different paths a program can take.

Some of the starter cells try to display a result before the
corresponding name has been assigned a value.
The space before the final call to `print()` is a place to
develop the calculation. We can then change the starting values
to see which examples give us the most useful evidence.

## 1. Capitals and small letters

A program comparing two words may consider their case as well as
their spelling. What ordering does Python use?

```python exec
id: capitals-and-small-letters-1
print("Apple" < "apple")
```

```predict
What output do you expect?

- True
  - Capital letters have smaller numbers than small letters.
- False
  - They are the same word, so neither comes first.
```

We could also compare `"apple" < "banana"`, `10 == 10.0`
and `"10" == 10`. What information does each result give us
about the values involved?

<details class="dl-answer"><summary>why</summary>

Python compares strings character by character, using the
Unicode code points of their characters. The English uppercase
letters A–Z precede the lowercase letters a–z, so both string
comparisons give `True`.

The integer 10 and the float 10.0 are numerically equal.
The string "10" and the integer 10 are different values,
so the last comparison gives `False`.

</details>

## 2. One equals sign or two

A program needs to change the value associated with a name
in one place and examine that value in another. How do
`=` and `==` express these two operations?

<details class="dl-answer"><summary>answer</summary>

An assignment using `=` associates a name with a value.
A comparison using `==` evaluates to a Boolean.

For instance, `x = 5` changes the association of the name
`x`, while `x == 5` asks whether the associated value
equals 5. Writing `if x = 5:` in Python raises a syntax
error. Other languages make different decisions about which
assignments are permitted in conditions.

</details>

## 3. Strictly between

Imagine a range of numbers whose endpoints are excluded.
We want `between` to be true for values of `n` strictly
between 10 and 20, and false otherwise.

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

Can we find four starting values that would distinguish
this rule from one in which either endpoint was included?

## 4. Three ifs instead of elif

Our temperature report in the tutorial gave each temperature
one category. The next program instead uses three independent
conditions.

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

What lines appear at 20 degrees? What happens at 30?

<details class="dl-answer"><summary>why</summary>

At 20 degrees, the first two conditions are true, so the
program displays "cool" and "warm". At 30 degrees, all three
conditions are true.

An `if`/`elif` chain chooses only the first branch whose
condition is true. We could use such a chain, beginning
with the highest threshold, to report a single category.

Alternatively, perhaps our report is intended to show
every threshold a temperature has reached. The independent
conditions would then be useful.

</details>

## 5. Positive, negative or zero

Every ordinary real number has exactly one of three
descriptions: positive, negative or zero. Our variable
`sign` should contain the corresponding word.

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

The example begins at zero. What additional inputs would
give us a way to investigate all three possible results?

## 6. Even and positive

A number has more than one property. An integer can be
even or odd, and it can also be positive, negative or
zero.

We want `description` to combine both properties, as in
"even and positive". What description should zero receive?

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
`"even" if n % 2 == 0 else "odd"` is a conditional expression. The
result is `"even"` when the condition is true and `"odd"` otherwise.
```

Could we use these separate decisions to produce another
description, such as whether the integer is divisible
by 3 as well?

## 7. And, or, not

The following cell uses two *loops*{.term} to explore all
four possible pairs of Boolean values. We will meet loops
in [Repeating steps with loops](tutorial:repeating-yourself).
For now, we can examine the table of results they produce.

```python exec
id: boolean-operators-1
for p in [True, False]:
    for q in [True, False]:
        print(p, q, "   and:", p and q, "   or:", p or q)
```

What would each expression evaluate to?

- `True and False`, `True or False`
- `not True`, `not (5 > 3)`
- `(5 > 3) and (2 > 4)`, `(5 > 3) or (2 > 4)`

<details class="dl-answer"><summary>answer</summary>

The results are False, True, False, False, False and True.

The two comparisons in the final pair evaluate to True
and False respectively. That lets us relate their behaviour
to the first pair of expressions.

</details>

## 8. Half price

A cinema offers half price to people under 16 or over 65.
The variable `half_price` should tell us whether somebody
of the given age qualifies.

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

Which ages would help us decide whether the limits were
implemented as the cinema intended?

## 9. A good password

For this exercise, a password meets our example rule if it
contains at least eight characters and at least one digit.

The variable `has_digit` already tells us whether the
second requirement has been met. We want `acceptable`
to indicate whether both requirements are met.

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

We could invent four passwords that distinguish the four
possible pairs of conditions, updating `has_digit` for
each example.

This is an exercise in expressing a rule, rather than a
complete policy for securing accounts.

## 10. A leap year

The Gregorian calendar uses a rule with an exception and
an exception to that exception:

- Years divisible by 4 are leap years.
- Years divisible by 100 are not leap years, unless they
  are divisible by 400.

We want `is_leap` to tell us whether the year in the cell
is a leap year.

```python exec
id: a-leap-year-1
year = 1900

print(is_leap)
```

```inputs
is_leap
```

```hint
The rule has two parts: "divisible by 4 but not by 100", or "divisible
by 400". Could we express each part as a separate condition first?
```

```solution
year = 1900
is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(is_leap)
---
The `and` operator has higher precedence than `or`. The brackets make
that grouping explicit for the reader. The years 2024, 2000, 2023 and
1600 give us further cases to investigate.
```

How many different kinds of year would we need to test to
investigate every part of this rule?

## 11. Two opposites

For ordinary real numbers, how could we express the
condition `not (a > b)` using just one comparison?

For Boolean values, what expression would have the same
truth table as `not (a and b)`?

<details class="dl-answer"><summary>answer</summary>

The first expression is equivalent to `a <= b`.
Equal values are an important example: neither value
is greater than the other.

The second is equivalent to `(not a) or (not b)`.
We can check all four possible pairs of Boolean values
to verify that the expressions agree.

This relationship is one of De Morgan's laws. The other
connects `not (a or b)` with `(not a) and (not b)`.
[Logic: truth tables, XOR and De Morgan's laws](tutorial:logic-and-truth)
explores these ideas further.

</details>

## 12. A condition that protects

The order of two conditions can affect whether a
calculation takes place at all.

```python exec
id: a-condition-that-protects-1
n = 0
if n != 0 and 10 / n > 1:
    print("yes")
else:
    print("no")
```

```predict
What output do you expect?

- yes
  - 10 divided by something is more than 1.
- no
  - The first half is `False`, so the whole `and` is `False`.
- An error
  - Dividing by zero stops Python.
```

<details class="dl-answer"><summary>why</summary>

The program displays "no". The first condition is false, which is
sufficient to determine the result of the `and` expression. Python
therefore skips the division.

This is called *short-circuiting*. In this example the order
of evaluation allows the first condition to protect the
second. Reversing the conditions would cause a
`ZeroDivisionError` when `n` is zero.

</details>

## 13. Opposite signs

We would like `opposite` to tell us whether two ordinary
real numbers have opposite signs: one strictly positive,
the other strictly negative.

Zero has neither of those signs. The starting values offer
a case in which exactly one value is zero.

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

Could we make a table of inputs that covers all combinations
of positive, negative and zero? We can use that table to
compare the two implementations.

## 14. Near a hundred

Suppose a game gives a reward for reaching a number within
20 of either 100 or 200, including the endpoints.

We can represent distance along the number line using
`abs()`: for example, `abs(-7)` is 7. The variable
`near` should indicate whether the player qualifies.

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
`abs(n - target) <= 20` expresses the distance from a target in a
single comparison, rather than specifying both endpoints separately.
```

What numbers define the two qualifying intervals? Would
a value of 150 qualify?

## 15. One more path

<div class="dl-world" data-world="secret-messages">

Our Caesar shift has so far worked with uppercase letters.
We want a version that can also move lowercase English
letters while preserving their case. Other characters,
including accented letters, should remain unchanged.

The result of applying the shift to `character` should
be stored as `moved`.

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

Could we use the same calculation with a negative shift?
How would we investigate whether applying a shift and its
opposite recovers the original character?

</div>

<div class="dl-world" data-world="pixel-art">

Imagine displaying a colour picture on a screen that can
show three shades. For this investigation, we estimate
each RGB pixel's brightness using the arithmetic mean
of its three channels.

The variable `pixel` should contain one of the symbols:

- `"#"` when the mean is at least 170;
- `"+"` when the mean is at least 85 but less than 170;
- `"."` otherwise.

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
The brightness estimate is 110, so the selected symbol is `+`. Weighted grayscale conversions often give green a larger weight than
red or blue. Here we are testing the classification rule using a
simple mean.
```

Could we make two different colours that receive the same
symbol? We could also investigate what happens to a colour
whose mean is just below one of the thresholds.

</div>

## 16. Which families

The number families we have explored have a nested
relationship. Every natural number is an integer,
and every integer is rational and real.

For the finite numeric value in the cell, we want `summary` to name
the smallest number family containing that value, together with the
larger families. The example uses
the convention that zero is a natural number.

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

What would change in the conditions if our definition of
natural numbers excluded zero?

## 17. Is every float rational

The classifier in the tutorial treats finite Python
*floats*{.term} as rational numbers. How can this be true
when we use a float to represent an irrational number
such as π?

<details class="dl-answer"><summary>one good answer</summary>

Every finite Python float represents a rational number:
an integer multiplied by a power of two. Special values
such as infinity and NaN are not rational numbers.

The value `math.pi` is a finite rational approximation
to π, rather than π itself. We could instead represent
the mathematical constant symbolically.

Our choice of representation determines what the
classifier is actually examining.

</details>

## 18. A possible triangle

We have three positive lengths. They can form a
non-degenerate triangle if each length is strictly
less than the sum of the other two.

The variable `possible` should tell us whether that
relationship holds for the supplied lengths.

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

The lengths 3, 4 and 7 describe a boundary case.
Would permuting the three values ever change our result?
That property gives us a useful way to investigate our
condition.

