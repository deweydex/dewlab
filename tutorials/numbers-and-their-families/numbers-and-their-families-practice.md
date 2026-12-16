---
title: "Number types, powers and logarithms — Practice"
practice_for: numbers-and-their-families
year: "2026-2027"
version: 2026.12.16.1
worlds:
  music: Notes, octaves and the frequencies that make them.
  rockets: Rockets, orbits and the planets they travel between.
  fantasy-maps: A made-up kingdom, drawn to scale on a map.
---

# Number types, powers and logarithms — Practice

Sometimes a calculation is quicker on paper. Sometimes a few lines
of Python help us see a pattern. You can use either approach here
and open **answer** under each problem to compare methods.

Some of these problems are adapted from an earlier set of worksheets on
fractions and exponents.

## Fractions

```python exec
id: fractions-1
from fractions import Fraction

print(Fraction(3, 4) + Fraction(5, 6))
print(Fraction(7, 8) - Fraction(2, 3))
print(Fraction(4, 5) / Fraction(2, 15))
```

**1.** What is the exact value of each expression? The cell above
checks three of the four. Which calculation is missing, and how
would you add it?

- (a) $\frac{3}{4} + \frac{5}{6}$
- (b) $\frac{7}{8} - \frac{2}{3}$
- (c) $\frac{5}{9} \times \frac{3}{10}$
- (d) $\frac{4}{5} \div \frac{2}{15}$

<details class="dl-answer"><summary>answer</summary>

(a) $\frac{19}{12}$. (b) $\frac{5}{24}$. (c) $\frac{1}{6}$. (d) 6.

Dividing by a fraction is the same as multiplying by its
reciprocal. In (d) the factors cancel to leave a whole number.
$\frac{4}{5} \times \frac{15}{2} = \frac{60}{10} = 6$.

</details>

**2.** What common denominator would you choose for
$\frac{2}{3} + \frac{1}{4} - \frac{1}{6}$? What total do you get?

<details class="dl-answer"><summary>answer</summary>

It is $\frac{3}{4}$.

With all three fractions in twelfths, we get
$\frac{8}{12} + \frac{3}{12} - \frac{2}{12} = \frac{9}{12} = \frac{3}{4}$.

</details>

**3.** How much of $\frac{5!}{4!}$ and $\frac{7!}{5! \cdot 2!}$
can you cancel before doing any multiplication?

<details class="dl-answer"><summary>answer</summary>

They are 5 and 21.

You do not need to calculate the factorials in full. In $\frac{5!}{4!}$,
everything below 5 cancels, and 5 is left. The second one cancels to
$\frac{7 \times 6}{2} = 21$. It is also the number of ways to choose 2
things from 7, which you met in
[Counting: factorials, permutations and combinations](tutorial:counting-carefully).

</details>

**4.** How far short of 2 is
$1 + \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{16}$?
What happens to the gap with each new term?

<details class="dl-answer"><summary>answer</summary>

The total is $\frac{31}{16}$, just $\frac{1}{16}$ short of 2.
The next term fills half that gap, leaving $\frac{1}{32}$.

After $n$ terms the gap is $\frac{1}{2^{n-1}}$. We can make it as
small as we like by adding more terms. Every finite sum still
leaves a gap. The *limit* of these sums is 2. We’ll return to
this idea in
[Limits: getting closer without arriving](tutorial:approaching-a-limit).

</details>

**5.** What do you get as you add these fractions one at a time?

$$\frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \frac{1}{4 \cdot 5}$$

What would you expect if we included the next term?

<details class="dl-answer"><summary>answer</summary>

The running totals are $\frac12$, $\frac23$, $\frac34$ and
$\frac45$. The next term takes us to $\frac56$. To see why,
we can split each fraction into a difference,
$\frac{1}{n(n+1)} = \frac{1}{n} - \frac{1}{n+1}$.
For the first four terms that gives us

$$\left(1 - \tfrac12\right) + \left(\tfrac12 - \tfrac13\right) + \left(\tfrac13 - \tfrac14\right) + \left(\tfrac14 - \tfrac15\right)$$

Everything cancels except the first and last numbers, which leaves
$1 - \frac{1}{5}$. A sum that collapses like this is called a
telescoping sum. If the sum keeps going forever, the total is exactly 1.

</details>

## Number domains

**6.** Which of the four families does each number belong to?
We’re working with the numbers themselves here, including the
exact values of $\sqrt{2}$ and $\pi$.

