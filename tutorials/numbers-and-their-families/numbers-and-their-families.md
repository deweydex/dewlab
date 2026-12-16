---
title: "Number types, powers and logarithms"
year: "2026-2027"
version: 2026.09.26.1
covers:
  the-number-domains:
    covers: [MIT-2.1]
  powers-and-their-rules:
    covers: [MIT-1.1]
  logarithms-the-inverse-of-powers:
    covers: [MIT-1.1]
  formulas-as-functions:
    covers: [MIT-1.2, MIT-1.3]
worlds:
  music: Notes, octaves and the frequencies that make them.
  rockets: Rockets, orbits and the planets they travel between.
  fantasy-maps: A made-up kingdom, drawn to scale on a map.
---

# Number types, powers and logarithms

How many ways can we write one tenth? On paper, $0.1$ and
$\frac{1}{10}$ mean exactly the same thing. What happens when we
give Python those two ways of writing it?

In [Probability: simple, compound and conditional](tutorial:what-are-the-chances)
we used `Fraction` to keep a probability exact. In the first line
below, `Fraction` gets two integers, 1 and 10. In the second, it gets
the value Python has already stored for `0.1`.

```python exec
id: opening-1
from fractions import Fraction

print(Fraction(1, 10))
print(Fraction(0.1))
```

```predict
type: choice

What will the second line print?

- 1/10
  - On paper the two expressions have the same value. Does Python
    have that exact value to work with in both lines?
- A fraction, but not 1/10
- An error, because 0.1 is a decimal and not a fraction
  - The first call uses two integers. The second gives `Fraction`
    a single number to convert.
```

The second line prints `3602879701896397/36028797018963968`.
Where did that enormous denominator come from?

Think of $\frac{1}{3}$ in decimal. However many 3s we write after
the point, we’d need another one. One tenth has the same problem in
binary. Python has a fixed amount of space for a number like `0.1`,
called a *float*, so it stores a nearby value. In this case the
denominator is $2^{55}$.

`Fraction` gives us the exact value it received both times. That
distinction between a number and the value a program can store will
matter again when we get to square roots.

## The number domains

What happens when a calculation takes us outside the numbers we
started with? Each of the four families from
[Making decisions with if, elif and else](tutorial:making-decisions)
gives us room to answer a new question.

**N** stands for the *natural numbers*. We count 0, 1, 2, 3 and
so on. Some books start at 1. Here we include 0. Adding two natural
numbers always gives another natural number. What about $3 - 5$?

**Z** stands for the *integers*. With the negative whole numbers
included, $3 - 5 = -2$ has a home. We can subtract any two integers
and stay in this family. The letter Z comes from *Zahlen*, the
German word for numbers.

**Q** stands for the *rational numbers*. Dividing 1 by 4 takes us
outside the integers, but we can write the result as $\frac{1}{4}$
or $0.25$. Any number we can write as $\frac{p}{q}$ belongs here,
where $p$ and $q$ are integers and $q \neq 0$.

**R** stands for the *real numbers*, all the points on the number
line. Some, including $\sqrt{2}$ and $\pi$, can’t be written as a
fraction of two integers. We call these numbers *irrational*.

A family is *closed* under an operation if starting with two numbers
in the family always gives a result in that family. The table asks
whether we stay in the same family after each calculation.

| Family | Addition | Subtraction | Division by a non-zero number |
|---|---|---|---|
| N | always works | not always | not always |
| Z | always works | always works | not always |
| Q | always works | always works | always works |
| R | always works | always works | always works |

Every natural number is an integer. Every integer is rational because
we can put it over 1, as in $7 = \frac{7}{1}$. Every rational number
is real. We can write the whole relationship in one line.

$\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$

The symbol $\subset$ means “is a subset of”, as in
[Sets: building them from sorted lists](tutorial:sets-as-sorted-lists).

![Four rings, one inside the next. Naturals 0, 1, 2, 3 innermost, then
integers with −5 and −1, then rationals with 2/3, 0.25 and −1.5, then reals
with root 2 and pi outermost.](number-domains.svg)

