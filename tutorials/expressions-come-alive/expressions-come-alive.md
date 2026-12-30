---
title: "Polynomials: representing and combining them in Python"
year: "2026-2027"
version: 2026.12.30.1
covers:
  expressions-versus-equations:
    covers: [MIT-1.5]
  representing-polynomials:
    covers: [MIT-1.6]
  evaluating-polynomials:
    covers: [MIT-1.6]
  displaying-polynomials:
    covers: [MIT-1.6]
  adding-polynomials:
    covers: [MIT-1.6]
  multiplying-polynomials:
    covers: [MIT-1.8]
  subtracting-and-scaling:
    covers: [MIT-1.6]
worlds:
  rockets: Rockets. Can two rockets reach the same height at the same time?
  electronics: Electronics. Can more current mean less power for a circuit?
---

# Polynomials: representing and combining them in Python

Could we miss the highest point of a rocket’s flight by measuring
the height once a second?

Let’s start the clock as a model rocket begins to coast, 2 m above
the ground and travelling straight up at 15 m/s. With the motor off
and air resistance left out, we can model the height in metres after
$t$ seconds by $2 + 15t - 4.9t^2$.

The cell uses three numbers to calculate four heights. After
the run, compare the rows for one and two seconds with your
prediction.

```python exec
id: opening-1
rocket = [2, 15, -4.9]    # 2 + 15t - 4.9t^2, with the constant first

for t in [0, 1, 2, 3]:
    height = rocket[0] + rocket[1] * t + rocket[2] * t ** 2
    print(t, "s:", round(height, 1), "m")
```

```predict
type: choice

Is the rocket higher after 1 second or after 2 seconds?

- After 1 second
  - From 1 s to 2 s the $15t$ term gains 15 m. How much does the $-4.9t^2$ term take away over the same second?
- After 2 seconds
- The same height both times
  - A rocket going up and coming down could pass the same height twice.
```

The rocket is 12.1 m up after one second and 12.4 m up after
two. The second reading is higher by just 30 cm.

What happened in between? You could add `1.5` between `1` and `2`
in the list of times. Would a higher reading rule out 12.4 m as the peak?
What could a lower reading tell us?

We’ll use lists to store formulae, then write functions to evaluate,
add and multiply them. You can follow the rocket or investigate
why a circuit might receive less power as the current rises.
Both models use example values.

## Expressions versus equations

If $x = 5$, we can **evaluate** the *expression* $3x + 7$.
We substitute 5 for $x$ and get $3 \times 5 + 7 = 22$.

Now suppose we know the answer is 22 and want to find $x$.
The *equation* $3x + 7 = 22$ says the two sides are equal.
To **solve** the equation we look for every value of $x$ that
makes the statement true. Here only 5 works.

| Starting point | What we want to know |
|---|---|
| Expression $3x + 7$ | What value do we get for a chosen $x$? |
| Equation $3x + 7 = 22$ | Which values of $x$ give us 22? |

### Three kinds of equals

On paper, $x = x + 1$ is an equation with no solution, because no
number is one more than itself. Here it is in Python.

```python exec
id: three-kinds-of-equals-1
x = 5
x = x + 1
print(x)
```

```predict
type: choice

What will `print(x)` show after the second assignment?

- 6
- 5
  - Which value of `x` does Python use on the right of `=`?
    There is [a closer look at this](tutorial:equals-three-ways).
- An error
  - Python can calculate the right-hand side using the value from line 1.
- False
  - A comparison would use `==` in Python.
```

Python uses the current value of `x` to calculate `5 + 1`, then
stores 6 under the name `x`. The next cell uses the new value,
so we’ll need to run the first cell before trying the comparison.

```python exec
id: three-kinds-of-equals-2
print(3 * x + 7 == 25)
```

That prints `True`, because $3 \times 6 + 7 = 25$. Here are the three
jobs an equals sign can do:

| Written | Where | Means |
|---|---|---|
| `x = x + 1` | Python | Find the value of the right side, then keep it under the name `x`. |
| `3 * x + 7 == 25` | Python | Are these two values equal? The answer is `True` or `False`. |
| $3x + 7 = 25$ | maths | A statement, true for some values of $x$. |