`7`, `-3`, `0`, `2/3`, `√2`, `-1.5`, `π`

<details class="dl-answer"><summary>answer</summary>

- 7: all four.
- −3: integer, rational, real.
- 0: natural (with the convention this course uses), integer, rational,
  real.
- 2/3 and −1.5: rational and real.
- √2 and π: real only.

The families sit one inside the next. Every natural number is an
integer, every integer is rational, and every rational number is real.
So once you name the smallest family a number belongs to, you know all
the others.

</details>

**7.** Could any fraction equal $\sqrt{2}$ exactly? One way into
a proof is to suppose we’ve found such a fraction and cancelled
every common factor. What would squaring both sides tell us about
the numerator and denominator?

<details class="dl-answer"><summary>answer</summary>

Suppose that √2 is rational. Then we can write it as $\frac{a}{b}$ in
lowest terms, where $a$ and $b$ are integers.

1. When we square both sides, we get $2 = \frac{a^2}{b^2}$, so $a^2 = 2b^2$.
2. So $a^2$ is even. That means $a$ is even too, because an odd number
   squared is odd.
3. Since $a$ is even, we can write it as $2k$. Substituting gives
   $4k^2 = 2b^2$, or $b^2 = 2k^2$. The same reasoning tells us
   that $b$ is even too.

We started with a fraction in lowest terms, yet we can still
divide top and bottom by 2. That contradiction rules out the
assumption we started with. No fraction of two integers can
equal $\sqrt{2}$.

</details>

**8.** Is 0.999… equal to 1?

<details class="dl-answer"><summary>answer</summary>

Yes. Each finite decimal, such as $0.9$ or $0.99$, leaves a gap.
After $n$ nines the gap is $10^{-n}$. As $n$ grows, that gap
tends to zero. The dots in $0.999\ldots$ stand for the full
infinite decimal, whose value is exactly 1.

There’s another way to see it. Starting with
$\frac{1}{3} = 0.333\ldots$ and multiplying both sides by 3
gives $1 = 0.999\ldots$.

</details>

**9.** The tutorial showed that Python stores `0.1` as a fraction with
$2^{55}$ on the bottom. The cell asks for five decimals as fractions.

```python exec
id: stored-exactly
from fractions import Fraction

for value in [0.5, 0.1, 0.25, 0.2, 0.75]:
    print(value, Fraction(value))
```

```predict
type: choice

Which of the five values will Python store exactly?

- All five
  - Each one is a short decimal, so each should be easy to store.
- 0.5, 0.25 and 0.75
- Only 0.5
  - One half is the simplest fraction there is.
- None of them
  - If 0.1 is not stored exactly, perhaps no decimal is.
```

<details class="dl-answer"><summary>answer</summary>

0.5, 0.25 and 0.75 come out as $\frac{1}{2}$, $\frac{1}{4}$ and
$\frac{3}{4}$. 0.1 and 0.2 do not.

In lowest terms, the denominators of the first three fractions
are powers of 2. Their binary expansions end. For instance,
$\frac{1}{4}$ is `0.01` in binary. The denominators of
$\frac{1}{10}$ and $\frac{1}{5}$ both have a factor of 5, so
their binary expansions repeat.

</details>

## Powers

```python exec
id: powers-1
a = 3
print(a**2 * a**3, a**5)
print((a**2)**3, a**6)
print(a**0, a**-2, 1 / a**2)
```

**10.** How far can you simplify each expression using the rules
for powers before working out its value?

- (a) $2^3 \times 2^4$
- (b) $(5^2)^3$
- (c) $\frac{7^8}{7^5}$
- (d) $3^{-2}$
- (e) $(2^3)^0$

<details class="dl-answer"><summary>answer</summary>

(a) $2^7 = 128$. (b) $5^6 = 15625$. (c) $7^3 = 343$. (d) $\frac{1}{9}$. (e) 1.

| When you… | you… |
|---|---|
| multiply powers of the same base | add the exponents |
| take a power of a power | multiply the exponents |
| divide powers of the same base | subtract the exponents |

</details>

**11.** How would you simplify $\dfrac{(a^3 b^2)^2}{a^2 b}$
when $a$ and $b$ are both non-zero?

<details class="dl-answer"><summary>answer</summary>

$a^4 b^3$.

