---
title: "Random numbers: pseudo-random numbers and seeds — Practice"
practice_for: leaving-it-to-chance
year: "2026-2027"
version: 2026.12.22.1
worlds:
  living-systems: Turtles on a coral reef, tagged by a biologist.
  queues-and-crowds: The riders on a theme-park ride.
  spread: A disease that starts somewhere on a grid of towns.
  space-and-physics: The minutes in which meteors streak across the sky.
---

# Random numbers: pseudo-random numbers and seeds — Practice

Two runs can give the same number of heads. Did the coins
land in the same order? We'll try to reproduce a run, then
look for examples where matching totals hide a difference.

For each function, call `random.seed(seed)` once before the
first draw. The comparison rows use particular Python calls
and a particular order for each list. If you try another
method, you may get a different result with the same seed.

## Getting numbers out

```python exec
id: getting-numbers-out-1
import random
```

**1.** A game needs a whole number from 10 to 20, including
both ends. A simulation needs a time in the same range, perhaps
12.7 seconds. Which function would you choose for each? You
can try both in the cell above.

<details class="dl-answer"><summary>answer</summary>

For the game, `random.randint(10, 20)` can give any whole
number from 10 to 20. For the time, `random.uniform(10, 20)`
can give a fraction of a second as part of the result.

The upper limit matters. `random.randrange(10, 20)` draws from
`range(10, 20)`, so the largest possible result is 19.

</details>

**2.** About how many heads would you expect in 100 flips of
a fair coin?

Can you write `count_heads(flips, seed)` to return the number
of heads? Use `random.choice(["H", "T"])` once per flip.

```python exec
id: getting-numbers-out-2
def count_heads(flips, seed):
    """Heads in this many coin flips, under a stated seed."""
    # Your code here.
```

```hint
Set the seed first. Then build a list of flips with a comprehension,
and count the heads with `.count("H")`.
```

```inputs
count_heads(100, 1)
count_heads(100, 2)
count_heads(10000, 1)
```

```solution
def count_heads(flips, seed):
    """Heads in this many coin flips, under a stated seed."""
    random.seed(seed)
    flips_made = [random.choice(["H", "T"]) for _ in range(flips)]
    return flips_made.count("H")
---
We expect about 50 heads. Seed 1 gives 46 and seed 2 gives
50. Even 3 heads in 100 flips is possible, though rare enough
to give us a good reason to check the code.

With seed 1 we get 5,055 heads in 10,000 flips. The count is
55 away from half, yet the percentage is 50.55%. Which run
comes closer to 50% for seed 1?
```

**3.** Let's compare the order of the flips as well as the
totals. In the empty cell, you could borrow the line from
`count_heads` that makes the list. Set `flips = 100` first and
print the first ten flips alongside the total number of heads.

Run the cell a few times without resetting the seed. Then
add `random.seed(1)` at the top and repeat. Which results
can you reproduce?

```python exec
id: getting-numbers-out-4
```

<details class="dl-answer"><summary>answer</summary>

Without a reset, each run picks up where the generator
left off. Two runs can still give the same total.

With the reset, we repeat all 100 flips in order. For a
further check, compare seeds 1 and 4. Both give 46 heads,
but the third flip is tails with seed 1 and heads with seed 4.

</details>

**4.** The next cell makes 1,000 draws with
`random.randrange(1, 6)` and prints the largest result.

```python exec
id: getting-numbers-out-3
random.seed(3)
print(max(random.randrange(1, 6) for _ in range(1000)))
```

```predict
type: number

What will the cell print?
```

<details class="dl-answer"><summary>why</summary>

The cell prints `5`. We know 6 can't appear because
`range(1, 6)` ends at 5. We know 5 actually appeared because
we ran the cell. Could a shorter run have a maximum of 4?

</details>

## Seeds and repetition

**5.** Can you write `roll_under(seed, n)` to return a list of
`n` rolls of a six-sided die? Use `random.randint(1, 6)` for
each roll. The last two comparisons check whether entire
lists match.

```python exec
id: seeds-and-repetition-1
def roll_under(seed, n):
    """n dice rolls, starting from the given seed."""
    # Your code here.
```

```hint
Where could you put `random.seed(seed)` so the sequence
starts again just once per call?
```