We’ll return to solving equations in
[Solving equations: linear, quadratic and simultaneous](tutorial:cracking-equations).
For now, let’s see how Python could evaluate a formula of any length.

## Representing polynomials

The rocket formula is a *polynomial*. Each piece we add is a
*term*, such as $15t$ or $-4.9t^2$. The number multiplying the
power is the *coefficient*, including its sign.

In a polynomial in $x$, the exponents can be 0, 1, 2 and so on.
A constant has a place too, at exponent 0.

In $3x^2 + 5x - 2$ there are three terms:

| Term | Coefficient | Power of $x$ |
|---|---|---|
| $3x^2$ | 3 | $x^2$ |
| $5x$ | 5 | $x^1$ |
| $-2$ | $-2$ | $x^0$ |

The *constant term* $-2$ stays the same whatever value we give
$x$. We put the constant first in our list. Each **index** (position in
the list, starting at 0) **matches the exponent**.

$$3x^2 + 5x - 2 \quad\leftrightarrow\quad [-2, 5, 3]$$

Reading from index 0 gives us $-2$, then $5x$, then $3x^2$.
The [page on powers](tutorial:numbers-and-their-families)
explores what the exponents mean.

The *degree* is the largest exponent with a non-zero
coefficient, once we’ve combined like terms. A non-zero constant
has degree 0. Degrees 1, 2 and 3 give us *linear*, *quadratic*
and *cubic* polynomials. We’ll treat the all-zero list separately.

In the cubic below, what would happen to the powers if we
left out the zero?

```python exec
id: representing-polynomials-1
constant_5 = [5]              # just the number 5
linear = [3, 2]               # 2x + 3
quadratic = [-2, 5, 3]        # 3x^2 + 5x - 2
cubic = [1, 0, -3, 2]         # 2x^3 - 3x^2 + 1

print("Constant:", constant_5)
print("Linear:", linear)
print("Quadratic:", quadratic)
print("Cubic:", cubic)
```

In `[1, 0, -3, 2]`, the zero holds the place for $x^1$.
Removing the zero would give `[1, -3, 2]`, or $2x^2 - 3x + 1$.
Even the degree would change.

## Evaluating polynomials

To *evaluate* a polynomial means to find its value for one chosen value
of $x$. For $3x^2 + 5x - 2$ at $x = 4$:

$$3(16) + 5(4) - 2 = 48 + 20 - 2 = 66$$

Reading the list in index order gives us the same total,
$-2 + 5(4) + 3(16)$. At each index $i$, we multiply the
coefficient $c_i$ by $x^i$ and add the result to a running
total. We can write the loop as a sum, as in
[Repeating steps with loops](tutorial:repeating-yourself).

$$p(x) = \sum_{i=0}^{n} c_i \cdot x^i$$

Here $\sum$ means add the terms from index 0 to the last index $n$.

### Your turn

The opening cell used exactly three coefficients. How could
`evaluate_poly(coeffs, x)` return the value for any non-empty
list? You could trace a loop for `[-2, 5, 3]` and `x = 4` first.

The starter defines the function. Until you add a `return`
statement, a call gives `None`. **Compare with a solution**
shows the returned values for the inputs below the cell.

<div class="dl-world" data-world="rockets">

The first two calls use time in seconds for `x`. Which
coefficient alone gives us the rocket’s starting height?

```python exec
id: your-turn-1--rockets
rocket = [2, 15, -4.9]


def evaluate_poly(coeffs, x):
    """The value at x of the polynomial whose coefficients are in coeffs."""
    # Your code here.
```

```hint
What did the opening cell do with `rocket[0]`, `rocket[1]` and
`rocket[2]`? How could a loop do the same for every index?
```

```inputs
guess: yes
evaluate_poly(rocket, 0)
evaluate_poly(rocket, 2)
evaluate_poly([-2, 5, 3], 4)
evaluate_poly([-2, 5, 3], 0)    # only the constant term is left
evaluate_poly([1], 999)         # a constant polynomial
```