Squaring the numerator gives $(a^3 b^2)^2 = a^6 b^4$. Dividing
one base at a time leaves $a^{6-2} = a^4$ and $b^{4-1} = b^3$.

We can check with numbers. For $a = 2$ and $b = 3$, the top is
$(8 \times 9)^2 = 5184$ and the bottom is $4 \times 3 = 12$, so the
fraction is 432. And $2^4 \times 3^3 = 16 \times 27 = 432$.

</details>

**12.** Which roots would help you work out $16^{1/2}$,
$27^{1/3}$, $8^{2/3}$ and $16^{-1/2}$?

<details class="dl-answer"><summary>answer</summary>

They are 4, 3, 4 and $\frac{1}{4}$.

In $8^{2/3}$, the 3 tells us to take a cube root and the 2 tells
us to square it. We get $2^2 = 4$. What if we square first?
The cube root of 64 also gives 4. In $16^{-1/2}$ the minus sign
asks for the reciprocal, so we get $1/\sqrt{16} = 1/4$.

</details>

**13.** Here is a power of a power, with no brackets.

```python exec
id: power-of-a-power
print(2 ** 3 ** 2)
```

```predict
type: number

What will it print?
```

<details class="dl-answer"><summary>answer</summary>

It prints 512.

Python reads a chain of powers from the right, so `2 ** 3 ** 2` means
$2^{(3^2)} = 2^9 = 512$. If it worked from the left, it would be
$(2^3)^2 = 2^6 = 64$. Mathematics reads a tower of powers the same way
as Python: $2^{3^2}$ is $2^9$. When you mean $(2^3)^2$, write the
brackets.

</details>

**14.** Here is the `power` function from the tutorial. What happens
when you ask it for `power(2, 0.5)`? Why?

```python exec
id: power-with-a-fraction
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


print(power(2, 0.5))
```

<details class="dl-answer"><summary>answer</summary>

It stops with `TypeError: 'float' object cannot be interpreted as an
integer`.

The call `range(exponent)` needs an integer. A loop can run
twice or three times, but it can’t run half an iteration.
The exponent $\frac12$ asks a different question. Which positive
number, squared, gives 2? Python’s `2 ** 0.5` gives an approximation
to that square root.

</details>

**15.** How many multiplications does that function do for
`power(2, 1000)`? Can it be done with fewer?

<details class="dl-answer"><summary>answer</summary>

The original loop does 1,000 multiplications. The version below
does 16 for this example. It works for non-negative integer
exponents.

We can get $a^{1000}$ by squaring $a^{500}$. In turn, $a^{500}$
is the square of $a^{250}$. At each step we only need to work
out the smaller power once. For an odd exponent there’s one
factor left over, as in $a^5 = (a^2)^2 \times a$.

```python
def fast_power(base, exponent):
    if exponent == 0:
        return 1
    half = fast_power(base, exponent // 2)
    if exponent % 2 == 0:
        return half * half
    return half * half * base
```

Each call halves the exponent, dropping any remainder. For 1000
there are ten squarings on the way back and six extra multiplications
by `base`. Where else have we seen halving cut down the work?

</details>

## Logarithms

**16.** What exponent would give the number inside each logarithm?

- (a) $\log_2 8$
- (b) $\log_{10} 1000$
- (c) $\log_2 1024$
- (d) $\log_5 1$
- (e) $\log_3 \frac{1}{9}$

<details class="dl-answer"><summary>answer</summary>

They are 3, 3, 10, 0 and −2.

For (d), $5^0 = 1$. For (e), $3^{-2} = \frac{1}{9}$. With a
base greater than 1, an input between 0 and 1 gives a negative
logarithm. What changes if the base itself is $\frac13$?

</details>

**17.** For positive $a$ and $b$, why does
$\log(ab) = \log a + \log b$ when all three logs use the same base?

<details class="dl-answer"><summary>answer</summary>

Suppose we’re using base 10. We can write $a = 10^x$ and
$b = 10^y$. Multiplying gives $ab = 10^{x+y}$. The logarithm
asks for the exponent, which is $x + y$. The same reasoning
works for any valid base.

This is how a slide rule turns multiplication into addition.
Sliding one scale along another adds two distances marked out
using logarithms.

</details>

**18.** The function below was written for `x` of at least 1.
What will it return for `log_base(0.25, 2)`? How does that compare
with the exponent in $2^{-2} = 0.25$?