```inputs
roll_under(5, 4)
roll_under(5, 4) == roll_under(5, 4)
roll_under(5, 4) == roll_under(6, 4)
```

```solution
def roll_under(seed, n):
    """n dice rolls, starting from the given seed."""
    random.seed(seed)
    return [random.randint(1, 6) for _ in range(n)]
---
Seed 5 gives `[5, 3, 6, 3]` and seed 6 gives `[5, 1, 4, 3]`.
The comparisons return `True` and `False`.

Could different seeds ever give the same four rolls? Try
`roll_under(875, 4)` alongside `roll_under(5, 4)`. Both lists
start the same way. What happens when you ask for a fifth roll?
```

**6.** A simulation stops with an error after about 40,000
steps. You have the code. What else would you want to know
to replay the run? Which details could the program record
before the first step?

<details class="dl-answer"><summary>answer</summary>

A useful record includes the seed, the inputs and the versions
of Python and the program. Saving the details at the start
means we still have them if the simulation stops unexpectedly.

If the program also reads live data, we could save a copy of
the data from the failed run. A seed can replay the random
draws, but can't recreate yesterday's traffic readings.

</details>

## Choosing things

**7.** A bag holds four red marbles, three blue and one green.
After each draw we put the marble back. Can you write
`share_red(draws, seed)` to return the fraction of draws
that were red? Assume at least one draw.

For the comparison, put the red marbles first in the list,
then blue, then green. Use `random.choice` once per draw.

```python exec
id: choosing-things-1
def share_red(draws, seed):
    """The share of red, in this many draws with replacement."""
    # Your code here.
```

```hint
The list `["red"] * 4 + ["blue"] * 3 + ["green"]` gives us
one entry per marble. Once you've counted the reds, what
do you need to divide by?
```

```inputs
share_red(10000, 3)
share_red(8, 3)
share_red(8, 4)
```

```solution
def share_red(draws, seed):
    """The share of red, in this many draws with replacement."""
    random.seed(seed)
    bag = ["red"] * 4 + ["blue"] * 3 + ["green"]
    drawn = [random.choice(bag) for _ in range(draws)]
    return drawn.count("red") / draws
---
Half the marbles are red. With seed 3 we get 4 reds in 8
draws and 4,911 in 10,000. Seed 4 gives 5 reds in 8 draws.

You could also try `random.choices` with
`["red", "blue", "green"]`, `weights=[4, 3, 1]` and `k=draws`.
With seed 4 the weighted version gives 6 reds in 8 draws.
Both methods give red a one-in-two chance, but Python makes
the selections differently. A matching seed alone doesn't
guarantee matching results.
```

**8.** Can you write `deal(seed)` to return a five-card hand
from a 52-card deck? Each card combines a rank and a suit,
like `"4♦"`.

For the comparison, take the suits in the order shown. Within
each suit, work through all the ranks from 2 to ace. Use
`random.sample` to deal five different cards in draw order.

```python exec
id: choosing-things-2
def deal(seed):
    """A five-card hand from a 52-card deck, under a stated seed."""
    ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
    suits = ["♠", "♥", "♦", "♣"]
    # Your code here.
```

```hint
A comprehension can build the deck with two loops. Which
belongs on the outside if the first three cards are `"2♠"`,
`"3♠"` and `"4♠"`?
```

```inputs
deal(11)
len(set(deal(12)))
```

```solution
def deal(seed):
    """A five-card hand from a 52-card deck, under a stated seed."""
    ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
    suits = ["♠", "♥", "♦", "♣"]
    deck = [rank + suit for suit in suits for rank in ranks]
    random.seed(seed)
    return random.sample(deck, k=5)
---
With seed 11 we get `['4♦', 'J♦', 'Q♣', '5♦', '8♦']`.
The three diamonds are different cards. Because every card
appears once in the deck, sampling without replacement gives
five different cards. The second row checks one hand by
counting the distinct cards in a set.
```

**9.** Suppose we want the deck in a new order. When would
you want to keep a copy of the original order? Compare
`random.shuffle(deck)` with `random.sample(deck, k=52)`
for a full deck.

<details class="dl-answer"><summary>answer</summary>

```python
import random
random.seed(11)

deck = list(range(1, 53))
random.shuffle(deck)
print(deck[:5])
```

