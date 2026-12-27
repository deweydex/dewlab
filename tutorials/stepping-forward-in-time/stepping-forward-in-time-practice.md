---
title: "Time steps: simulating a falling ball, one step at a time — Practice"
practice_for: stepping-forward-in-time
year: "2026-2027"
version: 2026.12.26.1
---

# Time steps: simulating a falling ball, one step at a time — Practice

Choose a way to test a time-stepping result. You can compare
steps for the same fall, swap the order of the updates or
track the highest point of a ball thrown upwards.

The setup cell defines the two functions. In this practice,
`landing_time` also accepts an acceleration due to gravity.
You can use a positive time step and a negative acceleration
for a fall from rest.

```python exec
id: setup-1
import math
import matplotlib.pyplot as plt

def landing_time(step, gravity=-9.8):
    height = 60
    velocity = 0
    steps = 0
    while height > 0:
        height = height + velocity * step
        velocity = velocity + gravity * step
        steps = steps + 1
    return steps * step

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
```

## Predicting a step

**1.** The formula gives about 3.50 seconds. The loop
reports 5.00 with a one-second step and 3.60 with a
0.1-second step. Predict what it will print with a
0.5-second step, then compare the result with the formula.

```python exec
id: predicting-a-step-1
print(f"{landing_time(0.5):.2f}")
```

<details class="dl-answer"><summary>answer</summary>

The cell prints `4.00`. The loop takes eight half-second
steps before reporting a height at or below zero.
The result is about half a second later than the formula.

</details>

**2.** On the Moon the downward acceleration is about
1.62 m/s², roughly one sixth of the value on Earth. Predict
how the time to fall 60 metres might change. Then try
`landing_time` with a small step and the Moon's acceleration.

```python exec
id: predicting-a-step-2
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. `landing_time` takes the gravity as its second number.
2. Moon gravity pulls down, so it is negative, like `-9.8`.
3. Use a time step of 0.01 and compare the reported time with the
   Earth result of about 3.50 seconds.

**Think about:** the formula has $t^2$ in it. If gravity is six times
weaker, what happens to $t^2$, and what happens to $t$?

**Try this next:** how tall would a building on the Moon need to be for
a drop to take as long as the drop from Liberty Hall?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
print(f"{landing_time(0.01, gravity=-1.62):.2f}")
```

It prints `8.62` seconds. The formula gives about 8.61,
roughly 2.46 times the time on Earth.

For the same drop distance, reducing the acceleration
to one sixth makes $t^2$ six times as large. The time
itself increases by a factor of $\sqrt{6}$, about 2.45.

</details>

## The other order

**3.** Here is the loop with its two main lines in the other order: the
velocity changes first, and then the ball moves with the new velocity.
After 3 seconds, the formula puts the ball at $60 - 4.9 \times 3^2 =
15.9$ metres. Where does each order put it, with a time step of 1
second? Guess before you run it: which one will be too high, and which
too low?

```python exec
id: the-other-order-1
height = 60
velocity = 0
for _ in range(3):
    height = height + velocity * 1
    velocity = velocity - 9.8 * 1
print(f"first order:  {height:.1f} m")

height = 60
velocity = 0
for _ in range(3):
    velocity = velocity - 9.8 * 1
    height = height + velocity * 1
print(f"other order:  {height:.1f} m")
```

<details class="dl-answer"><summary>answer</summary>

The first order prints 30.6 metres. The ball moves with
the start-of-step velocity, when its downward speed is
smallest. Using the end-of-step velocity instead gives
1.2 metres, below the formula's height.

The formula gives their average here, 15.9 metres.
With constant acceleration, the mean of the start and
end velocities gives the exact displacement during the
step. A landing can still occur between sampled times.

</details>

**4.** Compare the update orders for a perfectly bouncy
ball over 40 seconds. In the space below, try
`bounce_heights(1 / 60, 40, 1.0)` and look at the greatest
recorded height. Then swap the height and velocity updates
in the setup cell and repeat the same call.

```python
heights = bounce_heights(1 / 60, 40, 1.0)
print(f"highest point: {max(heights):.1f} m")
```

With the first order the greatest height is 63.2 metres.
For the other order, look at the peaks after the ball has
hit the ground. Will the greatest height alone show what
happened to the bounces?

```python exec
id: the-other-order-2
```

