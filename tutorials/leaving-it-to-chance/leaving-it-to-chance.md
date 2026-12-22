---
title: "Random numbers: pseudo-random numbers and seeds"
year: "2026-2027"
version: 2026.12.22.1
covers:
  asking-the-machine-for-a-number:
    covers: [CMPS-LO2]
  the-same-numbers-twice:
    covers: [CMPS-LO2]
  what-random-is-good-enough-for:
    covers: [CMPS-LO2]
    touches: [CMPS-LO3]
  choosing-from-a-list:
    covers: [CMPS-LO2]
worlds:
  living-systems: A diver's survey of the fish on a coral reef.
  queues-and-crowds: The orders at a busy café.
  spread: A rumour, passed from person to person.
  space-and-physics: A speck of dust, knocked left and right at random.
---

# Random numbers: pseudo-random numbers and seeds

A café opens a second till to shorten the queue. In a simulation,
the wait drops. Did the extra till help, or did fewer customers
arrive on the second run?

We could try both arrangements with exactly the same arrivals.
Let's explore how Python can give us a fresh sequence of random
choices and how we can replay a sequence worth investigating.

## Asking the machine for a number

Python comes with a module called `random`. The first line
makes the module available. The second asks for one number.

```python exec
id: asking-the-machine-for-a-number-1
import random

print(random.random())
```

Try a few runs. Each call to `random.random()` gives a number
from 0 up to, but never reaching, 1. Zero is possible. So is
a repeat, though you're unlikely to see one here.

For a die roll we want a whole number. For a coin toss we might
prefer a word. Which of the next three calls would suit each job?

```python exec
id: asking-the-machine-for-a-number-2
import random

print("a dice roll:      ", random.randint(1, 6))
print("a number 0 to 100:", random.uniform(0, 100))
print("heads or tails:   ", random.choice(["heads", "tails"]))
```

| Function | Possible results |
|---|---|
| `random.randint(1, 6)` | A whole number from 1 to 6, including both ends |
| `random.uniform(0, 100)` | A floating-point number, such as `42.7`, in the range 0 to 100 |
| `random.choice(["heads", "tails"])` | One of the two words |

### Your turn

Can you simulate a roll of two dice and print the total?
You could print both rolls alongside the sum to check your work.

One shortcut might be to ask for `random.randint(2, 12)`.
Would a total of 7 have the same chance with both methods?
You can test the idea at the lab bench below.

```python exec
id: asking-the-machine-for-a-number-3
hint: Call randint twice and add the results. Storing each roll in its own variable makes the total easier to read afterwards.
```

## The same numbers twice

Here are five rolls in a [list comprehension](tutorial:comprehensions-and-grids).
The loop runs five times. We use `_` as the loop variable because
we don't need the numbers from `range(5)`.

There's one new line. Before changing `random.seed(42)`, try
running the whole cell twice.

```python exec
id: the-same-numbers-twice-1
import random

random.seed(42)
print([random.randint(1, 6) for _ in range(5)])
```

With 42 we get `[6, 1, 1, 6, 3]` on both runs. What would
you expect if we moved the `random.seed(42)` line inside a loop,
just before every roll?

### Your turn

Can you find a seed that makes the first roll a 1? Once you
have a candidate, try printing the next four rolls as well.
For five rolls from one seed, set the seed once before rolling.

```python exec
id: the-same-numbers-twice-2
hint: You could loop over candidate seeds. For each seed, call random.seed(seed) once, then print the seed and the first roll together.
```

Python calculates a sequence of numbers. The **seed** sets
the starting point for the calculation. Each draw moves the
generator on, ready for the next draw. Numbers produced by
a calculation like this are called **pseudo-random**.

Setting the seed to 42 before *every* roll takes us back to
the first roll each time. We'd get five sixes. If we leave
out the seed line altogether, the generator carries on from
where the last draw left off.

## What random is good enough for

Back at the café, we could generate a morning's arrival times
once and save the list. We can then use the same arrivals for the
one-till and two-till simulations. We'll explore arrivals in
[Simulating a queue](tutorial:when-a-queue-never-clears).

Another way to replay the morning is to record the seed.
For the same sequence, we also need the same random calls in
the same order, with the same inputs and Python environment.
One extra draw along the way can change all the later arrivals.

Being able to repeat an experiment and check the result is
called **reproducibility**. In the next cell, which earlier
line should the last three rolls match?

