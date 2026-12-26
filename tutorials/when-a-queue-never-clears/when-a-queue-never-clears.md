---
title: "Simulating a queue: how busy is too busy?"
year: "2026-2027"
version: 2026.12.26.1
covers:
  arrivals-you-cannot-predict-one-at-a-time:
    covers: [CMPS-LO6]
  timing-every-wait:
    covers: [CMPS-LO6]
  the-hockey-stick:
    covers: [CMPS-LO6]
    touches: [CMPS-LO3]
  past-full-a-queue-that-never-clears:
    covers: [CMPS-LO6]
  is-this-a-good-model-of-a-real-queue:
    touches: [CMPS-LO3]
worlds:
  living-systems: A cleaning station on a coral reef, where fish wait their turn with a cleaner wrasse.
  queues-and-crowds: The check-in desk at a spaceport, on the morning rush.
  spread: A clinic during an outbreak, where patients wait to see the doctor.
  space-and-physics: A meteor camera, whose pictures wait for the computer to check them.
---

# Simulating a queue: how busy is too busy?

A check-in desk can serve one passenger per step. If fewer
than one passenger arrives per step on average, can there
still be a long wait? Two passengers might arrive together
and one will have to wait for the next step.

We'll model arrivals and service, then use the results to
compare waits. The final experiment keeps the expected
arrivals per step the same and changes how they bunch together.

## Arrivals you cannot predict, one at a time

We split time into steps. In each step, we check twice whether something
new has arrived, like flipping a coin twice. Then we count how many times
the answer was yes. So each step brings 0, 1 or 2 new arrivals.

The function below does this with a short form we have not used much
yet. `sum(1 for _ in range(2) if random.random() < arrival_prob)` works
like a list comprehension from
[Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids). It
makes a 1 for each of the two checks that gives yes, and `sum` adds
up the 1s.

```python exec
id: arrivals-you-cannot-predict-one-at-a-time-1
import random

random.seed(1)

def arrivals_this_step(arrival_prob):
    """0, 1, or 2 new arrivals, checked as two independent chances."""
    return sum(1 for _ in range(2) if random.random() < arrival_prob)

print([arrivals_this_step(0.3) for _ in range(10)])
```

`arrival_prob` is the chance that one check gives an arrival.
Each step has two checks, so the model expects
`2 * arrival_prob` arrivals per step. For example, a chance of
0.3 per check gives 0.6 arrivals per step on average.

The **server** is whatever handles the arrivals, such as a
check-in desk. Its `service_capacity` is the maximum number
of items it can serve in one step.

## Timing every wait

The queue holds arrival steps, oldest first. At each step
the code adds new arrivals and then serves as many items
as it can from the front. An arrival served straight away
has a wait of zero.

The function records a wait when the item is served.
The list can leave out people who arrived before the end
of the run and are still waiting.

```python exec
id: timing-every-wait-1
def simulate_waits(steps, arrival_prob, service_capacity):
    """The wait of every item served, in steps, in the order they were served."""
    queue = []    # the step each waiting item arrived, oldest first
    waits = []
    for step in range(steps):
        for _ in range(arrivals_this_step(arrival_prob)):
            queue.append(step)
        for _ in range(min(len(queue), service_capacity)):
            waits.append(step - queue.pop(0))
    return waits


random.seed(1)
waits = simulate_waits(200, arrival_prob=0.3, service_capacity=1)
print(len(waits), "served")
print("average wait:", round(sum(waits) / len(waits), 2), "steps")
print("longest wait:", max(waits), "steps")
```

Try changing `arrival_prob` from 0.3 to 0.45 while keeping
the seed. Compare the number served, the average wait and
the longest wait. In the second run, 188 arrive and 185
are served. Whose waits are missing from the summary?

<details class="dl-answer"><summary>What each line does</summary>

1. `queue` holds the step at which each waiting item arrived. The
   oldest is at the front, at position 0.
2. For each arrival in this step, `queue.append(step)` adds its arrival
   step to the back.
3. `min(len(queue), service_capacity)` is how many the server takes: as
   many as it can, but never more than are waiting.
4. `queue.pop(0)` removes the item at the front, the one that has waited
   longest, and returns its arrival step.
5. `step - queue.pop(0)` is that item's wait. An item served in the step
   it arrived waited 0 steps.

</details>

To check the missing count, reset the seed to 1 in the first
cell, use `arrivals_this_step(0.45)` once per step for 200
steps and add the arrivals. Subtract the number served.
Resetting the seed reproduces the same arrival checks.