```solution
def evaluate_poly(coeffs, x):
    """The value at x of the polynomial whose coefficients are in coeffs."""
    total = 0
    for i, c in enumerate(coeffs):
        total = total + c * x ** i
    return total
---
At time zero the terms involving time vanish. The constant
gives the starting height, 2 m. At two seconds the function
returns `12.399999999999999`. The earlier cell rounds the
height to one decimal place for display, so we saw `12.4`.

```

</div>

<div class="dl-world" data-world="electronics">

In this model a supply provides 12 volts with no current
flowing. Its internal resistance is 2 ohms. As the current $I$
in amps rises, the voltage across the external circuit falls.

The power reaching the circuit in watts is $12I - 2I^2$.
Which of the three currents in the table gives the most power?
We’ll see where the formula comes from when we expand brackets.

```python exec
id: your-turn-1--electronics
supply = [0, 12, -2]    # 12I - 2I^2


def evaluate_poly(coeffs, x):
    """The value at x of the polynomial whose coefficients are in coeffs."""
    # Your code here.
```

```hint
Why is the first number in `supply` a 0? Which power of $I$ does each
number go with?
```

```inputs
guess: yes
evaluate_poly(supply, 1)
evaluate_poly(supply, 3)
evaluate_poly(supply, 6)
evaluate_poly([-2, 5, 3], 4)
evaluate_poly([1], 999)         # a constant polynomial
```

```solution
def evaluate_poly(coeffs, x):
    """The value at x of the polynomial whose coefficients are in coeffs."""
    total = 0
    for i, c in enumerate(coeffs):
        total = total + c * x ** i
    return total
---
At 1 A, 3 A and 6 A the circuit receives 10 W, 18 W and 0 W
respectively. At 6 A the voltage across the circuit has fallen
to zero. The supply still produces heat inside. These are
calculations for the model.

How could we tell whether 3 A gives the most power among
*all* currents from 0 to 6 A?

[Parabolas: completing the square](tutorial:parabolas) finds the best
current.
```

</div>

## Displaying polynomials

Our list `[-2, 5, 3]` starts with the constant. On paper we
often start with the highest power. Let’s write a function
`poly_to_string(coeffs)` to return `"3x^2 + 5x - 2"`.

### Your turn

One way in is to start with a single term. Which of these
examples would you use to test each part of the function?

- `[7]` gives `"7"`. The constant needs no `x`.
- `[0, 1]` gives `"x"` and `[0, -1]` gives `"-x"`. We keep
  the minus sign even when we leave out the 1.
- `[0, 0, 1]` gives `"x^2"`. A zero coefficient leaves no
  trace in the text, unless every coefficient is zero.
  Then we want `"0"`.

For several terms, leave off a leading plus sign and put
spaces around the signs between terms. In the display, `^`
marks a power. In a Python calculation we use `**`.

```python exec
id: your-turn-3
def poly_to_string(coeffs):
    """A readable form of a polynomial, highest power first."""
    # Your code here.
```

```hint
Which power should come first in the string? Can you make a loop over
the indexes, from the highest down to 0?
```

```inputs
poly_to_string([-2, 5, 3])
poly_to_string([0, 0, 1])       # x^2
poly_to_string([7])
poly_to_string([0, 1])          # x
poly_to_string([1, 0, -3, 2])   # a zero in the middle
poly_to_string([0, -1])         # a first term with a minus sign
```

```solution
def poly_to_string(coeffs):
    """A readable form of a polynomial, highest power first."""
    parts = []
    for power in range(len(coeffs) - 1, -1, -1):
        c = coeffs[power]
        if c == 0:
            continue
        if power == 0:
            piece = str(abs(c))
        else:
            variable = "x" if power == 1 else f"x^{power}"
            piece = variable if abs(c) == 1 else f"{abs(c)}{variable}"
        sign = "-" if c < 0 else "+"
        parts.append((sign, piece))
    if not parts:
        return "0"
    first_sign, first = parts[0]
    text = ("-" if first_sign == "-" else "") + first
    for sign, piece in parts[1:]:
        text = text + f" {sign} {piece}"
    return text
---
Each term is kept as a sign and a piece, so the first term can be
treated differently from the rest. For a list of zeros the function returns `"0"`.
```

