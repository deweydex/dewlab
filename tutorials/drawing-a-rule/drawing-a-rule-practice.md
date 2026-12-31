---
title: "Drawing a rule: graphs of functions — Practice"
practice_for: drawing-a-rule
year: "2026-2027"
version: 2026.12.27.1
---

# Drawing a rule: graphs of functions — Practice

A graph can miss two crossings. A search can print three lines for two
roots. How could we tell when to trust the result?

You could start with symmetry in problem 2, investigate the extra line
in problem 9 or try to catch the dip in problem 16. The answer panels
open when you want to compare approaches.

Your toolkit includes `plot_rule`, `close_enough` and `evaluate` from
[Rules with letters in them](tutorial:rules-with-letters-in-them).
Running the warm-up cell makes `plt` and `math` available for the rest
of the page. Calls to `plot_rule` in the same cell share a picture.

## Warm-up

The cell below has room for your own tests. The imports on their own
produce no picture.

```python exec
id: drawing-a-practice-warm-up
import math
import matplotlib.pyplot as plt
# Try things here
```

**1. Predict.** The rule is $y = 2x + 1$. What are the *coordinates*{.term} of
its points at $x = 0$, 1 and 2? Then draw the rule from $-1$ to 3, and
find your three points on the line.

<details class="dl-answer"><summary>answer</summary>

The points are $(0, 1)$, $(1, 3)$ and $(2, 5)$.

```python
def double_plus_one(x):
    """Return 2x + 1."""
    return 2 * x + 1

plot_rule(double_plus_one, -1, 3)
plt.plot([0, 1, 2], [1, 3, 5], "o")
```

The three dots sit on the line. Each step of 1 to the right goes 2 up,
and the line crosses the *y-axis*{.term} at 1, the $c$ of $y = mx + c$.

</details>

**2. Explain.** The graph of $y = x^2 - 4$ in the tutorial looks the
same on both sides of the y-axis, as if in a mirror. Why?

<details class="dl-answer"><summary>answer</summary>

A number and its negative have the same square: $(-3)^2 = 9 = 3^2$. So
$x$ and $-x$ always give the same $y$, and the point $(-x, y)$ is the
mirror of $(x, y)$ across the y-axis. The table in the tutorial showed
it too: 5 at $-3$ and at 3, $-3$ at $-1$ and at 1.

</details>

**3. Make.** Draw $y = 3 - x$ from $-2$ to 5. Read its *root*{.term} from the
graph, then check it by substituting.

<details class="dl-answer"><summary>answer</summary>

```python
def three_take_x(x):
    """Return 3 - x."""
    return 3 - x

plot_rule(three_take_x, -2, 5)
print(three_take_x(3))
```

The line slopes down, and meets the *x-axis*{.term} at $x = 3$. `three_take_x(3)`
is 0, so 3 is the root.

</details>

**4. Predict.** What happens to the two crossings of $y=x^2-4$ if we
lift the entire curve by 5 units? You can check by drawing $y=x^2+1$
from $-3$ to 3.

<details class="dl-answer"><summary>answer</summary>

It never crosses.

```python
def square_plus_one(x):
    """Return x squared, add 1."""
    return x ** 2 + 1

plot_rule(square_plus_one, -3, 3)
```

Every square is 0 or more, so $x^2 + 1$ is always 1 or more. The U sits
above the x-axis, and `plot_rule` draws no x-axis at all, because 0 is
not in view. The rule has no real roots.
[When there is no real answer](tutorial:when-there-is-no-real-answer)
builds a bigger space where it has two.

</details>

## Core

The next cell is a place to try your own rules. Problems 6 and 15 have
separate cells with a mistake to investigate.

```python exec
id: drawing-a-practice-core
# Your working for problems 5 to 11
```

**5. Make.** Could a weather app switch between Celsius and Fahrenheit
without changing the number on the display?

One way to find out is to draw `celsius_to_fahrenheit` and the line
$y=x$ together from $-60$ to 40. What does a meeting point mean here?
You can check your reading by substitution.

<details class="dl-answer"><summary>answer</summary>

```python
def same_number(x):
    """Return x, unchanged."""
    return x

plot_rule(celsius_to_fahrenheit, -60, 40)
plot_rule(same_number, -60, 40)
plt.legend()
print(celsius_to_fahrenheit(-40))
```

The lines meet at $(-40, -40)$, and `celsius_to_fahrenheit(-40)` is
`-40.0`. Where the graph of a rule meets $y = x$, the rule returns
the number it was given.

</details>

**6. Fix.** The arch $y=4-x^2$ should be symmetrical. At $x=2$ and
$x=-2$ we expect the same height. A spreadsheet might use `^` for a
*power*{.term}. What happens when Python meets the same symbol below?