The cells use **utilisation** for the following ratio.

$$u = \frac{\text{expected arrivals per step}}{\text{service capacity}}$$

With capacity 1 and `arrival_prob=0.3`, the ratio is 0.6.
In a long, stable run with one server, this is also the
fraction of steps in which the server is busy. The ratio
describes the **offered load**, so it can exceed 1 when
more work arrives than the server can handle.

## The hockey stick

At load 0.6, the mean wait in a 20,000-step run is about
0.4 steps. The next cell uses load 0.9. Before running it,
make an estimate of the number the cell will print. You
can use load 0.6 as a comparison.

```python exec
id: the-hockey-stick-1
random.seed(1)
waits = simulate_waits(20000, arrival_prob=0.45, service_capacity=1)
print(round(sum(waits) / len(waits), 1))
```

```predict
type: number
tolerance: 0.5

What will the average wait be, in steps, to one decimal place?
```

The cell prints 2.3 steps, more than five times the wait at
load 0.6. The next cell samples ten loads, keeping the seed
and the capacity the same. Each point summarises the waits
of items served in that run.

```python exec
id: the-hockey-stick-2
import matplotlib.pyplot as plt

busy_levels = [0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.93, 0.95, 0.97, 0.98]
average_waits = []
for busy in busy_levels:
    random.seed(1)
    waits = simulate_waits(20000, arrival_prob=busy / 2, service_capacity=1)
    average_waits.append(sum(waits) / len(waits))
    print(f"{busy:.2f} busy: average wait {average_waits[-1]:.2f} steps")

plt.plot(busy_levels, average_waits, marker="o")
plt.xlabel("utilisation")
plt.ylabel("average wait (steps)")
```

The mean wait is about one step at load 0.8, 2.3 at 0.9 and
11.3 at 0.98. The steep turn in the curve gives this graph
its name, the **hockey stick**.

When the load is low, a burst of arrivals is usually followed
by enough spare service to clear the queue. Near capacity,
bursts still come and spare service is scarce. The backlog
can last much longer.

For two independent arrival checks per step, capacity 1
and $u < 1$, the long-run mean wait per arrival is
$u/[4(1-u)]$ steps. The formula gives 2.25 steps at 0.9 and
12.25 at 0.98. Our seeded runs give about 2.27 and 11.27.
A finite run starts empty and can finish with people still
waiting. A different set of arrivals can also change the mean.

## Past full: a queue that never clears

What happens at 100% busy, or more? At `arrival_prob=0.6`, on average
1.2 items arrive each step, and the server can clear 1.

```python exec
id: past-full-a-queue-that-never-clears-1
random.seed(1)
waits = simulate_waits(2000, arrival_prob=0.6, service_capacity=1)

plt.figure()
plt.plot(waits, linewidth=0.8)
plt.xlabel("item, in the order served")
plt.ylabel("wait (steps)")
print("wait of item 100: ", waits[99])
print("wait of item 1000:", waits[999])
print("wait of the last: ", waits[-1])
```

The 100th item waits 24 steps, the 1,000th waits 159 and the
last served waits 331. The graph starts at index 0 for the
first item served. Try looking at `waits[3:5]`. The fourth
wait is 1 and the fifth is 0. Individual waits can fall
while the backlog grows overall.

The 2,000 steps contain 2,398 arrivals with this seed.
Exactly 2,000 are served, leaving 398 in the queue. The
last value in `waits` belongs to the last item served.
The 398 still queued have yet to finish waiting.

Below load 1, this one-server model has a steady long-run
distribution of waits. Above 1, more work arrives on average
than the server can clear. At load 1 the random arrivals
can still bring the queue back to empty, yet there is no
steady long-run distribution of queue sizes. The lab bench
lets you compare two run lengths at that boundary.

## Is this a good model of a real queue?

A family can arrive at a desk together. The original model
allows at most two arrivals per step. The next cell tries
groups of 2, 4 and 8. It changes the chance of a group so
the expected arrivals stay at 0.9 per step in every case.

```python exec
id: is-this-a-good-model-of-a-real-queue-1
def simulate_group_waits(steps, group_prob, group_size, service_capacity):
    """Like simulate_waits, but people arrive in groups of group_size."""
    queue = []
    waits = []
    for step in range(steps):
        if random.random() < group_prob:
            for _ in range(group_size):
                queue.append(step)
        for _ in range(min(len(queue), service_capacity)):
            waits.append(step - queue.pop(0))
    return waits


for group_size in [2, 4, 8]:
    random.seed(1)
    waits = simulate_group_waits(20000, 0.9 / group_size, group_size, service_capacity=1)
    print(f"groups of {group_size}: average wait {sum(waits) / len(waits):.2f} steps")
```