Let’s extend it to positive values below 1. We still want the
logarithm rounded **down**. For example, $\log_2(0.3)$ is about
$-1.74$. Which integer lies just below it on the number line?

For these tests, we’ll keep the base at 2 and use positive, finite
inputs. Starting at zero, no number of doublings could get us to 1.

```python exec
id: log-below-one
def log_base(x, base):
    """The whole-number part of the logarithm of x, for x >= 1."""
    count = 0
    while x >= base:
        x = x / base
        count = count + 1
    return count


print(log_base(0.25, 2))
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. How many times would you need to double 0.25 to reach 1?
2. Which way should `count` move each time you double `x`?
3. Starting from 0.3, the first doubling gives 0.6. Does the next
   one land exactly on 1, or take you past it?

</details>

<details class="dl-answer"><summary>answer</summary>

The original function returns 0. Since $0.25 < 2$, the loop never
runs. We need $-2$.

For an input below 1, we can multiply by the base until we reach
or pass 1. Each multiplication takes one off the count. Here’s
how that fits alongside the original loop for bases of 2 or more.

```python
def log_base(x, base):
    """The whole number at or just below the logarithm of x, for x > 0."""
    count = 0
    while x < 1:
        x = x * base
        count = count - 1
    while x >= base:
        x = x / base
        count = count + 1
    return count
```

Starting from 0.25 we go through 0.5 to 1. Starting from 0.3 we
go through 0.6 to 1.2. Both take two doublings, so the count is
$-2$ in each case.

For $-1.74$, dropping the decimal part would give $-1$. Rounding
down takes us towards the smaller number, $-2$.

</details>

**19.** On a sound power scale, a rise of 10 decibels (dB)
means ten times the power. How many times as much power does
60 dB represent as 30 dB on the same scale?

<details class="dl-answer"><summary>answer</summary>

The difference of 30 dB gives us three steps of 10 dB.
Each step multiplies the power by ten, so the ratio is
$10 \times 10 \times 10 = 1000$. This comparison tells us
about power. How loud a sound seems is a different question.

</details>

## Your world

**20.** A problem from the world you chose.

<div class="dl-world" data-world="music">

In a *pure fifth* the higher frequency is $\frac32$ times the
lower one. On a piano with twelve equal steps in an octave,
a fifth spans seven semitones, giving a ratio of $2^{7/12}$.

How far apart are these two versions of a fifth? Musicians
measure small intervals in *cents*. One semitone is 100 cents,
so a frequency ratio $r$ spans $1200 \log_2 r$ cents. Which
ratio would compare the two fifths?

```python exec
id: your-world--music
import math

pure = 3 / 2
piano = 2 ** (7 / 12)
```

<details class="dl-answer"><summary>answer</summary>

The piano’s ratio is about 1.4983, slightly below 1.5. Using
the unrounded values, the gap is
$1200 \log_2 (1.5 / 2^{7/12}) \approx 1.96$ cents, about a
fiftieth of a semitone.

```python
print(piano, 1200 * math.log2(pure / piano))
```

Twelve pure fifths would overshoot seven octaves, so a piano cannot
have every fifth pure and every octave pure at once. Tuning every
semitone to $2^{1/12}$ shares the small error out equally. It is called
*equal temperament*.

</details>

</div>

<div class="dl-world" data-world="rockets">

Kepler's rule says years $= \text{distance}^{3/2}$. A mission planner
knows that Uranus takes about 84 years to go round the Sun, and Neptune
about 165. How far from the Sun is each, in AU? Which power undoes a
power of $\frac{3}{2}$?

```python exec
id: your-world--rockets
years = {"Uranus": 84, "Neptune": 165}
```

<details class="dl-answer"><summary>answer</summary>

The exponents multiply when we raise a power to a power. Since
$\frac32 \times \frac23 = 1$, we can undo the first power with
the second. That gives $\text{distance} = \text{years}^{2/3}$.

```python
for planet, time in years.items():
    print(planet, time ** (2 / 3))