```python exec
id: what-random-is-good-enough-for-1
import random

def one_experiment(seed):
    """Roll three dice under a stated seed, so the run can be repeated."""
    random.seed(seed)
    return [random.randint(1, 6) for _ in range(3)]

for seed in [1, 2, 3]:
    print(f"seed {seed}: {one_experiment(seed)}")

print("seed 2, again:", one_experiment(2))
```

The two runs with seed 2 both give `[1, 1, 1]`. For a longer
run, we can compare the results on a graph.

After each roll, `running_mean` divides the total so far by
the number of rolls. For example, a 3 followed by a 2 gives
a **running mean** of 3 after one roll and 2.5 after two.

The next cell plots three runs of 2,000 rolls. We use seed 7
twice and seed 8 once. How many different paths do you expect
to see?

```python exec
id: what-random-is-good-enough-for-3
import random
import matplotlib.pyplot as plt

def running_mean(seed, rolls):
    """The average roll so far, after each of `rolls` dice."""
    random.seed(seed)
    total = 0
    averages = []
    for count in range(1, rolls + 1):
        total = total + random.randint(1, 6)
        averages.append(total / count)
    return averages

rolls = 2000
plt.plot(running_mean(7, rolls), linewidth=1.6, label="seed 7")
plt.plot(running_mean(7, rolls), linewidth=1.6, linestyle="--",
         label="seed 7, again")
plt.plot(running_mean(8, rolls), linewidth=0.9, label="seed 8")
plt.axhline(3.5, color="grey", linestyle=":", label="3.5")
plt.ylim(2.5, 4.5)
plt.xlabel("dice rolled")
plt.ylabel("average so far")
plt.legend()
```

The solid and dashed lines for seed 7 follow exactly the same
path. Seed 8 gives a different path. The graph starts counting
positions at 0, so the first point represents one roll. The
vertical scale starts at 2.5, hiding the first value for seed 8.

The dotted line marks **3.5**, the mean of the six equally likely
faces. No single roll can give 3.5. Over many rolls we expect
the average to get close, though an extra roll can take us
further away.

To check where the lines finish, you can add
`print(running_mean(7, rolls)[-1])` and try 8 in place of 7.
After 2,000 rolls the averages are 3.4045 and 3.513. Changing
the seed can change the final average as well as the path.

For a password reset link, we need a value someone else can't
predict. Python provides `secrets` for that job. We'll use
`random` for simulations we want to replay.

### Your turn

Can you make two matching lists of five numbers using
`random.random()`? Start each list with `random.seed(7)` and
compare the lists with `==`.

For a further test, take one extra draw just after the second
seed line, before building the second list. Which four numbers
would you expect the lists to share?

```python exec
id: what-random-is-good-enough-for-2
```

## Choosing from a list

Suppose we want a week's weather for a simulation. We can
choose a description for each day from a list.

```python exec
id: choosing-from-a-list-1
import random
random.seed(0)

weather = ["sunny", "cloudy", "rain"]

print("one day: ", random.choice(weather))
print("a week:  ", [random.choice(weather) for _ in range(7)])
```

Each position in `weather` has the same chance. Our model
gives rain a one-in-three chance every day, whatever happened
yesterday. The week starts with a fresh draw after the single
day printed on the first line.

Now imagine drawing four cards from a deck of five. We can
put each card back or keep the cards in our hand. Where would
you expect a repeat to be possible?

```python exec
id: choosing-from-a-list-2
import random
random.seed(3)

deck = ["A", "K", "Q", "J", "10"]

print("with replacement:   ", random.choices(deck, k=4))
print("without replacement:", random.sample(deck, k=4))
```

The first hand contains two kings. With `random.choices`,
each card is available again on the next draw. We call this
drawing **with replacement**.

`random.sample` draws **without replacement**. Each position
in the list can be chosen only once. Our deck has one king,
so a hand from `sample` can have at most one king.

Neither function changes `deck`. You could add a second `"K"`
to the list. Could a hand from `sample` now contain two kings?

### Your turn

Seven different names go into a prize draw. We'd like five
winners, with no one winning twice. Which function fits the
draw? Try printing your five winners and checking for repeats.

```python exec
id: choosing-from-a-list-3
hint: Would a winning name go back into the draw? If your list is called drawn, compare len(drawn) with len(set(drawn)). A set keeps only one copy of each name.
names = ["Aoife", "Brendan", "Ciara", "Dara", "Eimear", "Fionn", "Gráinne"]
```

## Your world

Choose a setting to explore. For each function, call
`random.seed(seed)` once at the start. You can compare your results
with the worked answer, then try changing the seed or the size
of the experiment.