## Adding polynomials

To add two polynomials, we add the coefficients of matching
powers of $x$.

$$(3x^2 + 5x - 2) + (x^2 - 3x + 7) = 4x^2 + 2x + 5$$

Python’s `+` would join two lists end to end. We want to add
the numbers at matching indices instead.
`[-2, 5, 3]` and `[7, -3, 1]` give `[5, 2, 4]`.

When the lists differ in length, a missing coefficient counts
as zero. To add $2x + 3$ to a quadratic, for example, we can
treat `[3, 2]` as `[3, 2, 0]`.

### Your turn

Let’s have `add_poly(a, b)` return a new list as long as
the longer input. If every term cancels, what should remain
in each position?

```python exec
id: your-turn-5
def add_poly(a, b):
    """The sum of two polynomials, as a new coefficient list."""
    # Your code here.
```

```hint
How long should the answer be? What should you add at an index that
one of the lists does not reach?
```

```inputs
guess: yes
add_poly([-2, 5, 3], [7, -3, 1])
add_poly([3, 2], [-2, 5, 3])    # different lengths
add_poly([1, 1], [-1, -1])      # everything cancels
```

```solution
def add_poly(a, b):
    """The sum of two polynomials, as a new coefficient list."""
    length = max(len(a), len(b))
    result = []
    for i in range(length):
        left = a[i] if i < len(a) else 0
        right = b[i] if i < len(b) else 0
        result.append(left + right)
    return result
---
A missing coefficient counts as 0, because a polynomial of lower degree
has zero coefficients for the higher powers. `add_poly([1, 1], [-1, -1])`
returns `[0, 0]`, which is the polynomial 0.
```

## Multiplying polynomials

For $(2x + 3)(x + 4)$ we start with two terms in each bracket.
Each term in the first bracket multiplies every term in the
second. We call this *expanding the brackets*.

One way to keep track of the four products is **FOIL**.
We multiply the First terms, then the Outer pair, the Inner
pair and finally the Last terms. Which two products will
share a place in the list?

$$(2x + 3)(x + 4) = 2x^2 + 8x + 3x + 12 = 2x^2 + 11x + 12$$

### Your turn, on paper

You could work on paper or record the expansions after the
`#` marks, highest power first. Python skips comments. Later
we’ll compare these answers with lists, constant first.

- $(x + 3)(x - 2)$
- $(2x - 1)^2$, which is $(2x - 1)(2x - 1)$

```python exec
id: your-turn-on-paper-1
# (x + 3)(x - 2) =
# (2x - 1)^2 =
```

```hint
after: 2 unchanged runs
Every term in the first bracket meets every term in the second. For
$(x + 3)(x - 2)$ that is four products: $x \times x$, $x \times (-2)$,
$3 \times x$ and $3 \times (-2)$. Which two contribute to the coefficient of $x^1$?
```

<details class="dl-answer"><summary>answer</summary>

$(x + 3)(x - 2) = x^2 - 2x + 3x - 6 = x^2 + x - 6$.

$(2x - 1)^2 = 4x^2 - 2x - 2x + 1 = 4x^2 - 4x + 1$.

</details>

### Turning expanding into code

In $(2x + 3)(x + 4)$ the $8x$ and $3x$ both belong at
index 1. The first comes from indices 1 and 0, the other
from 0 and 1.

When we multiply $a_i x^i$ by $b_j x^j$, the result is
$a_i b_j x^{i+j}$. We **multiply the coefficients** and
**add the indices**. Several products can land at the same
index, so each one adds to the total already there.

How could `multiply_poly(a, b)` visit every pair of indices
and return a new list? In the comparison table, the second
and third rows correspond to the expansions you tried above.

```python exec
id: your-turn-7
def multiply_poly(a, b):
    """The product of two polynomials, as a new coefficient list."""
    # Your code here.
```

```hint
How long is the answer? Multiplying a degree 1 polynomial by a degree 1
polynomial gives degree 2. How many coefficients does a degree 2
polynomial have?
```

