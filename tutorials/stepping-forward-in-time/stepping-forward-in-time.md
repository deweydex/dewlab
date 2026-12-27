---
title: "Time steps: simulating a falling ball, one step at a time"
year: "2026-2027"
version: 2026.12.26.1
covers:
  dropping-a-ball-from-liberty-hall:
    covers: [CMPS-LO3]
  what-one-step-does:
    covers: [CMPS-LO3]
  checking-it-against-a-formula:
    covers: [CMPS-LO7]
    touches: [CMPS-LO11]
  smaller-steps:
    covers: [CMPS-LO3, CMPS-LO13]
  a-ball-that-bounces:
    covers: [CMPS-LO13]
    touches: [CMPS-LO3]
---

# Time steps: simulating a falling ball, one step at a time

A falling ball speeds up throughout its fall. A program
can follow the motion by updating the height and velocity
at regular intervals. How much does the length of an
interval change the answer?

We'll trace one update, compare the loop with a formula,
then see what happens when the same error has several
bounces to build up.

## Dropping a ball from Liberty Hall

Imagine a ball released from rest at a height of 60 metres,
roughly the height of Liberty Hall in Dublin. We model
gravity as constant and leave out air resistance.

We take up as positive. **Velocity** tells us how fast the
ball moves and in which direction. A ball moving down at
20 metres per second has a velocity of −20 m/s.

**Acceleration** is the change in velocity per second.
Here gravity changes the velocity by −9.8 m/s in each
second, so the acceleration is −9.8 m/s². The loop below
updates the ball once per second.

```python exec
id: dropping-a-ball-from-liberty-hall-1
height = 60       # metres above the street
velocity = 0      # metres per second; the ball starts still
gravity = -9.8    # the change in velocity over one second
step = 1          # seconds

time = 0
while height > 0:
    height = height + velocity * step
    velocity = velocity + gravity * step
    time = time + step
    print(f"after {time} s: {height:.1f} m up, velocity {velocity:.1f} m/s")
```

```predict
type: choice

How long do you expect the ideal fall to take? After running the cell,
compare that estimate with the last time the loop prints.

- About 2 seconds
  - 60 metres is not very far, and gravity is strong.
- About 3 or 4 seconds
- About 6 seconds
  - 60 metres at 9.8 metres a second takes about 6 seconds.
- More than 10 seconds
```

The first line reports 60 metres after one second.
After four seconds the estimated height is still positive.
The line at five seconds shows −38.0 metres. Five seconds
is the first time the loop reports a height at or below
street level. The exact landing time is a separate question.

## What one step does

Start with the first update. The ball's velocity is 0,
so the height update adds `0 * 1`. Then the velocity
becomes −9.8 m/s. In the next step the height update
uses that value, giving 50.2 metres after two seconds.

<details class="dl-answer"><summary>What each line does</summary>

- `height = height + velocity * step` moves the ball. The signed change
  in height is `velocity * step` metres. When the velocity is negative, the height gets smaller.
- `velocity = velocity + gravity * step` changes the velocity. Gravity
  adds −9.8 metres per second for every second, so in one step it adds
  `gravity * step`.
- `time = time + step` counts the seconds.
- `while height > 0:` checks the height once per step, before the next
  step begins.

</details>

The height update uses the velocity at the start of the
step. In the model the velocity changes continuously, so
the ball already moves during the first second. The loop
uses one velocity for the whole interval.

The length of the interval is the **time step**, here one
second. Using the state at the start of an interval to
estimate the change over that interval is **Euler's method**.

You could change the starting velocity to 10 m/s upwards or
try gravity of −1.6 m/s², close to the value on the Moon.
Predict the first two height updates before you run the loop.

## Checking it against a formula

For constant gravity and a ball released from rest, we can
calculate the height at any time. After $t$ seconds, the
height in metres is

$$\text{height} = 60 - 4.9\,t^2$$

The 4.9 is half of 9.8. The ball reaches the street when the height is
0, so when $4.9\,t^2 = 60$.

```python exec
id: checking-it-against-a-formula-1
import math

landing = math.sqrt(60 / 4.9)
print(f"the formula says the ball lands after {landing:.2f} seconds")
```