<div class="dl-world" data-world="living-systems">

How much could two short surveys of the same reef differ?
In our model each sighting has the same chances. The **weights**
`[60, 30, 10]` give damselfish 60 chances in 100, wrasse 30
and parrotfish 10.

Can you write `survey(fish, seed)` to draw `fish` sightings
with `random.choices` and return the number of parrotfish?
For the comparison, list the species in the order shown.

```python exec
id: your-world-1--living-systems
import random


def survey(fish, seed):
    """How many parrotfish, in a survey of this many fish."""
    # Your code here.
```

```hint
Try `random.choices` with the list of species, `weights=[60, 30, 10]`
and `k=fish`. How could `.count("parrotfish")` help with the result?
```

```inputs
survey(20, 1)
survey(20, 2)
survey(2000, 1)
```

```solution
import random


def survey(fish, seed):
    """How many parrotfish, in a survey of this many fish."""
    random.seed(seed)
    seen = random.choices(["damselfish", "wrasse", "parrotfish"], weights=[60, 30, 10], k=fish)
    return seen.count("parrotfish")
---
In 20 sightings we get 2 parrotfish with seed 1 and 4 with
seed 2. The surveys suggest 10% and 20% even though the
model gives each sighting a 10% chance of a parrotfish.

With seed 1 we get 198 in 2,000 sightings, or 9.9%. What
could you learn by repeating the longer survey with seed 2?
```

</div>

<div class="dl-world" data-world="queues-and-crowds">

A café expects half the orders to be coffee. Should we plan
for exactly 15 coffees in the next 30 orders?

For each order, `random.choices` can pick `"coffee"`, `"tea"`
or `"hot chocolate"` with weights `[5, 3, 2]`. Coffee has
5 chances in 10, tea has 3 and hot chocolate has 2.

Can you write `orders(customers, seed)` to draw one drink per
customer and return a dictionary with a count for each drink?
Keep all three keys even when a count is zero.

```python exec
id: your-world-1--queues-and-crowds
import random


def orders(customers, seed):
    """How many of each drink, for this many customers."""
    # Your code here.
```

```hint
Use `k=customers` to draw one order per customer. You can loop
over the three possible drinks and use `.count()` on the list
of orders. Which list should supply the dictionary keys?
```

```inputs
orders(30, 1)
orders(30, 2)
orders(1000, 1)["coffee"]
```

```solution
import random


def orders(customers, seed):
    """How many of each drink, for this many customers."""
    random.seed(seed)
    drinks = random.choices(["coffee", "tea", "hot chocolate"], weights=[5, 3, 2], k=customers)
    return {drink: drinks.count(drink) for drink in ["coffee", "tea", "hot chocolate"]}
---
Of the first 30 customers, 19 order coffee with seed 1 and
15 with seed 2. If the café had enough supplies for just
15 coffees, how many orders would go unfilled in each run?

With seed 1, coffee accounts for 473 of 1,000 orders.
You could try `orders(1, 1)` to check the two zero counts.
```

</div>

<div class="dl-world" data-world="spread">

How quickly could a rumour reach a whole group? Number the
people from 0 to `people - 1`. Only person 0 knows the rumour
at the start.

Each morning, everyone who already knows the rumour picks
a number at random from the whole group and passes the rumour
to the person with that number. A sender can pick their own
number, and several senders can pick the same listener. New
listeners wait until the following morning to pass the rumour on.

Can you write `days_to_spread(people, seed)` to return how many
days pass before everyone knows? Assume at least one person.

```python exec
id: your-world-1--spread
import random


def days_to_spread(people, seed):
    """Days until all of `people` know the rumour, starting from person 0."""
    # Your code here.
```

```hint
Start with `knows = {0}`. For each person in `knows`, draw
one number with `random.choice(range(people))`. Collect all
the numbers for the day before updating the set. When will
`len(knows)` equal `people`?
```

```inputs
days_to_spread(30, 1)
days_to_spread(30, 2)
days_to_spread(300, 1)
```

```solution
import random


def days_to_spread(people, seed):
    """Days until all of `people` know the rumour, starting from person 0."""
    random.seed(seed)
    knows = {0}
    days = 0
    while len(knows) < people:
        told = [random.choice(range(people)) for _ in knows]
        knows.update(told)
        days += 1
    return days
---
For 30 people the rumour takes 9 days with seed 1 and 11
with seed 2. For 300 people, seed 1 gives 14 days.

The number who know can at most double in a day. As the group
hearing the rumour grows, more messages reach people who
already know. How many days would you expect for a group of one?
```