```hint
after: 3 errors
title: the steps, in words
    SET result_length = length(a) + length(b) - 1
    CREATE a result list of that length, filled with zeros
    FOR each index i in a:
        FOR each index j in b:
            ADD a[i] * b[j] to result[i + j]
    RETURN result
```

```inputs
guess: yes
multiply_poly([3, 2], [4, 1])      # (2x + 3)(x + 4)
multiply_poly([3, 1], [-2, 1])     # (x + 3)(x - 2)
multiply_poly([-1, 2], [-1, 2])    # (2x - 1)^2
multiply_poly([1, 1], [1, 1])      # (x + 1)^2
```

```solution
def multiply_poly(a, b):
    """The product of two polynomials, as a new coefficient list."""
    result = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            result[i + j] = result[i + j] + a[i] * b[j]
    return result
---
The line `result[i + j] = ...` is where the powers add. The list
representation was chosen so that the coefficient at index $i$, times
the coefficient at index $j$, lands at index $i + j$.
```

### Squaring a sum

Would a test at $x = 0$ catch a missing middle term?
The cell prints $x$, then $(x + 3)^2$, then $x^2 + 9$.
We can compare the last two columns in each row and use
algebra to decide what happens beyond the four rows.

```python exec
id: squaring-a-sum-1
for x in [0, 1, 2, 10]:
    print(x, (x + 3) ** 2, x ** 2 + 9)
```

```predict
type: choice

When are $(x + 3)^2$ and $x^2 + 9$ equal?

- For every $x$
  - Squaring each part of the sum looks like the way to square the
    whole sum. There is [a closer look at this](tutorial:squaring-a-sum).
- For one value of $x$ only
- Never
  - What happens to each side when $x$ is zero?
```

Only the row for $x = 0$ shows a match. Expanding the brackets
explains why. We get $(x + 3)^2 = x^2 + 6x + 9$. The $6x$ is missing from $x^2 + 9$,
and $6x$ is zero only when $x$ is zero. In general,
$(a + b)^2 = a^2 + 2ab + b^2$, and the $2ab$ in the middle is the term that
goes missing in $a^2 + b^2$.

## Checking by evaluating

We have two routes to a number. We can evaluate each bracket
at $x = 5$ and multiply the values, or multiply the polynomials
first and evaluate the resulting list.

The cell needs working versions of `evaluate_poly` and
`multiply_poly` in your chosen world. With the unfinished
functions, the first route may try to multiply two `None`
values. Once both functions are ready, what number do you
expect each route to give?

```python exec
id: a-verification-trick-1
a = [3, 2]     # 2x + 3
b = [4, 1]     # x + 4
product = multiply_poly(a, b)

x = 5
left_side = evaluate_poly(a, x) * evaluate_poly(b, x)
right_side = evaluate_poly(product, x)
print("(2*5+3) * (5+4) =", left_side)
print("2*25 + 11*5 + 12 =", right_side)
print("Match:", left_side == right_side)
```

The brackets give $13 \times 9 = 117$. The expanded form gives
$50 + 55 + 12 = 117$. The last line should read `Match: True`.
One match tells us about $x = 5$. As we saw with the missing
$6x$, an incorrect expansion can pass a single test.

An *identity* is an equation that holds for every allowed
value of the variable. Every correct expansion is an identity.
How many exact matches would establish one?

Suppose both polynomials have degree at most 2. If they agree
**exactly** at three different values of $x$, their difference
has three zeros (inputs where the result is 0). A non-zero
polynomial of degree at most 2 can have at most two zeros,
so the difference must be zero everywhere.

More generally, if both degrees are at most $n$, exact
agreement at $n + 1$ distinct inputs is enough.

That argument checks a particular pair of polynomials. A
program could still give a different pair the wrong product.

### Your turn

Can you automate the two routes in `test_multiply(a, b)`?
For each of 0, 1, 2, −1 and 10, print the input and both
results. Return `True` only if every pair agrees.

