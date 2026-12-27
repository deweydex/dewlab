---
title: "Straight lines: slope and gradient — Practice"
practice_for: straight-lines
year: "2026-2027"
version: 2026.12.27.1
---

# Straight lines: slope and gradient — Practice

On the way back from the Moon, a spacecraft enters Earth’s atmosphere,
slows down and **climbs**. Could we miss the climb altogether if we
only checked the altitude every six minutes?

You can investigate the return flight in problem 3, hunt for a bug in
problem 6 or 12, or try designing a cycle route in problem 15.

The answer panels show one approach. You can try the short code
examples in the working cell at the start of each section.

Your toolkit is loaded on this page, including `slope` and
`line_through` from the tutorial, `close_enough` from
[Does it work?](tutorial:does-it-work) and `plot_rule` from
[Drawing a rule](tutorial:drawing-a-rule).

## Warm-up

For the predictions, you could sketch the line first and then compare
your sketch with the numbers Python prints.

```python exec
id: straight-practice-warm-up
# Try things here
```

**1. Predict.** What does each line print?

```python
print(slope((0, 0), (4, 1)))
print(slope((2, 5), (6, 5)))
print(slope((0, 3), (3, 0)))
```

<details class="dl-answer"><summary>answer</summary>

`0.25`, `0.0` and `-1.0`.

The first line rises 1 over a run of 4. The second has a *rise*{.term} of
$5 - 5 = 0$, so it is flat. The third falls 3 over a run of 3, so its
*slope*{.term} is $\frac{-3}{3} = -1$. It goes down as we read it from left to
right. Python shows each as a *float*{.term}, because `/` always gives a float.

</details>

**2. Make.** Two signs describe the same climb. One says “1 in 8” and
the other says “12.5%”. The road rises 25 m over a horizontal distance
of 200 m. Could both signs be right? A percentage *gradient*{.term}
tells us the rise in metres per 100 metres across.

<details class="dl-answer"><summary>answer</summary>

```python
hill = 25 / 200
print(hill, hill * 100, 1 / hill)
```

The slope is 0.125, which is 12.5%, or 1 in 8. Every 8 metres along,
the road climbs 1 metre.

</details>

<aside class="dl-note" id="straight-practice-note-baldwin">

**Where would you measure?** A road bends sharply uphill. The inside
and outside edges climb the same height, but the inside edge covers
less horizontal distance. If you were comparing streets for a steepness
record, which route along each street would you use to make the
comparison fair?

</aside>

**3. Explain.** On the Artemis I mission, the Orion capsule dipped
into Earth’s atmosphere and used lift to climb again before the final
descent. This manoeuvre, called a *skip entry*, helped Orion reach
its landing area in the Pacific.

Let’s sketch part of the flight using a model with invented readings.
Each point gives the time in minutes since our first reading and the
altitude in kilometres.

At minute 2 the capsule is 68 km up. At minute 8 the altitude is
68 km again. What will `print(slope((2, 68), (8, 68)))` show? You
might sketch two different paths on a height graph that would give
the same result. Then open the next panel to see which paths are
still possible.

<details class="dl-hint"><summary>Two more readings from the model</summary>

| Time (minutes) | Altitude (km) |
|---|---|
| 0 | 108 |
| 2 | 68 |
| 6 | 88 |
| 8 | 68 |

How fast did the altitude change on average from minute 2 to minute 6?
How about the next two minutes? You can use `slope` in the warm-up
cell or work from the changes in the table.

For a further puzzle, join consecutive readings with straight lines.
How many times does the capsule pass through 78 km, and when? You
could draw a horizontal line at 78 km or use `line_through` to find
the rule for each part of the flight.

</details>

<details class="dl-answer"><summary>What the six-minute average hides</summary>

Python prints `0.0`. The two readings alone would fit a level flight,
a climb followed by a descent, or even a dip followed by a climb.

The extra reading of 88 km at minute 6 reveals a climb. From minute 2
to minute 6, the capsule gains 20 km in four minutes, an average of
$+5$ km per minute. Over the next two minutes the slope is
$-10$ km per minute.

Averaging the two slopes gives $-2.5$ km per minute. Why does the
six-minute calculation give zero? The climb lasts twice as long as
the descent in our model. We gain $4 \times 5 = 20$ km and lose
$2 \times 10 = 20$ km. Only the **change in altitude** cancels out.
The graph tells us nothing about how far the capsule travelled
horizontally.

The straight segments cross 78 km **three times**. In the first two
minutes the capsule drops 40 km, so the slope is $-20$ km per minute.
A drop of 30 km takes **1.5 minutes**. On the way up, 78 km is halfway
between 68 and 88, at **minute 4**. On the way down, the same height
comes at **minute 7**.

