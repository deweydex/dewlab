---
title: "Chance: a closer look at small samples"
year: "2026-2027"
version: 2026.12.16.1
---

# Chance: a closer look at small samples

We roll two dice 54 times and get a total of 7 on eight of those
rolls. Would that give you a reason to question the dice?

In [Probability: simple, compound and conditional](tutorial:what-are-the-chances#counting-the-cases),
we found six ways to make 7 among the 36 equally likely outcomes
with two fair dice. One sixth of 54 is 9. What does that 9 tell us
about a single batch of 54 rolls?

## An experiment

If we repeated the experiment, would most batches give us exactly
nine sevens? Before we try it, let’s look at five possible batches.

| Batch | A | B | C | D | E |
|---|---|---|---|---|---|
| Number of sevens in 54 rolls | 8 | 10 | 6 | 9 | 8 |

```question
id: counting-batches
type: multiple-choice
answer: 2

How many of these five batches gave us **8 or fewer** sevens?

- 2
  - A and E each have exactly 8. What about C, with 6?
- 3
  - A, C and E all qualify. The words “or fewer” bring C into the count.
- 4
  - That includes D, with 9. The largest count we can include is 8.
```

The next cell simulates 1,000 batches using fair dice. Each time
the inner loop finishes, `sevens` holds one count like the ones
in the table. Which of the three totals below would you expect to
be largest? Could a single batch add to more than one total?

```python exec
id: an-experiment-1
import random

exactly_nine = 0
exactly_eight = 0
eight_or_fewer = 0
for batch in range(1000):
    sevens = 0
    for roll in range(54):
        if random.randint(1, 6) + random.randint(1, 6) == 7:
            sevens = sevens + 1
    if sevens == 9:
        exactly_nine = exactly_nine + 1
    if sevens == 8:
        exactly_eight = exactly_eight + 1
    if sevens <= 8:
        eight_or_fewer = eight_or_fewer + 1

print("exactly 9 sevens:", exactly_nine)
print("exactly 8 sevens:", exactly_eight)
print("8 or fewer:", eight_or_fewer)
```

What changes when we run the cell again? Could the first two
totals swap places? Could the third ever be smaller than the second?

<details class="dl-answer"><summary>how the three counts fit together</summary>

Over many repetitions we’d expect about 144 batches in 1,000 with
exactly 9 sevens, about 141 with exactly 8, and about 443 with 8
or fewer. The first two totals are close enough that either can
come out ahead in a run.

Every batch with exactly 8 also counts towards 8 or fewer. That’s
why we used two separate `if` statements. What would happen if we
changed the last `if` to `elif`?

</details>

## What each idea counts

The **expected count** of 9 tells us the average we’d approach
over many batches. Even the most likely single count, 9, appears
in only about 14% of batches. Seeing 8 once gives us little reason
to doubt the dice. It also leaves open the question of whether
they’re fair.

What if we rolled the dice 5,400 times? We’d expect 900 sevens.
Being 30 short might sound like a much bigger gap than being one
short. As a share of what we expected, though, 30 out of 900 is
about 3%, while 1 out of 9 is about 11%.

The slider below lets us compare two questions as the number of
rolls grows.

- How often do we get **exactly** the expected count?
- How often do we get **within 20%** of it? For 54 rolls that
  includes 8, 9 and 10 sevens. For 5,400 rolls the range is
  720 to 1,080, including both ends.

This cell calculates the chances for fair dice directly. We can
use the slider without having to follow every line of the formula.
What do you think will happen to the two percentages as we move
from 54 to 5,400 rolls?

```python exec
id: what-each-idea-counts-1
from math import lgamma, log, exp

rolls = slider("rolls", 6, 5400, step=6, value=54, id="rolls").value
expected = rolls // 6

def chance_of(count):
    ways = lgamma(rolls + 1) - lgamma(count + 1) - lgamma(rolls - count + 1)
    return exp(ways + count * log(1 / 6) + (rolls - count) * log(5 / 6))

near = sum(chance_of(count) for count in range(rolls + 1)
           if 0.8 * expected <= count <= 1.2 * expected)

print("expected sevens:", expected)
print("chance of exactly", expected, "sevens:", round(100 * chance_of(expected), 1), "%")
print("chance within 20% of", expected, ":", round(100 * near, 1), "%")
```

The chance of hitting the expected count exactly falls, while
the chance of landing within 20% rises over that comparison.
What happens on the way? At 24 rolls we expect four sevens.
At 30 rolls we expect five. Which whole numbers fall within
20% in each case? That change helps explain the jumps.

If you’d like to try a narrower range, what would we need to
change in the line containing `0.8` and `1.2` to ask about 10%?

## Where else it happens

Suppose we roll one fair die 12 times. Each face has an expected
count of two. Would you expect to see all six faces?

Here are two ways to ask about a missing face.

- We choose **3** before we roll. Does 3 fail to appear?
- We look at the results. Is **any** face missing?

```question
id: which-faces
type: multiple-choice
answer: 2

Suppose we see 1, 2, 3, 5 and 6 among our 12 rolls. Which count should increase?

- Both counts
  - One face is missing, but 3 did appear. Which face is missing?
- Only the count for any face missing
  - The missing face is 4. We would also have counted this batch in the first group if 3 had been missing.
- Neither count
  - We saw 3, but there are only five different faces here.
```

How far apart do you think the two counts will be after 1,000 batches?
The set in the next cell lets us count the different faces we saw,
even if a face came up several times.

```python exec
id: where-else-it-happens-1
import random

three_missing = 0
a_face_missing = 0
for batch in range(1000):
    rolls = [random.randint(1, 6) for roll in range(12)]
    if 3 not in rolls:
        three_missing = three_missing + 1
    if len(set(rolls)) < 6:
        a_face_missing = a_face_missing + 1

print("3 missing:", three_missing)
print("at least one face missing:", a_face_missing)
```

<details class="dl-answer"><summary>why the counts differ</summary>

On average, about 112 batches in 1,000 have no 3. About 562 have
at least one face missing. Every batch in the first group belongs
to the second, just as every batch with exactly 8 sevens belonged
to the group with 8 or fewer.

What if we multiplied the first estimate by six? A batch missing
both 3 and 4 would be counted twice. The second `if` counts that
batch just once.

</details>

## Where to read more

David Spiegelhalter's *The Art of Statistics* (Pelican, 2019) explains,
with real examples, how far chance can move a count.