`random.shuffle(deck)` rearranges the original list **in place**.
The first five entries are now `[19, 5, 18, 16, 39]`.
The function returns `None`, so assigning the result to `deck`
would leave the name `deck` pointing to `None`.

`random.sample(deck, k=52)` returns a new list and leaves the
original order alone. The two methods can give different
orders even if we start with the same deck and seed.

</details>

## Your world

**10.** Before you write your function, decide what can
repeat in your world. You can try another world to see
where you'd make a different choice.

<div class="dl-world" data-world="living-systems">

A biologist wants to tag `k` different turtles on a reef.
The turtles are numbered from 1 to `turtles`.

Can you write `tag_turtles(turtles, k, seed)` to choose the
numbers with `random.sample` and return the list in ascending
order? Assume `k` is between 0 and `turtles`.

```python exec
id: your-world-1--living-systems
def tag_turtles(turtles, k, seed):
    """k different turtles, numbered from 1, chosen at random and sorted."""
    # Your code here.
```

```hint
`range(1, turtles + 1)` includes the last turtle's number.
Once you've drawn your sample, `sorted()` puts the numbers
in ascending order.
```

```inputs
tag_turtles(40, 5, 1)
tag_turtles(40, 5, 2)
tag_turtles(5, 5, 3)
```

```solution
def tag_turtles(turtles, k, seed):
    """k different turtles, numbered from 1, chosen at random and sorted."""
    random.seed(seed)
    return sorted(random.sample(range(1, turtles + 1), k))
---
With seed 1 we choose turtles 5, 8, 9, 17 and 37. With
seed 2 we choose 4, 6, 11, 20 and 24.

When we tag all five turtles in the last row, the order
of selection can vary. Sorting always gives `[1, 2, 3, 4, 5]`.
What would we lose by sorting if we wanted to retrace
the biologist's route?
```

</div>

<div class="dl-world" data-world="queues-and-crowds">

Everyone arrives at a ride together. We'd like a random
boarding order and a record of the original list.

Can you write `ride_order(riders, seed)` to return a new
list? For the comparison, use `random.shuffle` on a copy
of `riders`.

```python exec
id: your-world-1--queues-and-crowds
def ride_order(riders, seed):
    """A shuffled copy of riders; the list passed in is left as it was."""
    # Your code here.
```

```hint
`order = list(riders)` makes a copy. After calling
`random.shuffle(order)`, which list should you return?
```

```inputs
ride_order(["Aoife", "Brendan", "Ciara", "Dara"], 1)
ride_order(["Aoife", "Brendan", "Ciara", "Dara"], 2)
sorted(ride_order(list(range(10)), 3))
```

```solution
def ride_order(riders, seed):
    """A shuffled copy of riders; the list passed in is left as it was."""
    random.seed(seed)
    order = list(riders)
    random.shuffle(order)
    return order
---
Seed 1 puts Dara first and Brendan last. The third row checks
that sorting the returned list gives the numbers 0 to 9.
A function that shuffled the original list could pass too.

To check the original, you could start with `group = [1, 2, 3, 4]`.
Print `ride_order(group, 1)` and then `group`. Which list should
still be in numerical order?
```

</div>

<div class="dl-world" data-world="spread">

A model needs a starting town on a grid with `rows` rows
and `cols` columns. Both counts are positive. We start
numbering rows and columns at 0.

Can you write `random_cell(rows, cols, seed)` to choose
the row first and then the column with `random.randrange`?
Return the pair as `(row, column)`.

```python exec
id: your-world-1--spread
def random_cell(rows, cols, seed):
    """A (row, column) pair on the grid, chosen at random."""
    # Your code here.
```

```hint
`random.randrange(rows)` gives a row from 0 to `rows - 1`, like
`range(rows)`. Do the same for the column, and return the two as a
tuple.
```

```inputs
random_cell(10, 10, 1)
random_cell(10, 10, 2)
random_cell(1, 1, 5)
```

```solution
def random_cell(rows, cols, seed):
    """A (row, column) pair on the grid, chosen at random."""
    random.seed(seed)
    return (random.randrange(rows), random.randrange(cols))
---
On the 10 by 10 grid, seed 1 gives `(2, 9)` and seed 2
gives `(0, 1)`. The only possible result on a grid of one
town is `(0, 0)`.

Would the square grids reveal a mix-up between `rows` and
`cols`? Try `random_cell(2, 5, 1)`. The result `(0, 4)` is
valid because column 4 exists, even though row 4 doesn't.
```