<details class="dl-answer"><summary>answer</summary>

With velocity updated first, the greatest height rounds
to 60.0 metres. That sample comes near the start of the
fall. The rebound peaks are lower, dropping to about
58.6 metres in the latter part of the run.

For a game, compare the two paths with the bounce you want
to represent. In this example the order of the updates
changes how the peaks drift over time.

</details>

## Thrown upwards

**5.** Throw a ball straight up from the street at 15 metres per second.
How high does it go? Can you write a function `highest_point(step)`
that runs the loop and returns the greatest height the ball reaches?
Physics has a formula for this one too: the highest point is
$15^2 / (2 \times 9.8)$ metres.

```python exec
id: thrown-upwards-1
def highest_point(step):
    height = 0
    velocity = 15
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Keep a name for the greatest height so far, starting at 0.
2. Each step, move the ball and change the velocity, as before.
3. After each step, if the height is greater than the greatest so far,
   keep it. Python's `max` can do that in one line.
4. Stop when the ball is back below the street.

**Think about:** the ball starts at height 0. What does
`while height > 0` do before the first step?

**Try this next:** throw the ball at 30 metres per second instead. Does
it go twice as high?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
def highest_point(step):
    height = 0
    velocity = 15
    highest = 0
    while True:
        height = height + velocity * step
        velocity = velocity - 9.8 * step
        highest = max(highest, height)
        if height < 0:
            return highest

for step in [0.1, 0.01, 0.001]:
    print(step, round(highest_point(step), 3))
print("formula:", round(15 ** 2 / (2 * 9.8), 3))
```

For the three step sizes the loop gives 12.240, 11.555
and 11.487 metres. The formula gives 11.480 metres. The
shorter steps get closer in this comparison. The greatest
height between sample times can differ from the greatest
height the loop records.

A condition of `while height > 0` would stop the loop at
the street before the first update. The worked answer
checks the height after moving the ball.

At 30 m/s the formula gives four times the height, because
the starting speed is squared.

</details>

## From earlier pages

**6.** From [Monte Carlo simulation](tutorial:counting-darts).
Predict what the following two calls will print. Afterwards,
compare their gap from the formula with the variation you
would expect from two dart runs with different seeds.

```python exec
id: from-earlier-pages-1
print(landing_time(0.1))
print(landing_time(0.1))
```

<details class="dl-answer"><summary>answer</summary>

Both calls print `3.6`. The inputs and the arithmetic are
the same, so the two results agree. They are still about
0.10 seconds later than the formula. Averaging the two
times leaves that gap in place.

With the darts, different seeds change which points land
inside the quarter-circle. More darts can reduce the
spread across runs. For the falling ball, try changing the
time step and compare again with the formula.

</details>

**7.** From [Simulating a queue](tutorial:when-a-queue-never-clears).
That queue moved in steps of time too. This one has two chances of an
arrival each step, each with `arrival_prob` of 0.45, and a server that
clears 1 item a step. Is it stable or unstable? Answer without running
anything.

<details class="dl-answer"><summary>answer</summary>

It is stable. Average arrivals are $2 \times 0.45 = 0.9$ per step, below
the capacity of 1. The queue keeps coming back to empty, although this
close to 1 it can grow long on an unlucky run.

</details>

**8.** From [Random numbers](tutorial:leaving-it-to-chance).
Would adding `random.seed(1)` change the heights returned
by `bounce_heights`? Use the function body to explain
your answer.

<details class="dl-answer"><summary>answer</summary>

It already gives the same answer every time. A seed fixes the numbers
that `random` produces, and `bounce_heights` never asks `random` for
anything. Every step follows from the one before it by the same
arithmetic. A seed would do nothing here.

</details>

## Where to read more

braintruffle (2025). *The Code That Revolutionized Orbital Simulation.*
<https://www.youtube.com/watch?v=nCg3aXn5F3M>. Problem 4 swapped two
lines, and a ball that gained height became one that lost height. This
video shows the same swap keeping simulated planets and asteroids on
their orbits for millions of years, and explains why it works. It is 28
minutes long.

Sebastian Lague (2020). *Coding Adventure: Solar System.*
<https://www.youtube.com/watch?v=7axImc1sxa0>. It uses the time steps from
this page, with gravity pulling between planets instead of down to a
street. He builds a small solar system you can fly through. It is 12
minutes long.
