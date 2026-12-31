---
title: "Drawing a rule: graphs of functions"
year: "2026-2027"
version: 2026.12.27.1
covers:
  a-table-then-a-picture:
    covers: [MIT-3.2]
    touches: [MIT-3.1]
  a-tool-that-draws-any-rule:
    covers: [MIT-3.2]
    touches: [PDP-LO8]
  straight-lines-and-where-two-meet:
    covers: [MIT-3.2]
  curves-that-bend-parabolas-and-cubics:
    covers: [MIT-3.2]
    touches: [MIT-1.8]
  rules-with-gaps-and-rules-that-race:
    covers: [MIT-3.2]
    touches: [MIT-3.1, MIT-1.1]
  what-a-graph-shows-that-a-table-hides:
    covers: [MIT-3.2]
---

# Drawing a rule: graphs of functions

A telescope takes a snapshot of a star every second. The star appears
in every picture. Could an asteroid have passed in front of the star
and blocked all its light?

We’ll build a tool to draw a graph from a rule. Then we can look
between the readings and see what the camera might have missed.

> **Reading the pictures.** Each dot represents a *pair*{.term} of numbers.
> The first tells us where to look across the page, the second how far up
> or down. A line joining two dots is the computer’s way of filling in
> the space between readings.

## Warm-up