```

Uranus is about 19.18 AU from the Sun and Neptune about 30.08 AU. The
measured mean distances are about 19.19 and 30.07 AU.

</details>

</div>

<div class="dl-world" data-world="fantasy-maps">

The kingdom's map is drawn at a scale of 1 : 50,000, so 1 cm on the map
is 50,000 cm on the ground. The King's Road is 7.2 cm long on the map.
How long is it in kilometres? A field is 4 cm² on the map. How many
km² is it?

```python exec
id: your-world--fantasy-maps
scale = 50_000
```

<details class="dl-answer"><summary>answer</summary>

The road is 3.6 km, and the field is 1 km².

On the ground, 1 cm on the map represents 0.5 km. The road is
$7.2 \times 0.5 = 3.6$ km long. A square centimetre on the map
represents a square 0.5 km on each side, so the field covers
$4 \times 0.5^2 = 1$ km².

```python
print(7.2 * scale / 100 / 1000, 4 * scale ** 2 / 100_000 ** 2)
```

</details>

</div>

## Formulas as functions

**21.** The tutorial wrote `circle_area`, `cylinder_volume` and
`sphere_volume`. Can you write `cone_volume(radius, height)` and
`sphere_surface_area(radius)`? A cone fits exactly inside a cylinder of
the same radius and height. What fraction of the cylinder does it fill?

<details class="dl-answer"><summary>answer</summary>

Only the cone calculation needs a height.

```python
import math


def cone_volume(radius, height):
    """The volume of a cone: a third of the cylinder around it."""
    return math.pi * radius ** 2 * height / 3


def sphere_surface_area(radius):
    """The area of the outside of a sphere."""
    return 4 * math.pi * radius ** 2
```

A cone fills exactly a third of its cylinder. With radius 3 and height
12, the cone is about 113.1 and the cylinder about 339.3.

`sphere_surface_area(3)` also gives about 113.1. The cone’s
volume is $36\pi$ cubic units and the sphere’s area is $36\pi$
square units. The numbers match even though the units differ.

</details>

**22.** Every length in a model building is a tenth of the
corresponding length in the real building. The full-size walls
need 400 litres of paint. How much would the model need for
the same coverage per square metre?

The building encloses 2,000 m³. How much clay would it take to
make the model solid?

<details class="dl-answer"><summary>answer</summary>

4 litres of paint, and 2 m³ of clay.

Paint covers an area, and an area scales by $\left(\frac{1}{10}\right)^2
= \frac{1}{100}$. Clay fills a volume, and a volume scales by
$\left(\frac{1}{10}\right)^3 = \frac{1}{1000}$. So the model needs a
hundredth of the paint and a thousandth of the clay.

</details>

**23.** How could we extend `classify_number` to report the prime
factors of a positive integer and say whether it’s prime? What
would you expect for 1, 97 and 360?

<details class="dl-answer"><summary>answer</summary>

We can keep `classify_number` for the families and use a separate
function to list the prime factors, including repeats.

```python
def factorise(n):
    """The prime factors of a positive whole number, with repeats."""
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n = n // d
        d = d + 1
    if n > 1:
        factors.append(n)
    return factors
```

`factorise(360)` gives `[2, 2, 2, 3, 3, 5]`. For 97 the list is
`[97]` and for 1 it’s empty. A positive integer `n` is prime
exactly when `factorise(n) == [n]`.

Why do we need the final `if n > 1`? Follow 12 through the
loop. Removing two factors of 2 leaves 3. The next candidate is
3, and its square is already larger than what’s left. The loop
stops, so the last check adds that remaining prime factor.

</details>

## From earlier

**24.** A binary search on a million sorted items takes at most
about twenty steps. Roughly how many would we need in the worst
case for a billion items?

<details class="dl-answer"><summary>answer</summary>

It takes about thirty.

$\log_2(10^9) \approx 30$. Making the list a thousand times as
long adds about ten halvings, because $2^{10} = 1024$.

</details>

**25.** In [Probability: simple, compound and
conditional](tutorial:what-are-the-chances) we found the chance of an event
by counting. The `fractions` module keeps a chance exact. What is the
chance of rolling two sixes with two fair dice? And the chance of at
least one six?

```python exec
id: from-earlier-chances
from fractions import Fraction

six = Fraction(1, 6)
```

<details class="dl-answer"><summary>answer</summary>

Two sixes: $\frac{1}{36}$. At least one six: $\frac{11}{36}$.

The two dice do not affect each other, so the chances multiply:
`six * six` is `Fraction(1, 36)`. For at least one six, it is easier to
count the other way. The chance of no six is
$\left(\frac{5}{6}\right)^2 = \frac{25}{36}$, so the chance of at
least one is $1 - \frac{25}{36} = \frac{11}{36}$. `1 - (1 - six) ** 2`
gives `Fraction(11, 36)`, with no rounding anywhere.

</details>