The table compares return values. To see the five printed
rows too, you can add `print(test_multiply([3, 2], [4, 1]))`
below the function, starting at the left margin.

```python exec
id: your-turn-9
def test_multiply(a, b):
    """Check multiply_poly(a, b) by evaluating both sides at five values of x."""
    # Your code here.
```

```hint
Which two functions does the cell above use? What does it compare?
```

```inputs
test_multiply([3, 2], [4, 1])
test_multiply([1, 1], [1, 1])
test_multiply([-1, 2], [-1, 2])
```

```solution
def evaluate_poly(coeffs, x):
    total = 0
    for i, c in enumerate(coeffs):
        total = total + c * x ** i
    return total


def multiply_poly(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            result[i + j] = result[i + j] + a[i] * b[j]
    return result


def test_multiply(a, b):
    """Check multiply_poly(a, b) by evaluating both sides at five values of x."""
    product = multiply_poly(a, b)
    agree = True
    for x in [0, 1, 2, -1, 10]:
        left = evaluate_poly(a, x) * evaluate_poly(b, x)
        right = evaluate_poly(product, x)
        print(x, left, right)
        if left != right:
            agree = False
    return agree
---
The first two functions are the ones from earlier on the page. Only
`test_multiply` is new. If you break `multiply_poly` on purpose, for
example by writing `result[i]` in place of `result[i + j]`, does
`test_multiply` catch it?
```

## Expanding in your world

<div class="dl-world" data-world="rockets">

At the top of the flight the rocket reverses direction.
The list called `speed` represents **vertical velocity**,
$15 - 9.8t$ metres per second. Positive means upwards and
negative means downwards. Speed is the size of that velocity.

Squaring the velocity loses the sign. Can we still spot the
turning point? Expand $(15 - 9.8t)^2$ and store the coefficient
list in `squared`. You can compare the two forms at 0, 1 and
2 seconds. Which time would you try next?

```python exec
id: expanding-in-your-world-1--rockets
speed = [15, -9.8]    # 15 - 9.8t
```

```hint
$(15 - 9.8t)^2$ is $(15 - 9.8t)(15 - 9.8t)$. Which two products
contribute to the coefficient of $t$?
```

```inputs
squared
```

```solution
squared = [15 * 15, 2 * 15 * -9.8, 9.8 * 9.8]
print(squared)
for t in [0, 1, 2]:
    by_list = squared[0] + squared[1] * t + squared[2] * t ** 2
    print(t, (15 - 9.8 * t) ** 2, by_list)
---
$(15 - 9.8t)^2 = 225 - 294t + 96.04t^2$. The middle term is
$2 \times 15 \times (-9.8) = -294$. Python gives `96.04000000000002` for the last coefficient
when we multiply `9.8 * 9.8`. Rounding can make the two
calculations differ slightly even though the algebra agrees.
At $t = 1$, compare the last few digits in the two results.
Python’s `==` can give `False` here, while the comparison table
accepts small rounding differences.

The square is smallest when the velocity is zero, at
$t = 15/9.8$, about 1.53 s. The peak falls between two of
our original readings. At 1.5 s the opening cell shows
13.5 m, above both the one-second and two-second readings.
```

</div>

<div class="dl-world" data-world="electronics">

The voltage drop across the internal resistance is 2 volts
for each amp of current. The external circuit gets $12 - 2I$ volts. Power
in watts is voltage times current.

How can 1 A and 5 A deliver the same power? Expand
$(12 - 2I) \times I$ and store the result as a coefficient
list named `expanded`. The table compares your list with
`supply`. To investigate the two currents, you could work
out the voltage for each one first.

```python exec
id: expanding-in-your-world-1--electronics
supply = [0, 12, -2]
```

```hint
$I$ on its own is the list `[0, 1]`. What does multiplying by it do to
each power in $12 - 2I$?
```

```inputs
expanded
expanded == supply
```