The observed mean waits are about 4.6, 16.96 and 42.63
steps for groups of 2, 4 and 8. The same load gave about
2.27 with two separate arrival checks. More of the arrivals
come together in the group model, so several people may
have to wait even when the previous queue was empty.

Think of a queue you know. Would the estimate need to
allow for a busy time of day, different service times or
people leaving? Choose one change and explain which
assumption of the model it would replace.

## Your world

Choose a world and write `mean_wait(arrival_prob,
service_capacity, seed)`. Run the simulation for 20,000
steps with the supplied seed. Return the mean of the waits
for items served by then. The comparisons use settings
that produce at least one completed wait.

<div class="dl-world" data-world="living-systems">

On a coral reef, fish queue at a cleaning station, where a small cleaner
wrasse eats the parasites off them. The wrasse cleans one fish a step,
and at the moment the fish arrive with `arrival_prob=0.4`. If more fish
come to the reef and `arrival_prob` rises to `0.48`, how much longer do
they wait?

```python exec
id: your-world-1--living-systems
def mean_wait(arrival_prob, service_capacity, seed=1):
    """The average wait over 20,000 steps, under a stated seed."""
    # Your code here.
```

```hint
Call `random.seed(seed)` first, so the run can be repeated. Then
`simulate_waits(20000, arrival_prob, service_capacity)`, and the average
of the list it returns.
```

```inputs
round(mean_wait(0.4, 1), 2)
round(mean_wait(0.48, 1), 2)
round(mean_wait(0.48, 1, seed=2), 2)
```

```solution
def mean_wait(arrival_prob, service_capacity, seed=1):
    """The average wait over 20,000 steps, under a stated seed."""
    random.seed(seed)
    waits = simulate_waits(20000, arrival_prob, service_capacity)
    return sum(waits) / len(waits)
---
At load 0.8 the mean wait is 0.99 steps. At load 0.96
it rises to 5.58 steps. Keep the higher load and try seed 2.
The mean changes to 5.47 because the fish arrive at different
steps, even though the expected arrivals per step stay the same.
```

</div>

<div class="dl-world" data-world="queues-and-crowds">

At a spaceport, one check-in desk checks in one passenger a step. On the
morning rush, passengers arrive with `arrival_prob=0.47`. How long do
they wait? What if a second desk opens?

```python exec
id: your-world-1--queues-and-crowds
def mean_wait(arrival_prob, service_capacity, seed=1):
    """The average wait over 20,000 steps, under a stated seed."""
    # Your code here.
```

```hint
Call `random.seed(seed)` first, so the run can be repeated. Then
`simulate_waits(20000, arrival_prob, service_capacity)`, and the average
of the list it returns.
```

```inputs
round(mean_wait(0.47, 1), 2)
round(mean_wait(0.47, 2), 2)
round(mean_wait(0.3, 1), 2)
```

```solution
def mean_wait(arrival_prob, service_capacity, seed=1):
    """The average wait over 20,000 steps, under a stated seed."""
    random.seed(seed)
    waits = simulate_waits(20000, arrival_prob, service_capacity)
    return sum(waits) / len(waits)
---
With one desk the mean is 3.79 steps. With two desks every
passenger is served in the step they arrive. Our model caps
arrivals at two per step and two desks clear both. Compare
this assumption with the earlier group model. With a group
of four, how many would still be waiting after that step?
```

</div>

<div class="dl-world" data-world="spread">

During an outbreak, patients arrive at a clinic with `arrival_prob=0.45`,
and one doctor sees one patient a step. At the peak of the outbreak,
`arrival_prob` rises to `0.49`. How long do patients wait, before and at
the peak?

```python exec
id: your-world-1--spread
def mean_wait(arrival_prob, service_capacity, seed=1):
    """The average wait over 20,000 steps, under a stated seed."""
    # Your code here.
```

```hint
Call `random.seed(seed)` first, so the run can be repeated. Then
`simulate_waits(20000, arrival_prob, service_capacity)`, and the average
of the list it returns.
```

```inputs
round(mean_wait(0.45, 1), 2)
round(mean_wait(0.49, 1), 2)
round(mean_wait(0.49, 2), 2)
```