</div>

<div class="dl-world" data-world="space-and-physics">

In our model of a meteor shower, each meteor is equally likely
to appear in any minute of the hour. Two meteors can share
a minute.

Can you write `meteor_minutes(meteors, seed)` to draw one
minute per meteor with `random.randint(0, 59)`? Return the
list in draw order. What do the last two rows count?

```python exec
id: your-world-1--space-and-physics
def meteor_minutes(meteors, seed):
    """The minute, 0 to 59, in which each meteor appears."""
    # Your code here.
```

```hint
One `random.randint(0, 59)` for each meteor, in a list. Two meteors can
appear in the same minute.
```

```inputs
meteor_minutes(5, 1)
len(set(meteor_minutes(10, 1)))
len(set(meteor_minutes(10, 2)))
```

```solution
def meteor_minutes(meteors, seed):
    """The minute, 0 to 59, in which each meteor appears."""
    random.seed(seed)
    return [random.randint(0, 59) for _ in range(meteors)]
---
With seed 1 the first five draws give `[8, 36, 54, 51, 48]`.
For ten meteors, both seeds give nine distinct minutes. In
each run two meteors share a minute. To find the repeated
minute, you could print each list before converting to a set.
```

</div>

## Thinking it through

**11.** A lottery draws six different numbers from 1 to 45.
Order doesn't matter. Would you give 1, 2, 3, 4, 5, 6 the same
chance as 7, 19, 23, 31, 38, 44?

Let's try a smaller draw so we can see the same results more
often. Pick three different numbers from 1 to 8. Over several
thousand draws, keep three counts.

- How often do you get exactly `[1, 2, 3]`?
- How often do you get exactly `[2, 5, 8]`?
- How often do you get **any** three consecutive numbers?

Which counts would you expect to be close?

```python exec
id: thinking-it-through-1
hint: Try sorted(random.sample(range(1, 9), 3)) for one draw. With three different numbers in order, what is the gap between the last and first if the numbers are consecutive?
```

<details class="dl-answer"><summary>answer</summary>

Each particular triple has one chance in 56. There are
`8 * 7 * 6` ways to draw three numbers in order. Each set
appears in six orders, so we divide by six to get 56 sets.

Six sets are consecutive, from `[1, 2, 3]` to `[6, 7, 8]`.
So the chance of any consecutive triple is 6 in 56.
For example, with seed 42 set once before 5,600 draws using
the hint, the three counts are 101, 99 and 614.

Back in the fair six-number draw, each particular set has
one chance in 8,145,060. There are 40 consecutive sets,
starting with 1 through 40. A simulation might miss both
named sets entirely. What could two counts of zero tell us
about their chances?

</details>

**12.** A program takes one second per run. Each fresh run
has a one-in-a-thousand chance of failing, independent of
earlier runs. How long would you expect to wait for the first
failure?

Suppose the chance drops to one in a million. How could you
search for a failing run and still be able to replay the error?

<details class="dl-answer"><summary>answer</summary>

The average wait is 1,000 seconds, about 17 minutes. A
failure could happen on the first run or take much longer.
At one in a million the average wait rises to about 11.6 days.

For the search, we could vary the seed and record each run's
settings. Repeating one successful run with the same seed
might never expose the fault. Once we find a failure, we
can reuse the recorded settings to investigate.

If we suspect a particular input causes the error, how could
we test the idea directly without waiting for a random draw?

</details>

## From earlier

**13.** In [Comprehensions, grids and
aliasing](tutorial:comprehensions-and-grids) we used nested
loops. Here we have just two ranks and two suits. Which
changes first as we build the deck?

```python exec
id: from-earlier-1
print(" ".join(rank + suit for suit in "♠♥" for rank in "AK"))
```

```predict
type: choice

What will the cell print?

- A♠ K♠ A♥ K♥
- A♠ A♥ K♠ K♥
  - The first `for` is the one nearest the start of the line.
```

<details class="dl-answer"><summary>why</summary>

The cell prints `A♠ K♠ A♥ K♥`. The outer loop picks spades
first. The inner loop visits both ranks before the outer
loop moves on to hearts.

</details>