Before changing the function, you could try `print(arch(2), arch(-2))`
in the working cell after the error. Why might one test alone convince
us the rule works?

```python exec
id: drawing-a-practice-fix-arch
def arch(x):
    """Return 4 take away x squared."""
    return 4 - x ^ 2

plot_rule(arch, -3, 3)
```

<details class="dl-answer"><summary>answer</summary>

The last line of the error is
`TypeError: unsupported operand type(s) for ^: 'float' and 'int'`.
In Python, `^` between integers means *XOR*{.term}, as in
[Bits that flip](tutorial:bits-that-flip).
The first input from `plot_rule` is the *float*{.term} `-3.0`, so
Python cannot apply XOR to the result of the subtraction and the
integer `2`.

With integer inputs, Python reads the expression as `(4 - x) ^ 2`. The
two tests print `0 4`. The first answer happens to be right. The second
breaks the symmetry.

Python uses `**` for powers.

```python
def arch(x):
    """Return 4 take away x squared."""
    return 4 - x ** 2

plot_rule(arch, -3, 3)
```

With the corrected rule the top is at $(0,4)$, and both ends of the
arch meet the x-axis at the expected heights. The two tests now print
`0 0`.

</details>

<aside class="dl-note" id="drawing-a-practice-note-caret">

**An arrow that became a hat.** ASCII is the code computers use for
letters and signs. In its first version, from 1963, the place where
`^` sits now held an arrow pointing up, ↑. The language ALGOL wrote a
power with that arrow. In 1967, ASCII put the accent `^` in its place,
and spreadsheets and some languages still use it for powers.

</aside>

**7. Make.** A video shows a basketball in the air at 1.8 seconds and
on the floor at 1.9 seconds. Could a camera taking a picture every
tenth of a second have caught the exact moment of landing?

The ball starts 2 m above the floor. In our *model*{.term}, its height
in metres after $t$ seconds is $2+8t-5t^2$ until the ball lands. You
can draw the rule or test individual times. How closely can you pin
down the landing between those two frames?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

The function `basketball_height(seconds)` can return the value of the
formula. Look for a change of sign near the end of the interval from 0
to 2 seconds.

How could you use steps of 0.01 seconds to narrow the interval?

</details>

<details class="dl-answer"><summary>answer</summary>

The graph gives an estimate. Two substitutions let us check which side
of the landing each picture falls on.

```python
def basketball_height(seconds):
    """Return the height in metres of the basketball, seconds after it is thrown."""
    return 2 + 8 * seconds - 5 * seconds ** 2

plot_rule(basketball_height, 0, 2)
print(basketball_height(1.8), basketball_height(1.9))
```

The first value is about 0.2 m. The second is about $-0.85$ m. The
formula has continued below the floor, so we’ve passed the end of the
flight.

At 1.81 seconds the result is still positive. At 1.82 seconds the
result is about $-0.002$ m. The landing falls between those times, so
neither of the original frames catches the instant of contact.

</details>

**8. Predict.** Two methods can back up the photos on a phone. In this
example, A takes 4 minutes to start and 1.5 minutes per gigabyte. B
takes 6 minutes to start and 1.2 minutes per gigabyte.

Which would you choose for 1 GB? What about 15 GB? A graph of both
times could help you decide when to switch. How could you check the
crossing without relying on the thickness of a line?

<details class="dl-answer"><summary>answer</summary>

```python
def method_a(gigabytes):
    """Return method A's backup time in minutes for this many gigabytes."""
    return 4 + 1.5 * gigabytes

def method_b(gigabytes):
    """Return method B's backup time in minutes for this many gigabytes."""
    return 6 + 1.2 * gigabytes

plot_rule(method_a, 0, 15)
plot_rule(method_b, 0, 15)
plt.legend()
print(method_a(20 / 3), method_b(20 / 3))
```

Method A starts lower, and method B climbs more slowly, so A is faster
for small backups and B for large ones. The lines meet at about 6.7 GB,
where each takes 14 minutes. The exact crossing is $6\frac{2}{3}$ GB,
and both times print as `14.0`.

</details>

**9. Another way.** Can we find the roots of $y=x^2-4$ without drawing
the graph? Let’s search from $-3$ to 3 in steps of 0.01.

We want to report an exact zero or a change from one side of zero to
the other. The worked example prints **three lines**. Which lines
actually identify roots? You can try your own search first or
investigate the extra line in the example.

<details class="dl-hint"><summary>stuck? here are some steps</summary>