The formula gives about 3.50 seconds. Both calculations
use the same assumptions about the fall, including a
constant acceleration. The formula follows that motion
continuously. The loop both approximates the height and
checks it only at the end of each step.

The graph shows the formula up to about the landing time.
The dots show the heights the loop calculates at whole
seconds, including the first negative height.

```python exec
id: checking-it-against-a-formula-2
import matplotlib.pyplot as plt

times = [t / 100 for t in range(0, 351)]
plt.plot(times, [60 - 4.9 * t * t for t in times], label="the formula")

height, velocity, time = 60, 0, 0
heights, moments = [height], [time]
while height > 0:
    height = height + velocity * 1
    velocity = velocity - 9.8 * 1
    time = time + 1
    heights.append(height)
    moments.append(time)
plt.plot(moments, heights, "o--", label="steps of 1 second")
plt.axhline(0, color="grey")
plt.xlabel("seconds")
plt.ylabel("height (m)")
plt.legend()
```

Where both are shown after release, the dots sit above
the curve. At three seconds the loop gives 30.6 metres
and the formula gives 15.9. The loop used a downward
speed that was too small for each step.

A case with a known answer helps us check the method.
Here we can measure the gap at the same time and then
see whether shorter steps reduce it.

## Smaller steps

The function runs the same loop with a positive time
step and reports the time of the first sample at or below
street level. It counts the updates, then multiplies by
the step size to get the time.

```python exec
id: smaller-steps-1
def landing_time(step):
    height = 60
    velocity = 0
    steps = 0
    while height > 0:
        height = height + velocity * step
        velocity = velocity - 9.8 * step
        steps = steps + 1
    return steps * step

print(f"{landing_time(1):.2f}")
```

```predict
type: number
tolerance: 0.05

Change the `1` in the last line to `0.1` before running. What number do you expect the modified cell to print?
```

Now we ask the same question for four time steps, each ten times shorter
than the one before.

```python exec
id: smaller-steps-2
for step in [1, 0.1, 0.01, 0.001]:
    answer = landing_time(step)
    steps_taken = round(answer / step)
    off_by = answer - landing
    print(f"step {step:<6} lands {answer:.4f} s,",
          f"off by {off_by:.4f} s, {steps_taken} steps")
```

The "off by" column subtracts the formula's landing time
from each reported time. The gaps are about 1.50, 0.10,
0.011 and 0.0007 seconds. For these four step sizes, the
gap gets much smaller as the steps get shorter.

The last column counts updates. The 0.001-second step
uses 3,500 updates. Running the same calculation again
with the same step repeats the same gap from the formula.
The gap changes when we change how we approximate the fall.

### Your turn

Choose a comparison for the space below.

- Find a step that puts the landing time within 0.001 seconds
  of the formula. Print the absolute gap using `landing` and
  check how many updates the loop used.
- Compare steps of 0.15 and 0.14 seconds. Which gives the
  smaller gap? Each loop can report only a whole number of
  its own steps, so shortening the step need not improve
  every result.

```python exec
id: smaller-steps-3
```

```hint
after: 2 unchanged runs
For the tolerance challenge, compare `abs(landing_time(step) - landing)`
with 0.001. For the other comparison, divide each landing time by its
step size to see how many updates it represents.
```

## A ball that bounces

For a bounce, the loop checks whether the new height is
below zero. It puts the ball at street level and reverses
the updated velocity. The **bounciness** sets how much of
that speed carries over. A value of 0.8 keeps four fifths.

```python exec
id: a-ball-that-bounces-1
def bounce_heights(step, seconds, bounciness):
    height = 60
    velocity = 0
    heights = []
    for _ in range(round(seconds / step)):
        height = height + velocity * step
        velocity = velocity - 9.8 * step
        if height < 0:
            height = 0
            velocity = -velocity * bounciness
        heights.append(height)
    return heights

heights = bounce_heights(0.01, 20, 0.8)
times = [i * 0.01 for i in range(len(heights))]
plt.plot(times, heights)
plt.xlabel("seconds")
plt.ylabel("height (m)")
```