```solution
def mean_wait(arrival_prob, service_capacity, seed=1):
    """The average wait over 20,000 steps, under a stated seed."""
    random.seed(seed)
    waits = simulate_waits(20000, arrival_prob, service_capacity)
    return sum(waits) / len(waits)
---
The mean wait rises from 2.27 to 11.27 steps with seed 1.
The runs each use a fixed arrival probability. To represent
a clinic where the arrival rate changes during the day, we
would need to decide how that probability changes over time.
The third row keeps the seed and higher arrival probability
and doubles the capacity, bringing the modelled wait to zero.
```

</div>

<div class="dl-world" data-world="space-and-physics">

A camera flags pictures of the night sky for checking.
A computer checks one picture per step. In our model,
`arrival_prob` is 0.3 on an ordinary night and 0.49
during a meteor shower. Compare the time a flagged
picture spends in the queue.

```python exec
id: your-world-1--space-and-physics
def mean_wait(arrival_prob, service_capacity, seed=1):
    """The average wait over 20,000 steps, under a stated seed."""
    # Your code here.
```

```hint
Call `random.seed(seed)` first, so the run can be repeated. Then
`simulate_waits(20000, arrival_prob, service_capacity)`, and the average
of the list it returns.
```

```inputs
round(mean_wait(0.3, 1), 2)
round(mean_wait(0.49, 1), 2)
round(mean_wait(0.49, 1, seed=2), 2)
```

```solution
def mean_wait(arrival_prob, service_capacity, seed=1):
    """The average wait over 20,000 steps, under a stated seed."""
    random.seed(seed)
    waits = simulate_waits(20000, arrival_prob, service_capacity)
    return sum(waits) / len(waits)
---
The means are 0.40 steps on the ordinary night and 11.27
on the shower night with seed 1. Seed 2 gives 10.32 at the
higher rate. You could keep the seed and compare the longest
wait as well as the mean. A queue of images can affect an
alert that needs to be sent promptly.
```

</div>

## Lab bench

The lab bench plots individual waits in service order.
The printed mean and maximum use the same list. For these
summaries, choose a positive capacity and a run with at
least one item served.

```python exec
id: lab-bench-1
STEPS = 5000             # how long the run lasts
ARRIVAL_PROB = 0.45      # the chance of an arrival, at each of the two checks
SERVICE_CAPACITY = 1     # the most the server clears in one step
SEED = 1                 # change it for another run

random.seed(SEED)
waits = simulate_waits(STEPS, ARRIVAL_PROB, SERVICE_CAPACITY)
print(f"utilisation:  {2 * ARRIVAL_PROB / SERVICE_CAPACITY:.2f}")
print(f"served:       {len(waits)}")
print(f"average wait: {sum(waits) / len(waits):.2f} steps")
print(f"longest wait: {max(waits)} steps")

plt.figure()
plt.plot(waits, linewidth=0.6)
plt.xlabel("item, in the order served")
plt.ylabel("wait (steps)")
```

Choose an investigation.

1. With capacity 1 and seed 1, compare loads 0.6 and 0.9.
   Both runs use the same random draws. Compare the means,
   then check the fourth wait in each. New arrivals can
   change which person is fourth.
2. Keep the settings and try five seeds. Compare the means
   across seeds, then see how the spread changes with a
   longer run.
3. Try capacity 2 with `ARRIVAL_PROB = 0.9`. Explain the
   zero wait from the maximum arrivals in a step.
4. Use capacity 1 and `ARRIVAL_PROB = 0.5`. Compare 1,000
   and 10,000 steps. The mean rises in this seeded run,
   but the last served item in the longer run waits less.
   Find both last waits in the graph or print `waits[-1]`.

## Where to read more

Kendall, D. G. (1953). *Stochastic Processes Occurring in the Theory of
Queues and their Analysis by the Method of the Imbedded Markov Chain.*
The Annals of Mathematical Statistics, 24(3), 338–354. This paper
started queueing theory as its own field of mathematics. It is much more
formal than this tutorial's simple step-by-step count, but it asks
the same questions.

Harchol-Balter, M. (2013). *Performance Modeling and Design of Computer
Systems: Queueing Theory in Action*. Cambridge University Press. This
textbook is about computing, not queueing theory for its own sake. Its
early chapters explain why a server near full capacity makes everyone
wait, for the print-queue and request-queue examples this tutorial
opened with.

engineerguy (2010). *Why the other line is likely to move faster.*
<https://www.youtube.com/watch?v=F5Ri_HhziI0>. Bill Hammack explains
queueing theory, which started with telephone calls in Copenhagen, and how
a shop can arrange its lines so that people wait less. The video is four
minutes long.