Start with `before` holding the value at $-3$. A loop over
`range(-299, 301)` gives the remaining inputs as `step / 100`. After
each comparison, the new value becomes `before`.

How could you distinguish a jump from positive to negative from a step
starting at zero?

</details>

<details class="dl-answer"><summary>answer</summary>

Here’s a first attempt. The test `now < 0` puts zero and positive
numbers in the same group.

```python
before = evaluate([-4, 0, 1], -3)
for step in range(-299, 301):
    x = step / 100
    now = evaluate([-4, 0, 1], x)
    if now == 0 or (before < 0) != (now < 0):
        print(x, now)
    before = now
```

The first and last lines give exact zeros at $-2$ and $2$. The extra
line starts with `-1.99`. The previous value was zero and the new value
is negative. The comparison changed from `False` to `True`, so the loop
printed again.

At the other root we move from zero to a positive value. Both
comparisons give `False`, so there’s no extra line.

One repair is to keep `now == 0` and test for strictly opposite signs
with `before * now < 0`. For a continuous rule, opposite signs put a
root **between** the inputs. Neither input has to be a root.

For a harder test, imagine two crossings between consecutive inputs.
Would the repaired search always find them?

</details>

**10. Explain.** In the working cell, what do you expect
`print(1 / 10 ** 400)` to show? Compare your prediction with Python’s
output. Does the result give us a root of $y=1/x$?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

You might compare `print(1 / 10 ** 300)` with `print(1 / 10 ** 330)`.
In the *real numbers*{.term}, what should happen when you multiply each
reciprocal by the original number?

</details>

<details class="dl-answer"><summary>answer</summary>

Python prints `0.0` for the first experiment with the exponent 400. But
if $1/x$ were zero, multiplying by $x$ would give zero instead of one.
The *equation*{.term} $1/x=0$ has no real solution.

The division produces a float. Python can represent a value close to
$10^{-300}$ and prints `1e-300`. Both $10^{-330}$ and $10^{-400}$ are
so small that they round to `0.0` here. This loss of a tiny value is
called *underflow*.

</details>

**11. Make.** A shared drive of 60 GB is split equally among the people
who use it. Draw the rule $\frac{60}{x}$ from 1 to 10 as a curve. On the
same picture, draw dots at the whole numbers 1 to 10 only. Which picture
tells the truth about sharing a drive among people, and why?

<details class="dl-answer"><summary>answer</summary>

```python
def each_share(people):
    """Return each person's share in GB when 60 GB is shared by people."""
    return 60 / people

plot_rule(each_share, 1, 10)
dots_x = []
dots_y = []
for people in range(1, 11):
    dots_x.append(people)
    dots_y.append(each_share(people))
plt.plot(dots_x, dots_y, "o")
```

The dots show the possible shares for one to ten people. The curve
includes $(2.5,24)$, but we can’t divide the drive among two and a half
people. The *domain*{.term} of this model contains only positive whole
numbers. Drawing the curve can help us see a trend even when some
points have no practical meaning.

</details>

## Stretch

The cell below is for your experiments. If you started here, the
warm-up cell loads `math` and `plt`.

```python exec
id: drawing-a-practice-stretch
# Your working for problems 12 to 16
```

**12. Predict.** Which is larger at $x=10$, $x^3$ or $2^x$? The example in
the answer prints the two values in that order. Before checking, you
might try estimating how close they are.

A graph from 0 to 12 shows a race with two changes of lead. If one
crossing is hard to spot, which part of the graph would you enlarge?

<details class="dl-answer"><summary>answer</summary>

```python
def cubed(x):
    """Return x cubed."""
    return x ** 3

def two_to_the(x):
    """Return 2 to the power x."""
    return 2 ** x

plot_rule(cubed, 0, 12)
plot_rule(two_to_the, 0, 12)
plt.legend()
print(cubed(10), two_to_the(10))
```

The cell prints `1000 1024`. The exponential is just ahead at 10.

The vertical scale on the full picture makes the first crossing hard to
see. You can draw both curves again from 1 to 2 and from 9 to 10 in
separate runs. The crossings are near 1.37 and 9.94. Between them the
cube is ahead. Beyond the second crossing the exponential pulls away.

</details>

**13. Make.** The *cubic*{.term} $y=(x+1)(x-1)(x-3)$ gives us the roots
almost for free. Which input makes each bracket zero?

For a check on the expansion, you can turn the product into a list of
coefficients for `evaluate`. Does the expanded rule still give zero at
all three inputs?

<details class="dl-answer"><summary>answer</summary>

$(x + 1)(x - 1) = x^2 - 1$, and $(x^2 - 1)(x - 3) = x^3 - 3x^2 - x + 3$,
which is the list `[3, -1, -3, 1]`. The roots are where a bracket is 0:
$-1$, 1 and 3.