In the picture, each number sits in the ring of the smallest family it
belongs to. To find all the families a number is in, find the number and
read outwards. For example, $-5$ is in the integers ring. So it is an
integer, a rational and a real. It is not a natural number, because it
is outside that ring.

### Your turn

Which families would you list for `7.0`? How about `-2.5`?

Let’s write `classify_number(n)` to return the family names in order,
starting with the smallest family. For example, `-5` belongs to
`["Z", "Q", "R"]`.

We’re classifying the value Python holds. Every finite `float` can be
written as a fraction, even the one we get from `2 ** 0.5`. That
means all the inputs here belong to Q and R. The question is whether
to include Z and N as well.

`int(n)` drops any fractional part. What does it tell us if
`n == int(n)`?

```python exec
id: your-turn-1
def classify_number(n):
    """Return a list of the families n belongs to, from "N", "Z", "Q" and "R"."""
    # Your code here.
```

```hint
What does `int(-2.5)` give, and what does `int(7.0)` give? Which of them
is equal to the number you started with?
```

```hint
after: 3 errors
title: the steps, in words
    IF the number equals its integer version:
        IF the number >= 0:
            RETURN ["N", "Z", "Q", "R"]
        ELSE:
            RETURN ["Z", "Q", "R"]
    ELSE:
        RETURN ["Q", "R"]
```

```inputs
classify_number(7)
classify_number(-3)
classify_number(0)
classify_number(0.5)
classify_number(-2.5)
classify_number(2 ** 0.5)   # the square root of 2, stored as a fraction
```

```solution
def classify_number(n):
    """Return a list of the families n belongs to, from "N", "Z", "Q" and "R"."""
    if n == int(n):
        if n >= 0:
            return ["N", "Z", "Q", "R"]
        return ["Z", "Q", "R"]
    return ["Q", "R"]
---
For `2 ** 0.5` the function returns `["Q", "R"]`. That describes
Python’s approximation. If we were classifying $\sqrt{2}$ itself
on paper, we’d list R alone.
```

## Powers and their rules

In $2^3 = 2 \times 2 \times 2 = 8$, the *base* is 2 and the
*exponent* is 3. A positive integer exponent tells us how many
copies of the base to multiply together.

What could it mean to have zero copies, or half a copy? Let’s start
with the patterns we can see in whole powers. In the table, $a$ is
positive and $m$ and $n$ are positive integers.

| Rule | In words | Example |
|---|---|---|
| $a^m \times a^n = a^{m+n}$ | When you multiply powers of the same base, add the exponents. | $2^2 \times 2^3 = 2^5 = 32$ |
| $a^m \div a^n = a^{m-n}$ | When you divide powers of the same base, subtract the exponents. | $2^5 \div 2^3 = 2^2 = 4$ |
| $(a^m)^n = a^{m \times n}$ | For a power of a power, multiply the exponents. | $(2^2)^3 = 2^6 = 64$ |
| $a^0 = 1$ for any $a \neq 0$ | Any base (except 0) to the power 0 is 1. | $5^0 = 1$ |
| $a^{-n} = \frac{1}{a^n}$ | A negative exponent means one over the positive power (the *reciprocal*). | $2^{-3} = \frac{1}{8}$ |
| $a^{1/n} = \sqrt[n]{a}$ | An exponent of $\frac{1}{n}$ means the $n$th root. | $8^{1/3} = 2$ |

What happens if we divide $a^3$ by itself? We get 1. The division
rule gives the same answer a different name, $a^{3-3} = a^0$.
Following the pattern one step further gives
$a^{-1} = a^0 \div a = \frac{1}{a}$.

For a fractional exponent we can work backwards. If we cube
$8^{1/3}$, we get $(8^{1/3})^3 = 8^1$. Which number has a cube
of 8? It’s 2. That also gives us a way to read $8^{2/3}$.
We take the cube root of 8 and square it, giving $2^2 = 4$.

The next cell uses `a = 3`. The first three lines and the fifth
each compare two expressions. The fourth prints `a ** 0` on its
own. Before running it, which results would you expect to match?
What about the two powers of 8 on the last line?