</div>

<div class="dl-world" data-world="space-and-physics">

Could a speck of dust finish closer to home after a longer
walk? Our speck starts at 0 on a line. Each knock moves the
speck one step left (−1) or right (+1), with equal chances.

Can you write `walk(steps, seed)` to choose each step with
`random.choice([-1, 1])` and return the final position?
A negative result means the speck finished to the left.

```python exec
id: your-world-1--space-and-physics
import random


def walk(steps, seed):
    """Where the speck ends, after this many random steps of -1 or +1."""
    # Your code here.
```

```hint
Start at `position = 0`. Each step, add `random.choice([-1, 1])`.
```

```inputs
walk(100, 1)
walk(100, 2)
walk(10000, 1)
```

```solution
import random


def walk(steps, seed):
    """Where the speck ends, after this many random steps of -1 or +1."""
    random.seed(seed)
    position = 0
    for _ in range(steps):
        position += random.choice([-1, 1])
    return position
---
After 100 steps the speck finishes at 8 with seed 1 and at
0 with seed 2. Try `walk(200, 1)`. The same first 100 steps
now lead into another 100, and the speck finishes at 2.

After 10,000 steps with seed 1 the position is −110, a distance
of 110 from home. To compare distances across several seeds,
you could use `abs(walk(100, seed))` and repeat with 10,000
steps. Why might averaging the signed positions hide how far
the speck finishes from home?

For a further challenge, square each final position, take
the mean of the squares and then take the square root. Over
many runs, this **root mean square** distance should be close
to the square root of the number of steps. That's 10 for 100
steps and 100 for 10,000.
```

</div>

## Lab bench

A fair die can give a surprisingly uneven bar chart. The
cell prints the count for each face from 1 to `SIDES`, then
draws a bar for each count. You can change the seed, the
number of rolls or the number of faces.

```python exec
id: lab-bench-1
import random
import matplotlib.pyplot as plt

SEED = 42       # change it for another run
ROLLS = 1000    # how many times to roll
SIDES = 6       # the number of faces on the die

random.seed(SEED)
rolls = [random.randint(1, SIDES) for _ in range(ROLLS)]
counts = [rolls.count(face) for face in range(1, SIDES + 1)]
print(counts)

plt.bar(range(1, SIDES + 1), counts)
plt.xlabel("face")
plt.ylabel("times rolled")
```

Which question would you like to try? You could also use
the cell to investigate a pattern you noticed in your own rolls.

1. With seed 42, compare 60 rolls with 60,000. Find the gap
   between the highest and lowest counts. Now divide each gap
   by the number of rolls. Which run looks more even by each
   measure?
2. Can you find a seed where one face comes up exactly twice
   as often as another in 60 rolls?
3. Try adding two six-sided dice. The counts and the bars now
   need to cover totals from 2 to 12. How many ways can you
   make 7? How many ways can you make 2? Compare your chart
   with a run using `random.randint(2, 12)`.
4. For a 20-sided die, how many rolls would give the same
   expected count per face as 1,000 rolls of a six-sided die?
   Try a nearby whole number and compare the charts.

## Reflection

Back at the café, suppose opening a second till changes the
order in which the program draws random numbers. Would setting
the same seed still give us the same arrivals?

What would you save so someone else could check your comparison?
Once you've replayed one busy morning, you could try several
different mornings to see how often a second till helps.

## Where to read more

Python Software Foundation. *`random` — Generate pseudo-random numbers.*
<https://docs.python.org/3/library/random.html>. The section on
reproducibility explains which results you can expect to repeat
across Python versions.

Python Software Foundation. *`secrets` — Generate secure random numbers for
managing secrets.* <https://docs.python.org/3/library/secrets.html>. The examples
include generating tokens for password reset links.

Downey, A. B. (2015). *Think Python* (2nd ed.). O'Reilly. Chapter 13
uses random choices to explore word frequencies in books.

Matsumoto, M. and Nishimura, T. (1998). *Mersenne Twister: A
623-dimensionally equidistributed uniform pseudo-random number
generator.* ACM Transactions on Modeling and Computer Simulation, 8(1),
3–30.
<https://doi.org/10.1145/272991.272995>. A technical account
of how Python's default generator produces a sequence.

Veritasium (2014). *What is NOT Random?*
<https://www.youtube.com/watch?v=sMb00lz-IfE>. Is anything truly random,
or would it all be predictable if we knew enough? Veritasium asks
physicists. The video is ten minutes long.