</details>

To compare the sketch with the flight, see Figure 10(b) in
[NASA’s report on Orion’s return](https://ntrs.nasa.gov/citations/20240000024).
The graph uses seconds and thousands of feet. The top of the skip
was about 88 km above Earth.

**4. Predict.** What does this print?

```python
print(line_through((0, 5), (2, 9)))
```

<details class="dl-answer"><summary>answer</summary>

`(2.0, 5.0)`.

The slope is $\frac{9 - 5}{2 - 0} = 2$. The first point has $x = 0$, so
it is where the line crosses the $y$ axis, and $c = 5$. The line is
$y = 2x + 5$.

</details>

## Core

The working cell is for your own tests. Problems 6 and 12 each have a
separate function to edit.

```python exec
id: straight-practice-core
# Your working for problems 5 to 12
```

**5. Make.** A ramp needs to rise 25 cm in at most 4 metres of
horizontal space. A gradient of *1:12*{.term} would take 3 metres.
Would the gentler 1:15 still fit? How much space would be left?

<details class="dl-answer"><summary>answer</summary>

```python
rise = 0.25
needed_run = rise * 15
print(needed_run, needed_run <= 4)
print(slope((0, 0), (needed_run, rise)), 1 / 15)
```

A gradient of 1:15 needs 15 m across for each metre up. For a quarter
of a metre up, the run is $0.25 \times 15 = 3.75$ m, leaving 25 cm. The
final printout compares the calculated slope with the target. Both are
about 0.0667.

</details>

**6. Fix.** The first test gives the expected slope of 1. The next
gives 10 for a ramp that rises just 1 m over 10 m of ground. Before
fixing the function, try to find another line where the mistake would
go unnoticed.

```python exec
id: straight-practice-fix-slope
def slope_again(p, q):
    """Return the slope of the straight line through the points p and q."""
    x1, y1 = p
    x2, y2 = q
    return (x2 - x1) / (y2 - y1)
```

```inputs
slope_again((0, 0), (1, 1))     # a line at 45 degrees
slope_again((0, 0), (10, 1))    # a gentle ramp
```

```solution
def slope_again(p, q):
    """Return the slope of the straight line through the points p and q."""
    x1, y1 = p
    x2, y2 = q
    return (y2 - y1) / (x2 - x1)
---
The original function divides the run by the rise. When both are 1,
either calculation gives 1. A descending line with a rise of $-1$ and a
run of 1 would also hide the swap. For the ramp, $1/10$ and $10/1$ give
very different answers.
```

**7. Another way.** Two thermometers sit side by side. One shows
Celsius and the other Fahrenheit. Could the displays ever agree?

We know that 0 °C is 32 °F and 100 °C is 212 °F. Use `line_through` to
reconstruct the conversion rule and find the shared reading. You can
check your answer with
`celsius_to_fahrenheit` from [Running a formula
backwards](tutorial:running-a-formula-backwards).

<details class="dl-answer"><summary>answer</summary>

```python
m, c = line_through((0, 32), (100, 212))
print(m, c)
for celsius in [-40, 0, 37, 100]:
    print(celsius, m * celsius + c, celsius_to_fahrenheit(celsius))
```

The conversion is $F = 1.8C + 32$. The last two columns agree for the
four test values, allowing for rounding. To find the reading shared by
both scales, set $C=1.8C+32$. Subtracting $1.8C$ gives $-0.8C=32$, so
both displays read $-40$.

</details>

**8. Predict.** Imagine drawing these three lines on paper.

- A follows $y = 2x + 1$.
- B follows $y = 2x - 3$.
- C follows $y = -0.5x + 4$.

What will the loop print for each pair? Then imagine folding the paper
along C. Will A land on B, or will A fold back onto itself?

```python
corridor_slopes = {"A": 2, "B": 2, "C": -0.5}
for first, second in [("A", "B"), ("A", "C"), ("B", "C")]:
    product_of_slopes = corridor_slopes[first] * corridor_slopes[second]
    print(first, second, corridor_slopes[first] == corridor_slopes[second], product_of_slopes)
```

<details class="dl-answer"><summary>answer</summary>

```text
A B True 4
A C False -1.0
B C False -1.0
```

A and B are *parallel lines*{.term}. Each meets C at a right angle
because $2 \times (-0.5) = -1$. Folding along C makes each line fold
back onto itself.

To make A land on B, we need a crease parallel to both and halfway
between them. The intercept halfway between 1 and $-3$ is $-1$, so the
crease follows $y=2x-1$.

</details>

**9. Make.** A forecast gives 15 °C at sea level. Could the temperature
on Carrauntoohil be below 10 °C on the same day? For this
*model*{.term}, take 2 °C at 2,000 m and a straight line between the
two readings. Estimate the temperature at 1,039 m. How much does the
model temperature change for every 100 m of ascent?

<details class="dl-hint"><summary>one way to start</summary>

1. The two points are (height, temperature): $(0, 15)$ and
   $(2000, 2)$.
2. `line_through` gives you `m` and `c`.
3. Put 1,039 in for $x$ in $y = mx + c$.

What does a *negative slope*{.term} mean for the temperature as we
climb?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
m, c = line_through((0, 15), (2000, 2))
print(m, c)
print(round(m * 1039 + c, 1))
print(round(m * 1000, 1), "degrees for every 1,000 m")
```

The slope is −0.0065 °C per metre. That’s a drop of 0.65 °C per 100 m,
or 6.5 °C per 1,000 m. The model gives about 8.2 °C at 1,039 m. We’d
need a reading at the summit to check the estimate.

</details>

**10. Explain.** Why can $ax + by + c = 0$ write the wall $x = 2$, when
$y = mx + c$ cannot? What does $b = 0$ mean for a line?

<details class="dl-answer"><summary>answer</summary>

$y = mx + c$ is a rule for finding $y$ from $x$, so it gives one $y$
for each $x$. A wall has many $y$ values at the one $x$, so no such
rule can describe it. The general form only asks whether a point makes
$ax + by + c$ equal 0. It does not need to find $y$, so it has room for
the wall: $1x + 0y - 2 = 0$.

When $b = 0$, the $y$ disappears from the line's *equation*{.term}, and only $x$
decides whether a point is on the line. So $b = 0$ means a *vertical
line*{.term}. The slope, $-\frac{a}{b}$, cannot be found then, because it
would divide by 0.

</details>

**11. Make.** Write `slope_from_general(a, b)`, which returns the slope
of the line $ax + by + c = 0$. Use it on $3x - 6y + 12 = 0$, and check
by finding two points on that line and using `slope`.

<details class="dl-answer"><summary>answer</summary>

```python
def slope_from_general(a, b):
    """Return the slope of the line ax + by + c = 0. b must not be 0."""
    return -a / b

print(slope_from_general(3, -6))
# Two points: when x = 0, -6y + 12 = 0, so y = 2. When x = 4, 12 - 6y + 12 = 0, so y = 4.
print(slope((0, 2), (4, 4)))
```

Both give 0.5. Move everything except $by$ to the right, and you get
$by = -ax - c$, so $y = -\frac{a}{b}x - \frac{c}{b}$, and the slope is
$-\frac{a}{b} = -\frac{3}{-6} = 0.5$.

</details>

**12. Fix.** A straight line should be the same whichever end we start
from. The function below passes the server A test and misses both
points in the second test. Can you make the server test expose the bug
just by swapping the two points? Then try correcting the function.

```python exec
id: straight-practice-fix-line
def line_through_again(p, q):
    """Return (m, c) for the line y = mx + c through the points p and q."""
    m = slope(p, q)
    x1, y1 = p
    c = y1 + m * x1
    return (m, c)
```

```inputs
line_through_again((0, 8), (10, 28))    # server A
line_through_again((2, 3), (6, 11))     # a second line
```

```solution
def line_through_again(p, q):
    """Return (m, c) for the line y = mx + c through the points p and q."""
    m = slope(p, q)
    x1, y1 = p
    c = y1 - m * x1
    return (m, c)
---
For server A, the first point has $x_1=0$. Adding or subtracting
$m x_1$ gives the same intercept, 8. Even checking both points against the
result would let the mistake slip through.

Starting from $(10,28)$ exposes the bug. The original code gives
$28+2\times10=48$. To recover the intercept we need to undo the
increase in $y$, so $c=y_1-mx_1=28-20=8$. In the second test the
corrected intercept is $3-2\times2=-1$.
```

## Stretch

You could build a drawing tool in problems 13 and 14, or investigate
the cycle route in problem 15.

```python exec
id: straight-practice-stretch
# Your working for problems 13 to 15
```

**13. Make.** A map editor lets you click a point to add a path at
right angles to an existing path. For a starting slope `m` other than
zero, write `perpendicular_through(m, point)` to return the new line’s
slope and intercept. Try a point on the original path and one away from
it. Use `plot_rule` and `plt.axis("equal")` to check the two drawings.

<details class="dl-hint"><summary>one way to start</summary>

1. The new slope is $-\frac{1}{m}$.
2. The point is on the new line, so $c = y - (\text{new slope}) \times x$,
   as in `line_through`.
3. Return the *pair*{.term}.

If the original path were horizontal, how could the editor describe the
new line?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
import matplotlib.pyplot as plt

def perpendicular_through(m, point):
    """Return (m, c) of the line through point at a right angle to a line of slope m.

    m must not be 0: the line at a right angle to a flat line is vertical.
    """
    new_slope = -1 / m
    x, y = point
    return (new_slope, y - new_slope * x)

new_m, new_c = perpendicular_through(0.5, (2, 2))
print(new_m, new_c, close_enough(0.5 * new_m, -1))

def first_line(x):
    return 0.5 * x + 1

def second_line(x):
    return new_m * x + new_c

plt.axis("equal")
plot_rule(first_line, -1, 5)
plot_rule(second_line, -1, 5)
```

The new line $y=-2x+6$ meets the first at $(2,2)$. Choosing $(2,3)$
instead gives $y=-2x+7$. The new path still crosses the original at a
right angle, but the crossing has moved away from the point we clicked.
For a horizontal starting path, we’d need a vertical line such as
$x=2$. Passing `m=0` to this function raises `ZeroDivisionError`.

</details>

**14. Another way.** The rule $m_1 m_2 = -1$ fails for a flat line and
a wall, because the wall has no slope. In the general form, two lines
$a_1 x + b_1 y + c_1 = 0$ and $a_2 x + b_2 y + c_2 = 0$ are
perpendicular when $a_1 a_2 + b_1 b_2 = 0$. Check this rule on the
floor $y = 0$ and the wall $x = 2$, and on the tutorial's lines
$y = 0.5x + 1$ and $y = -2x + 6$.

<details class="dl-answer"><summary>answer</summary>

```python
def perpendicular_general(a1, b1, a2, b2):
    """Return True when a1x + b1y + c1 = 0 and a2x + b2y + c2 = 0 meet at a right angle."""
    return close_enough(a1 * a2 + b1 * b2, 0)

print(perpendicular_general(0, 1, 1, 0))       # the floor 0x + 1y + 0 = 0 and the wall 1x + 0y - 2 = 0
print(perpendicular_general(0.5, -1, -2, -1))  # 0.5x - y + 1 = 0 and -2x - y + 6 = 0
print(perpendicular_general(2, -1, 2, -1))     # two parallel lines
```

`True`, `True`, `False`. For the floor and the wall,
$0 \times 1 + 1 \times 0 = 0$. For the tutorial's lines,
$0.5 \times -2 + (-1) \times (-1) = -1 + 1 = 0$. The general form gives
one rule that covers every pair of lines, walls included. The slope
rule is the same rule, divided through by $b_1 b_2$. So it breaks when
a $b$ is 0.

</details>

**15. Make.** A cycling app describes a 3 km climb as “7.3% on
average”. You want to flag any stretch with an average gradient above
15%. Would you flag any part of this route?

Each pair in this invented route gives the horizontal distance covered
so far, in kilometres, and the height above sea level, in metres.

```python
climb = [(0, 20), (1.0, 60), (1.5, 110), (2.5, 150), (3.0, 240)]
```

Check the app’s figure using the start and finish. Then compare
consecutive readings to decide where a flag belongs. What could the app
miss between readings?

<details class="dl-hint"><summary>one way to start</summary>

1. Loop over the positions `0` to `len(climb) - 2`, and take each point
   with the next one.
2. Turn the distance into metres first, so that across and up use the
   same unit.
3. Keep the slopes in a list, and use `largest` from your toolkit.

If you use kilometres and metres together, what units does the result
have?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
climb = [(0, 20), (1.0, 60), (1.5, 110), (2.5, 150), (3.0, 240)]
section_slopes = []
for position in range(len(climb) - 1):
    km_start, height_start = climb[position]
    km_end, height_end = climb[position + 1]
    section_slopes.append(slope((km_start * 1000, height_start), (km_end * 1000, height_end)))
print(section_slopes)
print(largest(section_slopes) * 100, "percent")
```

The climb gains $240-20=220$ m over 3,000 m horizontally. That gives
$220/3000 \times 100 \approx 7.3$%. The four sections average 4%, 10%,
4% and 18%. Only the final 500 m gets a flag. Shorter, steeper
stretches could be hidden inside any of the four sections.

The last section gains 90 m in half a kilometre. Dividing 90 by 0.5
gives **180 metres per kilometre**, or 18 metres per 100 metres. Both
ways of measuring give the same gradient.

</details>

For a route of your own, keep the start and finish fixed. Can you
change just the height at 2.5 km so that every section averages 15% or
less?