```python exec
id: powers-and-their-rules-1
a = 3

print("a^2 * a^3 =", a**2 * a**3, "   a^5 =", a**5)
print("a^5 / a^3 =", a**5 / a**3, "   a^2 =", a**2)
print("(a^2)^3   =", (a**2)**3, "   a^6 =", a**6)
print("a^0       =", a**0)
print("a^(-2)    =", a**(-2), "   1/a^2 =", 1/a**2)
print("8^(1/3)   =", 8**(1/3), "   8^(2/3) =", 8**(2/3))
```

All four pairs match. The division gives `9.0` because `/` returns
a float for these inputs. The fourth line gives `1`.

Look at the very last result. Python gives `3.9999999999999996`
for $8^{2/3}$. As with one tenth, Python stores an approximation
for `2 / 3`. The small difference carries through to the answer.

You may see the phrase *laws of indices* on an exam paper. These
are the rules in the table. An *index* here is an exponent. In
Python, an index usually tells us a position in a list or string.

### Powers in Python, and in maths

Python writes a power as `**`. Most calculators, and many books, write
it as `^`. What happens if you use the calculator's sign in Python?

```python exec
id: powers-in-python-1
print(3 ** 2)
print(3 ^ 2)
```

```predict
type: choice

The first line prints 9. What will the second line print?

- 9
  - Some calculators use `^` for powers. In
    [Powers in Python](tutorial:powers-in-python) we use `**`.
- 1
- 6
  - Multiplying 3 by 2 gives 6. Python writes that as `3 * 2`.
- An error
  - Python recognises both symbols. What does each one ask it to do?
```