The first question is from
[Rules with letters in them](tutorial:rules-with-letters-in-them#putting-a-number-in-for-the-letter),
and the second from
[Machines that take a number](tutorial:machines-that-take-a-number#what-goes-in-and-what-comes-out).

```question
id: drawing-a-warm-up-1
type: fill-in-the-blank

`[-4, 0, 1]` is the polynomial $x^2 - 4$. So `evaluate([-4, 0, 1], 3)`
is {5}.
```

```question
id: drawing-a-warm-up-2
type: fill-in-the-blank

The {domain|range|inverse} of a function is the set of inputs it
accepts.
```

## A table, then a picture

When an asteroid hides a star from view, astronomers call the event an
*occultation*. Let’s model the asteroid’s shadow on Earth as a circle
with a radius of 2 km. Imagine the centre moving in a straight line
directly over our telescope.

We’ll use $x$ for the position of the centre along that line, in
kilometres. The telescope is at zero. At $x=-3$ the centre is 3 km away
and approaching. At $x=3$ the centre has gone 3 km past us.

Squaring gives us the same number on both sides. We can compare $x^2$
with the square of the radius, $2^2=4$.

What would a **negative** result for $x^2-4$ tell us about the
telescope? The cell prints each position followed by the result.

```python exec
id: drawing-a-table-1
def square_minus_four(x):
    """Return x squared, take away 4."""
    return x ** 2 - 4

for x in range(-3, 4):
    print(x, square_minus_four(x))
```

At $-2$ and $2$ the result is zero. The telescope is on the edge of the
shadow. Between those positions the result is negative, so the
telescope is inside. A positive result puts us outside. The sign tells
us whether we’re in shadow. The numbers in the second column don’t
measure the brightness of the star.

We can read each row as the *coordinates* of a point. The horizontal
*x-axis* and vertical *y-axis* meet at the *origin*, $(0,0)$. To find
$(3,5)$ we move 3 units right and 5 up. Negative coordinates take us
left or down.

<aside class="dl-note" id="drawing-a-note-descartes">

**Whose grid?** Placing a point by two numbers is often called
Cartesian coordinates, after the French thinker René Descartes. His
book *La Géométrie*, from 1637, showed how to turn a curve into an
*equation*{.term}, and an equation into a curve.

</aside>

The cell below draws the seven rows as seven dots. The two grey lines
are the axes, drawn through 0. What shape will the dots make?

```python exec
id: drawing-a-table-2
import matplotlib.pyplot as plt

xs = []
ys = []
for x in range(-3, 4):
    xs.append(x)
    ys.append(square_minus_four(x))

plt.plot(xs, ys, "o")
plt.axhline(0, color="grey")
plt.axvline(0, color="grey")
```

The dots form a U. The `"o"` asks for a marker at each point. Between
two dots, say at $x=0.5$, the rule still gives an answer.

The *graph* of a function includes every pair $(x,f(x))$ for $x$ in its
*domain*{.term}, the set of inputs the rule accepts. We write $y=f(x)$
to name the *output*{.term}. Here both coordinates can be *real
numbers*{.term}.

## A tool that draws any rule

How could seven dots become a curve? The next cell adds `plot_rule` to
your toolkit. The function samples 401 evenly spaced inputs from `low`
to `high`, including both ends. Matplotlib joins neighbouring points
with straight lines.

Which lines of Python collect the numbers, and where does the drawing
begin?

```python exec
id: drawing-a-toolkit
toolkit: yes
import matplotlib.pyplot as plt


def plot_rule(rule, low, high):
    """Draw the graph of rule, every point (x, rule(x)), for x from low to high.

    The axes are drawn through 0 wherever 0 is in view. Each call draws
    on the same picture, so two calls in one cell draw two rules together.
    """
    steps = 400
    xs = []
    ys = []
    for step in range(steps + 1):
        x = low + step * (high - low) / steps
        xs.append(x)
        ys.append(rule(x))
    plt.plot(xs, ys, label=rule.__name__)
    if low <= 0 <= high:
        plt.axvline(0, color="grey", linewidth=1)
    if min(ys) <= 0 <= max(ys):
        plt.axhline(0, color="grey", linewidth=1)
    plt.grid(alpha=0.3)
```

The loop fills `xs` and `ys`. There are 400 gaps between 401 points.
The call to `plt.plot` draws the line and uses `rule.__name__` as its
label. The first `if` checks whether the input interval includes zero.
The second checks whether the sampled outputs reach or span zero.

Defining `plot_rule` produces no graph. Like the
*procedure*{.term} we met in
[Machines that take a number](tutorial:machines-that-take-a-number#functions-that-give-back-and-procedures-that-do),
the function does a job and returns `None`. Let’s call it for our
shadow.

```python exec
id: drawing-a-toolkit-2
plot_rule(square_minus_four, -3, 3)
```

The U looks smooth, with its lowest point at $(0,-4)$. Each meeting
with the x-axis marks a *root*, an input where the rule gives zero. The
roots look close to $-2$ and $2$.

Reading an estimate from the picture is called *solving from a graph*.
To check the estimate, we can put each input back into the rule. The
next cell does the calculation two ways. What numbers do you expect on
each line?

```python exec
id: drawing-a-toolkit-3
print(square_minus_four(-2), square_minus_four(2))
print(evaluate([-4, 0, 1], -2), evaluate([-4, 0, 1], 2))
```

Each line prints `0 0`. We can also see why both answers work in the
factorisation $(x-2)(x+2)$. At $2$ the first bracket is zero. At $-2$
the second is zero.

We now know **where** the shadow begins and ends. To find out **when**
the telescope loses sight of the star, we’ll need the speed of the
shadow. First let’s see how a graph can show a change of another kind.

## Straight lines, and where two meet

An app can send a request to either of two servers. A faster reply
takes fewer milliseconds (ms). One millisecond is a thousandth of a
second.

In our *model*{.term}, server A takes 8 ms plus 2 ms for every thousand
people using the app. Server B takes 20 ms regardless of demand. These
are invented times. A real server’s response can vary even with the
same number of users.

Which server would you choose for 1,000 people? Would you switch for
10,000? The two calls to `plot_rule` share a picture, and
`plt.legend()` labels the lines.

```python exec
id: drawing-a-lines-1
def server_a(thousands):
    """Return server A's time to answer, in ms, with this many thousand people using the app."""
    return 8 + 2 * thousands


def server_b(thousands):
    """Return server B's time to answer, in ms: 20, however many people use the app."""
    return 20


plot_rule(server_a, 0, 10)
plot_rule(server_b, 0, 10)
plt.xlabel("thousands of people using the app")
plt.ylabel("ms to answer")
plt.legend()
```

A *linear function* has a straight-line graph. We write the rule as
$y=mx+c$, where $m$ gives the slope and $c$ tells us where the line
meets the y-axis.

For A, $y=2x+8$. Each step of one thousand people adds 2 ms. B’s line
is flat. The lines appear to cross at $(6,20)$. At a crossing both
rules give the same output, so we have an estimate for the solution of
$2x+8=20$.

The next cell checks the crossing and two points on either side. Which
numbers would support switching from A to B?

```python exec
id: drawing-a-lines-2
print(server_a(6), server_b(6))
print(server_a(5), server_a(7))
```

The first line prints `20 20`. Both servers take 20 ms at 6,000 users.
The second prints `18 22`. At 5,000 people A beats B. At 7,000 B wins.
Putting numbers back into the rules like this is called
*substitution*{.term}.
[Solving for x](tutorial:solving-for-x)
finds the crossing without a graph.

### Your turn

A third server starts at 15 ms and adds 1.2 ms per thousand people.
Could C beat **both** other servers at once?

You can write `server_c` in the cell below and draw all three rules
from 0 to 15. One way to decide is to follow the lowest line. Another
is to estimate where C crosses each of the others and check the times
by substitution.
[Straight lines](tutorial:straight-lines)
returns to the question.

```python exec
id: drawing-a-lines-your-turn
# Your server_c, and the three graphs
```

## Curves that bend: parabolas and cubics

Before we point the camera at the sky, let’s test the timing on a
flight we can replay. If we take one picture a second, will the highest
point of a vertical kick appear in any of the pictures?

The next cell models a launch at 20 metres per second. We ignore air
resistance and round the effect of *gravity*{.term} to a loss of 10
metres per second of upward velocity each second. After $t$ seconds the
height in metres is $20t-5t^2$.

```python exec
id: drawing-a-curves-1
def ball_height(seconds):
    """Return the height in metres of the kicked ball, seconds after the kick."""
    return 20 * seconds - 5 * seconds ** 2


plot_rule(ball_height, 0, 4)
plt.xlabel("seconds after the kick")
plt.ylabel("height in metres")
```

The graph rises from zero to 20 metres at 2 seconds and returns to zero
at 4 seconds. A camera taking pictures at 0, 1, 2, 3 and 4 seconds
would catch the highest point.

In the animation, the ball on the left moves straight up and down. The
dot on the right moves across as time passes. The two markers always
have the same height. A curved graph can describe motion in a straight
line.

After one run, try changing `launch_speed` to `15`. Before running
again, sketch where you expect the top to move. Would a picture at
every whole second still catch the highest point?

```python exec
id: drawing-a-curves-animation
from matplotlib.animation import FuncAnimation

launch_speed = 20        # metres a second: change it, then run the cell again


def height_now(seconds):
    """Return the ball's height in metres, or 0 once it is back on the grass."""
    return max(launch_speed * seconds - 5 * seconds ** 2, 0)


figure, (column, graph) = plt.subplots(1, 2, figsize=(4.4, 2.6), gridspec_kw={"width_ratios": [1, 4]})
column.set_xlim(-1, 1)
column.set_ylim(0, 32)
column.set_xticks([])
column.set_ylabel("metres")
times = [step / 10 for step in range(61)]
graph.plot(times, [height_now(t) for t in times], color="grey")
graph.set_ylim(0, 32)
graph.set_xlabel("seconds after the kick")
ball, = column.plot([0], [0], "o", color="C1", markersize=9)
dot, = graph.plot([0], [0], "o", color="C1")


def draw_frame(frame):
    seconds = frame * 0.25
    ball.set_data([0], [height_now(seconds)])
    dot.set_data([seconds], [height_now(seconds)])


figure.tight_layout()
FuncAnimation(figure, draw_frame, frames=25, interval=200)
```

At 15 metres per second, the ball lands at 3 seconds. The animation
uses `max` to hold the height at zero after landing. Each frame
advances the model by a quarter of a second. We can read the time on
the graph regardless of how quickly the animation plays.

<details class="dl-answer"><summary>How much height did the camera miss?</summary>

At both 1 and 2 seconds the height is 10 metres. The top comes halfway
between the pictures. At 1.5 seconds the height is
$15(1.5)-5(1.5)^2=11.25$ metres. Even the best picture misses 1.25
metres of the climb.

Keeping one picture per second, we could start half a second later.
Which flight would we now measure more accurately?

</details>

The graph of a *quadratic*{.term} function is called a *parabola*. A
positive *coefficient*{.term} of the squared *term*{.term} gives an
upward-opening U, as in $x^2-4$. With a negative coefficient, as in
$20t-5t^2$, the parabola opens downwards.
[The top of the curve](tutorial:the-top-of-the-curve)
explores how to find the turning point.

What about a *cubic*{.term}? On the last page, three brackets made a cubic. Here
is $x^3 - 4x$, which is $x(x - 2)(x + 2)$, using `evaluate`. How many
times do you think it will cross the x-axis?

```python exec
id: drawing-a-curves-2
def cubic(x):
    """Return x cubed, take away 4x."""
    return evaluate([0, -4, 0, 1], x)


plot_rule(cubic, -3, 3)
```

The graph crosses at $-2$, 0 and 2. Each factor in $x(x-2)(x+2)$ gives
one root. A cubic can cross the x-axis up to three times. A parabola
can meet the axis twice, touch once or miss altogether.

### Your turn

The earlier `ball_height` function still uses the original speed of 20
metres per second. Try drawing the rule from $-1$ to 5. At five
seconds, would you trust the formula or the animation to tell you where
the ball is?

The formula gives an answer even before the kick. Which times belong in
the domain of the flight model?

```python exec
id: drawing-a-curves-your-turn
# Your graph here
```

## Rules with gaps, and rules that race

A game draws a new picture on the screen many times a second, and each
picture is a frame. At 50 frames a second, each frame stays on the
screen for $\frac{1000}{50} = 20$ ms. At 100 frames a second, each gets
10 ms. More frames means less time for each one. The time is
$\frac{1000}{x}$ ms, and its shape comes from $\frac{1}{x}$.

<aside class="dl-note" id="drawing-a-note-frames">

**Frames in films and games.** Cinema films have been shot at 24
frames a second since the late 1920s, when sound arrived. Many games
aim for 60, which gives the computer about 16.7 ms to draw each frame.

</aside>

What happens to $\frac{1}{x}$ at $x = 0$? The cell below asks
`plot_rule` to find out. It is meant to stop with an error.

```python exec
id: drawing-a-gaps-1
def one_over(x):
    """Return 1 divided by x."""
    return 1 / x


plot_rule(one_over, -5, 5)
```

The last line reads `ZeroDivisionError: float division by zero`. One of
the 401 inputs was `0.0`, a *float*{.term}. The rule has no value
there, so zero lies outside its domain.
[When Python says no](tutorial:when-python-says-no)
shows how to trace an error back to the line that caused it.

To draw both sides of the gap, we can make two separate calls. The
negative inputs help us explore the maths even though a game can’t
display a negative number of frames per second.

```python exec
id: drawing-a-gaps-2
plot_rule(one_over, -5, -0.1)
plot_rule(one_over, 0.1, 5)
```

Near 0, the two pieces race away, one up and one down. Far from 0, they
creep towards the x-axis and never reach it. $\frac{1}{x}$ gets small,
but it is never 0.

Now two rules that race each other: $x^2$ and $2^x$. At $x = 3$, $x^2$
is 9 and $2^3$ is 8, so $x^2$ is ahead. Which one wins by $x = 6$?
Predict, then draw.

```python exec
id: drawing-a-gaps-3
def squared(x):
    """Return x squared."""
    return x ** 2


def two_to_the(x):
    """Return 2 to the power x."""
    return 2 ** x


plot_rule(squared, 0, 6)
plot_rule(two_to_the, 0, 6)
plt.legend()
```

In this window the graphs meet at $x=2$ and $x=4$. Between the
crossings $x^2$ is ahead. At 6, the square is 36 and the exponential is
64.

A change of window can uncover another meeting. At $x=-1$ the square is
larger. At $x=0$ the exponential is larger. Where must the two curves
cross?

The rule $2^x$ also modelled the rumour in
[Doubling and halving](tutorial:doubling-and-halving#a-rumour-that-doubles).
Reflecting its graph in the line $y=x$ gives the graph of the inverse
rule, $\log_2 x$.

### Your turn

You could look for the third crossing by drawing both rules from $-1$
to 0. How closely can you match the two outputs by choosing an input
between those limits?

Or try drawing `math.log2` from 0.5 to 64. Predict what will happen if
you start at zero instead. How does the result fit with the outputs we
can get from $2^x$?

```python exec
id: drawing-a-gaps-your-turn
import math
# Your checks and graphs here
```

## What a graph shows that a table hides

Back at the telescope, we’ll take eight very brief snapshots at whole
seconds from 0 to 7. Suppose the centre of our shadow passes over the
telescope at 3.5 seconds, moving at 20 km per second. These are numbers
for our model.

At time $t$ seconds the centre’s position in kilometres is $20(t-3.5)$.
We can put that expression in place of $x$ in our original test,
$x^2-4$. Dividing by 400 makes the numbers smaller and keeps the sign
the same.

$$\frac{[20(t-3.5)]^2-4}{400}=(t-3.5)^2-0.01=t^2-7t+12.24$$

In the cell below, `x` now stands for **time in seconds**. A negative
result still means the telescope is in shadow. Which snapshots, if any,
would show the star missing?

```python exec
id: drawing-a-hides-1
def close_call(x):
    """Return x squared, take away 7x, add 12.24."""
    return evaluate([12.24, -7, 1], x)


for x in range(0, 8):
    print(x, round(close_call(x), 2))
```

All eight results are positive. The lowest readings are 0.24 at 3 and 4
seconds. The star would appear in every snapshot.

What happened between those two pictures? The first plot covers all
seven seconds. The call to `plt.figure()` starts a fresh picture so we
can focus all 401 points on the interval from 3 to 4 seconds.

```python exec
id: drawing-a-hides-2
plot_rule(close_call, 0, 7)
plt.figure()
plot_rule(close_call, 3, 4)
```

On the wider view the curve appears to touch the axis. The closer view
shows two crossings, near 3.4 and 3.6 seconds. Between them the result
is negative.

The first print statement checks both times by substitution. The second
uses `close_enough` to allow for rounding. Will Python print two exact
zeros?

```python exec
id: drawing-a-hides-3
print(close_call(3.4), close_call(3.6))
print(close_enough(close_call(3.4), 0), close_enough(close_call(3.6), 0))
```

The first line shows two tiny numbers with opposite signs. Rounding
in the calculation puts one just below zero and the other just above.
Both pass the check, so the second line prints `True True`.

The star disappears for just $3.6-3.4=0.2$ seconds. At 20
km per second the shadow moves 4 km in that time, exactly the diameter
we started with.

**Same camera, different timing.** Suppose we could repeat the
observation with the same eight snapshots. How would you time them to
catch the star disappearing?

<details class="dl-answer"><summary>One way to catch the shadow</summary>

Starting half a second later gives us a picture at 3.5 seconds. You can
try `print(close_call(3.5))` in the last cell. The result is about
$-0.01$, so the telescope is inside the shadow.

We planned that picture knowing when the centre would pass. If we knew
only that the star would disappear for 0.2 seconds, how far apart could
we safely space the snapshots? Think about what happens if two pictures
fall exactly on the edges of the shadow.

</details>

Astronomers working on
[NASA’s Lucy mission](https://www.nasa.gov/missions/lucy/watching-the-blink-of-a-star-to-size-up-asteroids-for-nasas-lucy-mission/)
timed a star’s disappearance from several places. A telescope away from
the centre line sees a shorter passage if the shadow still reaches the telescope.
Comparing timings from different locations can help reveal the shape of
an asteroid.

<details class="dl-why"><summary>Why this way?</summary>

A table lets us check individual values. A graph helps us decide where
to look next. Here we could test the time halfway between the two
lowest readings before drawing a single line.

A program can miss a crossing too. In problem 16 of the practice, even
401 points leave room for a dip between them.

</details>

## Four questions, looking back

| The question | On this page |
|---|---|
| What is named here? | A pair of coordinates places a point. The axes tell us what the numbers measure. |
| What is promised? | If the rule works at every sampled input, `plot_rule` joins the resulting points. |
| What happens when? | The camera catches the shadow only if a snapshot falls during the passage. |
| What does this space let us do? | A graph can show a formula at negative times even if the model starts at zero. |

## What we have now

| Term or tool | What it means |
|---|---|
| coordinates, $(x, y)$ | a pair of numbers that places a point: $x$ across, $y$ up |
| x-axis, y-axis, origin | the line across, the line up, and the point $(0, 0)$ where they cross |
| graph of a function | the picture of every pair $(x, f(x))$ for $x$ in the domain |
| `plot_rule(rule, low, high)` | draws straight segments through 401 sampled points |
| root | an input where the rule gives zero |
| solving from a graph | estimating an answer visually, then checking by substitution |
| linear function, $y = mx + c$ | a straight line with slope $m$ and y-intercept $c$ |
| where two graphs meet | a point where both rules give the same output for the same input |
| parabola | the graph of a quadratic: a U when the $x^2$ coefficient is positive, upside down when negative |
| a cubic's graph | turns up to twice, crosses the x-axis up to three times |
| a gap in a graph | an $x$ outside the domain, like 0 for $\frac{1}{x}$ |
| `plt.legend()`, `plt.figure()` | a key to which line is which; a new picture |

For more, the page
[Functions and their graphs](tutorial:drawing-functions), from another
course, draws more curves and reads answers from them.

After the practice, in
[Solving for x](tutorial:solving-for-x), we find where the servers'
lines meet with no picture at all.

## Where to read more

SimonDev (2022). *An In-Depth look at Lerp, Smoothstep, and Shaping
Functions.* <https://www.youtube.com/watch?v=YJB1QnEmlTs>. Game developers
draw small rules as graphs to shape movement: a straight line from one
value to another, or a curve that starts and ends slowly. About eight
minutes.