With bounciness 0.8, the rebound peaks shrink. Now we'll try
1.0, which keeps the speed at a bounce. Under the ideal
model, a ball that retains its speed at the instant of
impact would return to 60 metres after each bounce.

Look for the trend in the plotted peaks. The first stored
height comes from the first update, although the plot
labels it at time zero.

```python exec
id: a-ball-that-bounces-2
heights = bounce_heights(0.1, 40, 1.0)
times = [i * 0.1 for i in range(len(heights))]
plt.plot(times, heights)
plt.axhline(60, color="grey", linestyle="--")
plt.xlabel("seconds")
plt.ylabel("height (m)")
print(f"highest point: {max(heights):.1f} m")
```

```predict
type: choice

With a time step of 0.1 seconds, what will the perfectly bouncy ball do
over 40 seconds?

- Climb to 60 metres again after every bounce
  - Nothing in the model adds speed or takes it away.
- Climb a little less high after each bounce
  - Every simulation loses a little on each step.
- Climb a little higher after each bounce
```

The plot's rebound peaks climb from about 65.3 to 80.4
metres. The cell prints the highest recorded height during
the run, about 80.4 metres. The ball is lower at the final
sample.

The loop checks for a bounce after updating both height
and velocity. On the way down it can detect the crossing
late and reverse a velocity with too much downward speed.
On the way up it uses the larger velocity from the start
of each step. The two effects can make successive peaks
higher in this run.

### Your turn

Can you find a time step whose highest recorded height
over 40 seconds is at most 61 metres? Compare the cost in
updates with the step that gave a landing time within
0.001 seconds.

```python exec
id: a-ball-that-bounces-3
heights = bounce_heights(0.1, 40, 1.0)
print(f"highest point: {max(heights):.1f} m")
```

```hint
after: 2 unchanged runs
Which number in the first line is the time step? Try making it ten times
shorter, and then ten times shorter again. How many steps is 40 seconds
at each one?
```

## Looking back

The falling ball gives us two ways to check the simulation.
We can compare a sampled height with the formula at the
same time, or compare the time each calculation gives for
a landing. The bounce adds a longer check across several
updates and impacts.

For a further challenge, model air resistance as an
acceleration that opposes the motion. One choice is
`-drag * velocity`, so for downward motion the drag term
is positive. Treat `drag` as a rate per second and multiply
the combined acceleration by `step` for the velocity update.
Compare the landing time with and without drag. You could
also look for the velocity where the two accelerations
cancel, even if this short fall ends before reaching it.

```python challenge
# A falling ball with air. The model: each step, the air removes a
# small fraction of the velocity. drag is not used yet: where in the
# loop does it belong?
height = 60
velocity = 0
gravity = -9.8
drag = 0.1
step = 0.01

time = 0
while height > 0:
    height = height + velocity * step
    velocity = velocity + gravity * step
    time = time + step
print(f"lands after {time:.2f} s, at {velocity:.1f} m/s")
```

## Where to read more

Fiedler, G. (2004). *Integration Basics.* Gaffer On Games.
<https://gafferongames.com/post/integration_basics/>. A game programmer
explains the step on this page, the error in it, and the small change
most games make to it. It is written for programmers, not
mathematicians.

MinuteLabs.io (2020). *Let's Build a Physics Simulation (PONG: Part 1).*
<https://www.youtube.com/watch?v=gNA6HKRWAI0>. Jasper Palfree builds a
moving ball in JavaScript from nothing, then makes it bounce off the
walls of the screen. It is the same stepping forward in time as this
page, drawn sixty times a second. It is 41 minutes long.

Sebastian Lague (2023). *Coding Adventure: Simulating Fluids.*
<https://www.youtube.com/watch?v=rSKMYc1CQHE>. His simulation starts
with one particle falling and bouncing inside a box, one time step at a
time. Then he adds thousands more, and a few rules about how they push
on each other, until they move like water. It is 48 minutes long.

Patrick J (2010). *Euler's Method for Differential Equations: The Basic
Idea.* <https://www.youtube.com/watch?v=RGtCw5E7gBc>. It shows the same
method on paper, for a reader who wants the mathematics behind it. It is
12 minutes long.