```python
def three_roots(x):
    """Return (x + 1)(x - 1)(x - 3), expanded."""
    return evaluate([3, -1, -3, 1], x)

plot_rule(three_roots, -2, 4)
print(three_roots(-1), three_roots(1), three_roots(3))
```

It prints `0 0 0`, and the graph crosses the x-axis three times, as a
cubic can.

</details>

**14. Another way.** How many doublings would take us from 1 to 10? You
can use part of a doubling. Where would you expect $2^x$ to meet the
line $y=10$?

The example below uses `two_to_the` from problem 12. If you’re starting
here, you can run that definition first in the stretch cell. Compare
the graph with the inverse function from
[Doubling and halving](tutorial:doubling-and-halving#doublings-add-up).

<details class="dl-answer"><summary>answer</summary>

```python
def ten(x):
    """Return 10, whatever x is."""
    return 10

plot_rule(two_to_the, 0, 5)
plot_rule(ten, 0, 5)
print(math.log2(10))
```

The graphs meet at about $x = 3.3$. `math.log2(10)` is about 3.32. The
logarithm answers "how many doublings make 10?", which is the same
question. Reading from the graph and using the *inverse function*{.term} are two
routes to one answer.

</details>

**15. Fix.** Server A should take 8 ms to respond at zero load. The
graph below stops with a `TypeError`. After the error you can try
`print(server_time(0))` on its own. Does the cause lie in the
calculation or in how the result gets back to `plot_rule`?

```python exec
id: drawing-a-practice-fix-return
def server_time(thousands):
    """Return server A's time to answer in ms: 8, plus 2 for each thousand people."""
    8 + 2 * thousands

plot_rule(server_time, 0, 10)
```

<details class="dl-answer"><summary>answer</summary>

The last line of the error is
`TypeError: '<' not supported between instances of 'NoneType' and 'NoneType'`.
The function calculates `8 + 2 * thousands` and then loses it,
because there is no `return`. So it returns `None` for every
point, and `plot_rule` stops when it asks for the smallest of its
values to decide where the x-axis goes. `None` cannot be compared with
`None`.

```python
def server_time(thousands):
    """Return server A's time to answer in ms: 8, plus 2 for each thousand people."""
    return 8 + 2 * thousands

plot_rule(server_time, 0, 10)
```

The error was raised inside `plot_rule`, but the missing `return` was
in `server_time`. The *traceback*{.term} lists both. The line at the bottom says
what happened, and the lines above say where it came from.

</details>

**16. Explain.** A table with eight rows missed the asteroid’s shadow.
Could a graph with 401 points miss **both** roots of a quadratic?

First look at the graph from 0 to 7. Then try
`print(narrow_dip(3.002))` in the stretch cell. How could you change
the picture to show what happens near that input?

```python exec
id: drawing-a-practice-narrow
def narrow_dip(x):
    """Return (x - 3.001)(x - 3.003)."""
    return (x - 3.001) * (x - 3.003)

plot_rule(narrow_dip, 0, 7)
```

<details class="dl-answer"><summary>answer</summary>

All 401 sampled values are positive, so `plot_rule` draws no horizontal
axis at zero. The lowest sample is about 0.000063 at $x=3.01$. Yet the
two factors in the formula give roots at 3.001 and 3.003.

```python
print(narrow_dip(3.002))
plot_rule(narrow_dip, 3, 3.004)
```

The printed value is about $-0.000001$. In the first picture the gap
between samples is $7/400=0.0175$. The inputs 2.9925 and 3.01 sit on
either side of the whole dip. The segment joining those points stays
above zero.

The new window is only 0.004 wide. With the same 401 points the gap
shrinks to 0.00001. Now the graph shows both crossings.

</details>

**One more point.** Suppose we keep the window from 0 to 7 and
space the points evenly again. With 402 points we catch the dip.
Would 403 points catch it too?

<details class="dl-hint"><summary>A way to test the spacing</summary>

With 402 points there are 401 gaps. The input after 172 gaps is
`7 * 172 / 401`. You can try that number in `narrow_dip` in the
stretch cell.

With 403 points there are 402 gaps. Where do we land after 172
and 173 gaps?

</details>

<details class="dl-answer"><summary>Where the extra point lands</summary>

With 402 points, the input after 172 gaps is about 3.00249, inside
the dip. With 403 points the two nearest inputs on either side are
about 2.9950 and 3.0124. Both miss.

Adding a point and spacing the whole set evenly moves the earlier
samples. Keeping the original 402 points and adding a reading of
your own would preserve the one inside the dip.

</details>