The second line prints 1, with no error. In Python, `^` is XOR, the
exclusive or from
[Logic: truth tables, XOR and De Morgan's laws](tutorial:logic-and-truth).
For these integers, XOR compares the binary digits in matching
positions. The digits of 3 (`11`) and 2 (`10`) differ only in the
last position. That gives `01`, or 1. With an integer `x`, a slip
like `x^2` can run without warning even when we meant `x ** 2`.

What difference do the brackets make in the next cell?

```python exec
id: powers-in-python-2
print((-3) ** 2)
print(-3 ** 2)
```

```predict
type: number

The first line squares $-3$ and prints 9. What will the second line
print?
```

The second line prints $-9$. Python does the power before the minus
sign, so `-3 ** 2` means $-(3^2)$. Mathematics agrees. On paper, $-3^2$
is $-9$ too. To square the number $-3$, put it in brackets, as the
first line does. The [closer look at powers](tutorial:powers-in-python)
tests both of these.

### Your turn

How could we write `power(base, exponent)` without using `**`?
For this exercise the base is non-zero and the exponent is an
integer. The calls below give us three cases to work with.

- For a positive exponent we can multiply by the base repeatedly.
- For zero the result is 1.
- For a negative exponent we can use the reciprocal of a power
  we already know how to calculate.

```python exec
id: your-turn-3
def power(base, exponent):
    """base to a whole-number exponent, without using **."""
    # Your code here.
```

```hint
What should `power(3, 0)` return? Once that case works, what would
the next multiplication need to do to give us `power(3, 1)`?
```

```hint
after: 3 errors
title: the steps, in words
    IF exponent is 0:
        RETURN 1
    IF exponent is negative:
        RETURN 1 / power(base, -exponent)
    SET result = 1
    REPEAT exponent times:
        MULTIPLY result by base
    RETURN result
```

```inputs
guess: yes
power(2, 10)
power(3, 0)
power(2, -3)
power(-2, 3)
power(10, 1)
```

```solution
def power(base, exponent):
    """base to a whole-number exponent, without using **."""
    if exponent == 0:
        return 1
    if exponent < 0:
        return 1 / power(base, -exponent)
    result = 1
    for _ in range(exponent):
        result = result * base
    return result
---
In the negative case, the function calls itself with a positive
exponent, which it can already do.
```

### Powers in your world

<div class="dl-world" data-world="music">

From one piano key to the next, including the black keys, we go
up one *semitone*. Twelve semitones make an *octave*. If we start
on an A at 440 Hz (440 vibrations per second), the next A up
vibrates twice as fast, at 880 Hz.

On a piano tuned in equal steps, each semitone multiplies the
frequency by the same factor $r$. After twelve steps, $r^{12} = 2$.
Which power of 2 would give us that factor?

In the cell below, `a4` is our starting frequency. We can store the
factor in `r` and check how close `r ** 12` comes to 2. What
frequency would we hear seven semitones above `a4`?

```python exec
id: powers-in-your-world-1--music
a4 = 440
```

```hint
Twelve copies of $r$ multiplied together make 2. The power-of-a-power
rule says $(2^{1/12})^{12} = 2^1$. What does that tell you about $r$?
```

```inputs
r
r ** 12
a4 * r ** 7    # seven semitones up
```

```solution
r = 2 ** (1 / 12)
print(r)
print(r ** 12)
print(a4 * r ** 7)
---
$r = 2^{1/12}$, about 1.0595. `r ** 12` prints `2.000000000000001`,
which is 2 with a rounding error. Seven semitones above 440 Hz is about
659.26 Hz, the note E. Musicians call that gap a fifth.
```

</div>

<div class="dl-world" data-world="rockets">

How long is a year on Mars? Kepler’s rule connects the size of a
planet’s orbit to the time it takes to go round the Sun. We measure
the orbit by half its longest diameter, in *astronomical units*
(AU). For Earth that distance is 1 AU. The rule gives the time in
Earth years.

$$\text{years} = \text{distance}^{3/2}$$

The dictionary `distances` gives us the measurements for Mars,
Jupiter and Saturn. Could we build a second dictionary, `years`,
with the same keys and the length of each planet’s year as the
value? Earth gives us a way to check the formula.

```python exec
id: powers-in-your-world-1--rockets
distances = {"Mars": 1.524, "Jupiter": 5.203, "Saturn": 9.537}
```

```hint
Which part of `2 ** 3 / 2` does Python work out first? What
changes if we write `2 ** (3 / 2)`?
```

```inputs
years["Mars"]
years["Jupiter"]
years["Saturn"]
1 ** 1.5       # the Earth
```

```solution
years = {}
for planet, distance in distances.items():
    years[planet] = distance ** (3 / 2)
print(years)
---
Mars takes about 1.88 years, Jupiter about 11.87 and Saturn about
29.45. NASA's measured values are 1.88, 11.86 and 29.46, so the rule
is very close. For the Earth, $1^{3/2} = 1$: one year, as it must be.
```

</div>

<div class="dl-world" data-world="fantasy-maps">

The kingdom's map is cut into square tiles. At zoom 0, the whole
kingdom is one tile. Each zoom level cuts every tile into four, two
across and two down. So at zoom $z$ there are $2^z$ tiles across and
$2^z$ tiles down, which is $(2^z)^2$ tiles in all.

At zoom 6, how many tiles fit across one row (`across`) and how
many cover the map (`total`)? We can count the rows and columns,
or follow what happens to one tile as we zoom in. Why should
`total` agree with `4 ** zoom`?

```python exec
id: powers-in-your-world-1--fantasy-maps
zoom = 6
```

```hint
A square map has as many rows as tiles in each row. If `across`
counts one row, how could we count all the tiles?
```

```inputs
across
total
total == 4 ** zoom
```

```solution
across = 2 ** zoom
total = across ** 2
print(across, total, 4 ** zoom)
---
At zoom 6 there are 64 tiles across and 4096 in all, and `4 ** zoom` is
4096 too. The rule says $(2^z)^2 = 2^{2z}$, and $2^{2z} = (2^2)^z = 4^z$.
Each zoom level multiplies the number of tiles by 4.
```

</div>

## Logarithms: the inverse of powers

We know $2^{10} = 1024$. Suppose we knew the 2 and the 1024,
but the exponent was missing. A *logarithm* answers that question.
What power of $a$ gives $x$?

$$\text{If } a^n = x, \text{ then } \log_a(x) = n.$$

We read $\log_2(1024) = 10$ as “log base 2 of 1024 is 10”.
For real logarithms, $x$ and the base $a$ must both be positive.
The base can’t be 1. Every power of 1 would give us the same
answer, so we couldn’t work backwards to a unique exponent.

In [Searching a list: linear and binary search](tutorial:finding-things)
each step roughly halved the number of items left to search.
How many times could we halve a million before we got down to
one item?

The next cell uses `math.log2` for base 2 and `math.log10` for
base 10. The first two results are exact whole numbers. What
would you expect for the third?

```python exec
id: logarithms-the-inverse-of-powers-1
import math

print("log2(1024) =", math.log2(1024))
print("log10(1000) =", math.log10(1000))
print("log2(1000000) =", round(math.log2(1000000), 2), "(binary search steps for 1M items)")
```

The first two print 10.0 and 3.0, because $2^{10} = 1024$ and
$10^3 = 1000$. The third prints 19.93. So binary search on a million
items needs about 20 steps.

### The rules for logarithms

A logarithm is an exponent, so the rules for exponents become rules for
logarithms. Multiplying powers adds their exponents, so

$$\log(ab) = \log a + \log b$$

Raising to a power multiplies the exponent, so

$$\log(x^n) = n \log x$$

For example, $\log(x^3) = \log x + \log x + \log x$. The
three copies of $x$ in the product give us three copies of
$\log x$ in the sum.

Both rules use positive inputs and the same base throughout.
The next cell checks them in base 10.

```python exec
id: the-rules-for-logarithms-1
print(math.log10(20 * 50), math.log10(20) + math.log10(50))
print(math.log10(1000 ** 5), 5 * math.log10(1000))
```

The first line prints `3.0` twice and the second prints `15.0` twice.

What if the exponent is the part we need to find? To solve
$2^n = 1000$, we can take base-10 logarithms on both sides.
The second rule gives $n \log 2 = \log 1000$. Dividing by
$\log 2$ leaves $n$ on its own.

$$n = \frac{\log 1000}{\log 2} = \frac{3}{\log 2} \approx 9.97$$

That fits with what we know. Starting from 1, nine doublings
give 512 and ten take us just past 1000.

### Your turn

How many times can we divide 100 by 3 before the result would
drop below 1? We can check our count using powers. Since
$3^4 = 81$ and $3^5 = 243$, the exponent we need to reach 100
lies between 4 and 5.

Let’s write `log_base(x, base)` to count only the divisions that
leave at least 1. This gives us the logarithm rounded down, so
`log_base(100, 3)` should return `4`.

For this loop, we’ll start with a finite `x` of at least 1 and
use integer bases of 2 or more. A base of $0.5$ works for a
logarithm, but dividing by it would double `x`. With a base of
1, `x` would stay the same. In either case the loop could run
forever, so let’s consider those two on paper only.

```python exec
id: your-turn-5
def log_base(x, base):
    """The whole-number part of the logarithm of x, for x >= 1."""
    # Your code here.
```

```hint
If `x` equals the base, one more division leaves exactly 1.
What comparison would include that last step?
```

```inputs
guess: yes
log_base(1024, 2)
log_base(1000, 10)
log_base(100, 3)     # 3^4 = 81 and 3^5 = 243
log_base(1, 5)
```

```solution
def log_base(x, base):
    """The whole-number part of the logarithm of x, for x >= 1."""
    count = 0
    while x >= base:
        x = x / base
        count = count + 1
    return count
---
For `log_base(100, 3)` the fourth division leaves $100/81$.
A fifth would leave $100/243$, below 1. For `log_base(1, 5)`
there’s no division to count. That agrees with $5^0 = 1$.
```

### Logarithms in your world

<div class="dl-world" data-world="music">

Each semitone multiplies the frequency by $2^{1/12}$. After
$n$ semitones the factor is $2^{n/12}$. We can reverse that
calculation to find the interval between two notes.

$$n = 12 \log_2\left(\frac{\text{higher}}{\text{lower}}\right)$$

How far above the orchestra’s A at 440 Hz is a 1000 Hz whistle?
Let’s express that gap in `semitones`. For a wider interval,
how many `octaves` span the range from 20 Hz to 20,000 Hz?

```python exec
id: logarithms-in-your-world-1--music
import math

a4 = 440
whistle = 1000
```

```hint
An octave doubles the frequency. So the number of octaves between two
frequencies is the power of 2 that turns one into the other. Which
logarithm is that?
```

```inputs
semitones
octaves
```

```solution
semitones = 12 * math.log2(whistle / a4)
octaves = math.log2(20000 / 20)
print(semitones, octaves)
---
The whistle is about 14.2 semitones above the A. That is between two
piano keys, a little above the B an octave and a tone up. Human hearing
covers $\log_2 1000 \approx 9.97$, so about ten octaves. A piano's 88
keys cover a little over seven.
```

</div>

<div class="dl-world" data-world="rockets">

Imagine marking distances from Earth on a scale where each step
takes us ten times as far. The Moon is about 384,400 km away.
For Mars and Neptune we’ll use approximate closest distances
of 54,600,000 km and 4,305,000,000 km.

How many steps separate the Moon’s mark from Mars’s (`mars_steps`)
and Mars’s from Neptune’s (`neptune_steps`)? The marks can fall
between whole steps.

```python exec
id: logarithms-in-your-world-1--rockets
import math

moon = 384_400
mars = 54_600_000
neptune = 4_305_000_000
```

```hint
A distance 100 times as large is two steps away because $10^2 = 100$.
Which two distances would you divide to find the factor for the
first gap?
```

```inputs
mars_steps
neptune_steps
```

```solution
mars_steps = math.log10(mars / moon)
neptune_steps = math.log10(neptune / mars)
print(mars_steps, neptune_steps)
---
Mars is about 142 times as far away as the Moon, a gap of 2.15
steps. Neptune is about 79 times as far away as Mars, another
1.90 steps. Together that’s about 4.05 steps. What would the
fourth step alone mean in kilometres if we started at the Moon?
```

</div>

<div class="dl-world" data-world="fantasy-maps">

The map of the kingdom can zoom. At zoom 0, the whole kingdom, 1,024 km
across, fits in one square 256 pixels wide. Each zoom level doubles the
number of pixels across, so at zoom $z$ one pixel covers

$$\frac{1\,024\,000}{256 \times 2^z} = \frac{4000}{2^z} \text{ metres}$$

To pick out individual houses, the map maker wants each pixel
to cover at most 1 metre across. What value of $z$ gives exactly
1 metre per pixel? Let’s call that value `exact`.

The map only offers whole zoom levels. Which is the first level
(`zoom`) that meets the requirement? What would happen if we
chose the level just below it?

```python exec
id: logarithms-in-your-world-1--fantasy-maps
import math

metres_across = 1_024_000
pixels_at_zoom_0 = 256
```

```hint
At the boundary, $2^z = 4000$. Which logarithm gives us $z$?
Python’s `math.ceil` returns the smallest integer greater than
or equal to its input.
```

```inputs
exact
zoom
metres_across / (pixels_at_zoom_0 * 2 ** zoom)    # metres per pixel at that zoom
```

```solution
exact = math.log2(metres_across / pixels_at_zoom_0)
zoom = math.ceil(exact)
print(exact, zoom)
---
$\log_2 4000 \approx 11.97$. At zoom 11 a pixel still covers
about 1.95 m. Zoom 12 brings that down to about 0.98 m. We round
up because the pixel must cover at most 1 m. We’d make the same
choice if the boundary were 11.1.
```

</div>

## Formulas as functions

A formula for area, perimeter or volume is a function. It takes
measurements as input and returns a value. For example, the area of a
circle takes a radius $r$ and returns $\pi r^2$. For $r = 5$ that is
$\pi \times 25$, about 78.54.

| Shape | Formulas |
|---|---|
| Rectangle, length $l$ and width $w$ | area $lw$, perimeter $2(l + w)$ |
| Triangle, base $b$ and height $h$ | area $\frac{1}{2}bh$ |
| Circle, radius $r$ | area $\pi r^2$, circumference $2\pi r$ |
| Cylinder, radius $r$ and height $h$ | volume $\pi r^2 h$, surface area $2\pi r^2 + 2\pi r h$ |
| Cone, radius $r$ and height $h$ | volume $\frac{1}{3}\pi r^2 h$ |
| Sphere, radius $r$ | volume $\frac{4}{3}\pi r^3$, surface area $4\pi r^2$ |

A square is a rectangle with $l = w$. A cube with side $s$ has volume
$s^3$ and surface area $6s^2$.

### Your turn

Let’s turn three formulas into Python functions, with a short
docstring describing what each returns.

- `circle_area(radius)`
- `cylinder_volume(radius, height)`
- `sphere_volume(radius)`

Where in the formula for a cylinder can you see the area of its base?

```python exec
id: your-turn-7
import math

# Your three functions
```

```hint
What does `math.pi * 5 ** 2` give? Is it about 78.54?
```

```inputs
guess: yes
circle_area(5)
cylinder_volume(2, 10)
sphere_volume(3)
circle_area(0)
```

```solution
def circle_area(radius):
    """The area of a circle with this radius."""
    return math.pi * radius ** 2


def cylinder_volume(radius, height):
    """The volume of a cylinder: a circle, with depth."""
    return circle_area(radius) * height


def sphere_volume(radius):
    """The volume of a sphere with this radius."""
    return 4 / 3 * math.pi * radius ** 3
---
We could write $\pi r^2 h$ directly. Calling `circle_area(radius)`
makes the two measurements in the calculation visible. We multiply
the area of the base by the height.
```

### What doubling does

The formulas can answer a question about scaling. If you
double the radius, what happens to the area and the volume? The cell
finds both, for a radius of 1, 2 and 4.

```python exec
id: what-doubling-does-1
import math

for radius in [1, 2, 4]:
    area = math.pi * radius ** 2
    volume = 4 / 3 * math.pi * radius ** 3
    print(radius, round(area, 2), round(volume, 2))
```

```predict
type: choice

The radius doubles from 1 to 2. What happens to the sphere's volume?

- It doubles
  - This option scales the volume by the same factor as the radius.
- It becomes four times as big
  - An area grows four times, and this option treats a volume as an
    area with some depth.
- It becomes eight times as big
```

The area goes from 3.14 to 12.57, four times as big. The volume goes
from 4.19 to 33.51, eight times as big. Double again, and the same
thing happens: four times the area, eight times the volume.

The reason is the power in each formula. An area has $r^2$ in it, and
$(2r)^2 = 4r^2$. A volume has $r^3$, and $(2r)^3 = 8r^3$. So when every
length is multiplied by $k$, every area is multiplied by $k^2$ and
every volume by $k^3$.

<div class="dl-world" data-world="music">

A snare drum is 36 cm across and a bass drum is 56 cm across.
Would the bass drum need twice as much material for its skin?

We can compare the two circular areas by dividing the larger by
the smaller. Let’s call the result `ratio`. How could we get
the same answer from the diameters alone?

```python exec
id: what-doubling-does-2--music
snare = 36
bass = 56
```

```inputs
ratio
(bass / snare) ** 2
```

```solution
ratio = (math.pi * (bass / 2) ** 2) / (math.pi * (snare / 2) ** 2)
print(ratio)
print((bass / snare) ** 2)
---
Both give about 2.42. The bass drum is $\frac{56}{36}$ times as wide,
and $\left(\frac{56}{36}\right)^2 \approx 2.42$. The $\pi$ and the halving cancel when you divide
one area by the other, so only the ratio of the widths matters.
```

</div>

<div class="dl-world" data-world="rockets">

A rocket’s cylindrical fuel tank has a radius of 1.8 m and a
height of 30 m. Would doubling its radius or doubling its height
give us more room for fuel?

We can compare four volumes in cubic metres. Let `original` be
the existing tank’s volume, `wider` the volume with twice the
radius, `taller` the volume with twice the height, and `bigger`
the volume with both changes. How many times the original volume
does each new tank hold?

```python exec
id: what-doubling-does-2--rockets
radius = 1.8
height = 30
```

```inputs
original
wider / original
taller / original
bigger / original
```

```solution
original = math.pi * radius ** 2 * height
wider = math.pi * (2 * radius) ** 2 * height
taller = math.pi * radius ** 2 * (2 * height)
bigger = math.pi * (2 * radius) ** 2 * (2 * height)
print(original, wider / original, taller / original, bigger / original)
---
The original tank holds about 305 m³. Twice the radius holds 4 times
as much, because the radius is squared. Twice the height holds only
twice as much. Twice as big in every direction holds 8 times as much.
```

</div>

<div class="dl-world" data-world="fantasy-maps">

For a wall map, we’re doubling every length. The Lake of Mists
is a circle of radius 3 cm on the original map. The Black
Mountain is a solid clay cone in a model beside it.

How many times as much ink will it take to colour in the lake
at the same thickness? How many times as much clay will it take
to make the larger mountain? Let’s call the two factors `ink`
and `clay`. Would you expect them to match?

```python exec
id: what-doubling-does-2--fantasy-maps
lake_radius = 3
```

```inputs
ink
clay
```

```solution
ink = (math.pi * (2 * lake_radius) ** 2) / (math.pi * lake_radius ** 2)
clay = 2 ** 3
print(ink, clay)
---
The lake needs 4 times the ink, because an area grows with the square
of the scale. The mountain needs 8 times the clay. A cone's volume,
$\frac{1}{3}\pi r^2 h$, has three lengths multiplied together, and
each one doubles.
```

</div>

## Looking back

We used the same fact in two directions. $2^{10} = 1024$ tells
us where ten doublings take us from 1. $\log_2 1024 = 10$ tells
us how many doublings it took to get there. In your world, when
did you know the result and need to work out the number of steps?

The number explorer below prints the square and cube of a number.
How could it tell us whether the number itself is a perfect square
or cube? You might also bring in `classify_number`. What would
you like to know about a number that the program can’t yet tell us?

```python challenge
# A number explorer: what can you find out about a number?
import math


def explore_number(n):
    print("Number:", n)
    if n > 0:
        print("log2:", round(math.log2(n), 4))
    print("squared:", n ** 2, " cubed:", n ** 3)


explore_number(49)
explore_number(-3.5)
```

## Where to read more

3Blue1Brown (2020). *Logarithm Fundamentals* (Lockdown live math, episode 6).
<https://www.youtube.com/watch?v=cEvgcoyZvB4>. A visual explanation
of how to recover a missing exponent.

3Blue1Brown (2016). *Triangle of Power.*
<https://www.youtube.com/watch?v=sULa9Lc4pck>. Powers, roots and
logarithms are three questions about the same three numbers. This short
video draws all three with one triangle. The video is about eight minutes
long.

Veritasium (2021). *The Discovery That Transformed Pi*.
<https://www.youtube.com/watch?v=gMlf1ELvRzc>. How can we define
a number exactly when we can’t write out all its digits?

Stewart, I. (2008). *Taming the Infinite: The Story of Mathematics.* Quercus.
Chapters 2 and 3 describe how the number families were built one at a time, each to
solve a problem the previous one could not.

Python Software Foundation. *Floating Point Arithmetic: Issues and Limitations.*
<https://docs.python.org/3/tutorial/floatingpoint.html>. The same
idea that explains `Fraction(0.1)` also explains why Python gives
`False` for `0.1 + 0.2 == 0.3`.

Khan Academy. *Exponents, radicals, and scientific notation.*
<https://www.khanacademy.org/math/algebra/x2f8bb11595b61c86:rational-exponents-radicals>.
It gives practice on the rules for powers, if the ones here went too
quickly.

The planets' distances are JPL's mean values, from
[Approximate Positions of the Planets](https://ssd.jpl.nasa.gov/planets/approx_pos.html).
Their measured years are from NASA's
[planetary fact sheets](https://nssdc.gsfc.nasa.gov/planetary/factsheet/).