```solution
expanded = [0, 12, -2]
for current in [1, 3, 6]:
    by_list = expanded[1] * current + expanded[2] * current ** 2
    print(current, (12 - 2 * current) * current, by_list)
---
$(12 - 2I) \times I = 12I - 2I^2$, which is `[0, 12, -2]`, the same as
`supply`. Multiplying by $I$ moves every coefficient up one power, so a
0 appears at the front for the missing constant term.

You could replace 3 with 5 in the loop to compare 1 A and
5 A. At 1 A the circuit gets 10 V. At 5 A only 2 V remain.
Either way the product is 10 W. Where does the extra power
go? The practice page follows the heat inside the supply.
```

</div>

## Subtracting and scaling

Two more operations finish our set. One subtracts two polynomials. The
other is *scaling*, which multiplies every coefficient by the same
number. For example, $2 \times (3x^2 + 5x - 2) = 6x^2 + 10x - 4$, so
`[-2, 5, 3]` scaled by 2 gives `[-4, 10, 6]`.

### Your turn

Python repeats a list when we multiply the list by 2.
How could `scale_poly(coeffs, scalar)` multiply each number
instead and return a new list?

For `subtract_poly(a, b)`, subtracting $b$ is the same as
adding $b$ scaled by $-1$. You can reuse `add_poly` if
you’ve already defined and run the function.

```python exec
id: your-turn-11
def scale_poly(coeffs, scalar):
    """Every coefficient multiplied by scalar, as a new list."""
    # Your code here.


def subtract_poly(a, b):
    """a minus b, as a new coefficient list."""
    # Your code here.
```

```inputs
guess: yes
scale_poly([-2, 5, 3], 2)
subtract_poly([-2, 5, 3], [7, -3, 1])
subtract_poly([3, 2], [3, 2])      # a polynomial minus itself
```

```solution
def add_poly(a, b):
    length = max(len(a), len(b))
    result = []
    for i in range(length):
        left = a[i] if i < len(a) else 0
        right = b[i] if i < len(b) else 0
        result.append(left + right)
    return result


def scale_poly(coeffs, scalar):
    """Every coefficient multiplied by scalar, as a new list."""
    return [scalar * c for c in coeffs]


def subtract_poly(a, b):
    """a minus b, as a new coefficient list."""
    return add_poly(a, scale_poly(b, -1))
---
`add_poly` is the one from earlier on the page. `subtract_poly` is one
line, because adding and scaling already do the work.
```

## Looking back

We chose to store a polynomial as a list, with index $i$ holding the
coefficient of $x^i$. Which of the functions on this page would have
been harder to write if the list had been in the other order, highest
power first? Why?

For a challenge, the rocket’s height formula contains a
second formula hidden in its coefficients. Its *derivative*
gives the vertical velocity at each instant.

The constant drops out. For each exponent $i$ from 1 upwards,
$c x^i$ becomes $i c x^{i-1}$. So $3x^2 + 5x - 2$ becomes
$6x + 5$. Can you write `poly_derivative(coeffs)` and check
whether `[2, 15, -4.9]` gives `[15, -9.8]`? For a constant
alone we can return `[0]`.

For the electronics model, where does the derivative of
$12I - 2I^2$ reach zero? Compare the current you find with
the power readings from the table. We’ll explore the link in
[Derivatives: the rate of change of a curve](tutorial:rates-of-change).

```python challenge
# The derivative of a polynomial: each c * x^i becomes i * c * x^(i - 1).
def poly_derivative(coeffs):
    ...


print(poly_derivative([-2, 5, 3]))    # 6x + 5 is [5, 6]
```

## Where to read more

Khan Academy. *Adding and Subtracting Polynomials.*
<https://www.youtube.com/watch?v=ZGl2ExHwdak>. It shows the same
coefficient-by-coefficient operation this page builds as `add_poly`,
worked by hand.

Khan Academy. *Multiplying Polynomials Example.*
<https://www.youtube.com/watch?v=yJzLYa-_Y1k>. It shows the FOIL method,
which this page turns into a loop inside a loop.

Stand-up Maths (2023). *Beware the Runge Spikes!*
<https://www.youtube.com/watch?v=F_43oTnTXiw>. Draw a polynomial through a
few points and it behaves. Add more points and it can swing wildly between
them. Matt Parker shows why. The video is about seventeen minutes long.
