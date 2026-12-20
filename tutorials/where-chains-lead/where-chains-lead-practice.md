---
title: "Markov chains: where repeated steps settle — Practice"
practice_for: where-chains-lead
year: "2026-2027"
version: 2026.12.20.1
---

# Markov chains: where repeated steps settle — Practice

When a row of probabilities looks steady, how can we check it?
We can follow the changes step by step, or work out which row
would stay the same after one more step.

We'll try both approaches with a bike station in problems 1 to 3. You can
also start with the web pages in problem 5 or the words in problem 7.
Problems 9 and 10 return to the bikes with two more ways to check.

For questions without a code cell, you can work on paper or choose
**+ Code** under **Try something of your own** at the end of the page.
The toolkit includes `multiply` and `solve`. If either is unfinished,
you can select **Reference** above the first code cell.

## Transition matrices

**1.** Suppose we check a bike hire station once an hour. We record
**available** if there's at least one bike to hire and **empty** if
there are none. Here's a model for the next check.

- If a bike is available now, there's an 80% chance a bike will be
  available in an hour.
- If the station is empty now, there's a 60% chance a bike will be
  available in an hour.

How would you write the transition matrix? Use the same order,
available then empty, for both rows and columns.

<details class="dl-answer"><summary>answer</summary>

$P = \begin{bmatrix} 0.8 & 0.2 \\ 0.6 & 0.4 \end{bmatrix}$

The first column holds the two chances we're given. To complete
each row we need the chance of an empty station. That's 20% if
a bike is available now and 40% if the station is empty now.

</details>

**2.** The station is empty now, so we start with `[[0, 1]]`.
What's the chance of finding a bike in an hour? How about in two
hours? It may help to sketch both routes to a bike at the second check.

<details class="dl-answer"><summary>answer</summary>

After one hour the second row of `P` gives us `[[0.6, 0.4]]`.

- A bike is available at both checks with probability $0.6 \times 0.8 = 0.48$.
- The station is empty at the first check and has a bike at the second
  with probability $0.4 \times 0.6 = 0.24$.

That gives a 72% chance of finding a bike at the second check.
The full row is `[[0.72, 0.28]]`.

</details>

## Settling down

**3.** Would it matter tomorrow morning whether the station was
empty this morning? Try 24 steps from two different starting rows.
How could you check the result with just one more multiplication?

<details class="dl-hint"><summary>Choosing a start and checking a row</summary>

You could start with `[[1, 0]]` for one run and `[[0, 1]]` for the
other. At each step `state = multiply(state, P)` replaces the old
probabilities with the new ones.

For a check by hand, suppose the chance of finding a bike is $p$.
The chance of an empty station is then $1-p$. What would have to
be true for $0.8p + 0.6(1-p)$ to give us $p$ again?

</details>

<details class="dl-answer"><summary>answer</summary>

After 24 checks, both starts give about `[[0.75, 0.25]]`. In this
model there's roughly a three in four chance of finding a bike.

For an exact check, $0.8p + 0.6(1-p) = p$ gives $0.6 = 0.8p$,
so $p = 0.75$. One more step leaves $[0.75, 0.25]$ unchanged.

The example below continues to 30 steps so we can compare it with
problem 10. You can change `30` to `24` to check the day ahead.

```python
P = [[0.8, 0.2], [0.6, 0.4]]
state = [[1, 0]]
for _ in range(30):
    state = multiply(state, P)
print(state)
```

</details>

**4.** A chain has $P = \begin{bmatrix} 1 & 0 \\ 0.3 & 0.7 \end{bmatrix}$.
The first row means that once we reach state 1, we stay there.
We call this an *absorbing* state.

Starting from `[[0, 1]]`, how likely are we to be in state 2 after
1, 2, 5, 10 and 20 steps? You could follow the second entry by hand
or adapt the loop in problem 3. Can a single journey reach state 1
even while the second entry is above zero?

<details class="dl-answer"><summary>answer</summary>

The chance of still being in state 2 falls. At the five checks it's
about 70%, 49%, 16.8%, 2.8% and 0.08%. The chance of being in state 1
rises by the same amount that the other falls.

A single journey could reach state 1 on the very first step. Across
all possible journeys, there's still a chance of staying in state 2
at every step so far. After $n$ steps that chance is $0.7^n$. It gets
closer to zero without ever reaching zero in a finite number of steps.

For example, we could use state 1 for a file that has finished
downloading. Once it's complete we can stop checking.

</details>

## Ranking pages

**5.** Suppose we follow one link at each step. When there's a
choice, each link is equally likely.

- D links only to E.
- E links to D and to F.
- F links only to D.

Which pages, if any, would you expect to tie for first place?
Let's use D, E, F in that order to build the transition matrix
and find a stationary distribution.

<details class="dl-hint"><summary>Following visits into a page</summary>

D sends every visitor to E, so its row is `[0, 1, 0]`. Where does
each of the other pages send its visitors?

One starting row for the loop is `[[1/3, 1/3, 1/3]]`. To check the
result, look at the column for F. Which page sends visitors there,
and what fraction of its visitors does it send?

</details>

<details class="dl-answer"><summary>answer</summary>

$P = \begin{bmatrix} 0 & 1 & 0 \\ 0.5 & 0 & 0.5 \\ 1 & 0 & 0 \end{bmatrix}$.
The stationary distribution is exactly $[0.4, 0.4, 0.2]$. D and E tie
for the highest rank, and F is lowest. After 30 steps, the loop below
prints numbers very close to these.

```python
P = [[0, 1, 0], [0.5, 0, 0.5], [1, 0, 0]]
state = [[1/3, 1/3, 1/3]]
for _ in range(30):
    state = multiply(state, P)
print(state)
```

E receives every visit from D and none from anywhere else, so their
steady shares must be equal. F receives half of E's share. That
gives the ratio 2 to 2 to 1, or two fifths, two fifths and one fifth.

</details>

**A change to try.** What if F linked only to E instead? Starting
from `[[1/3, 1/3, 1/3]]`, compare steps 29 and 30. Would looking
only at even steps give you the whole picture?

<details class="dl-answer"><summary>What changes when F links to E?</summary>

D and F now both lead to E. From E the next step always takes us
back to D or F. The chance of being on E alternates between two
thirds on odd steps and one third on even steps.

Yet `[[0.25, 0.5, 0.25]]` stays unchanged if we start there. A
stationary distribution can exist even when the probabilities
from another start keep alternating.

</details>

**6.** In the lesson, A links to B and C, B links only to A, and
C links to A and B. Both A and C offer two links. Why does A rank
first and C last?

<details class="dl-answer"><summary>answer</summary>

Only A sends visitors to C, and it sends half of them. A receives
every visitor from B and half of those from C. That gives A twice
C's share in the long run.

Counting the links out of a page tells us very little on its own.
Following those links further can tell us whether visitors are
likely to come back.

</details>

## Words and chains

The next cell defines `build_chain`. Running it makes the function
available. It returns the distinct words in alphabetical order, a
dictionary of their row numbers and the table of probabilities. We can use
`states, index, P = build_chain(text)` to name the three results.

```python exec
id: words-1
import random

def build_chain(text):
    words = text.split()
    states = sorted(set(words))
    index = {w: i for i, w in enumerate(states)}
    counts = [[0] * len(states) for _ in states]
    for word, next_word in zip(words, words[1:]):
        counts[index[word]][index[next_word]] += 1
    P = [[c / sum(row) if sum(row) else 0 for c in row] for row in counts]
    return states, index, P
```

**7.** In `"red fish blue fish one fish two fish"`, “fish” appears
four times. How many times does it have a word after it?

You can add a call to `build_chain` below the function, starting
at the left margin, with the quoted text as its argument.
What do you expect to see in `P[index["fish"]]`? Try printing it
alongside `states` to see which words the numbers belong to.

<details class="dl-answer"><summary>answer</summary>

```python
states, index, P = build_chain("red fish blue fish one fish two fish")
print(dict(zip(states, [round(v, 2) for v in P[index["fish"]]])))
```

The three pairs start with “fish” and end with “blue”, “one” and
“two”, once each. The last “fish” has no word after it, so it
contributes no pair. Each of the three words gets a probability
of $1/3$. The display rounds each one to `0.33`, which is why the
printed numbers add up to only `0.99`.

</details>

**8.** Suppose we pick each new word using the current word's row,
as in the lesson. Could “red” ever appear after the first word?
Which column could settle that without generating any text?

<details class="dl-answer"><summary>answer</summary>

The “red” column is all zeros. Nothing comes before “red” in the
original text, so no word can lead to it in this table. We can
still choose “red” as the starting word.

</details>

## From earlier

**9.** Back at the bike station, let $p$ be the probability of a
bike being available and $q$ the probability of an empty station.
For the row $[p,q]$ to stay the same after an hour, we need

- $0.8p + 0.6q = p$ for a bike to be available
- $0.2p + 0.4q = q$ for the station to be empty.

Can you use `solve` to find the two probabilities? You'll need
$p + q = 1$. Why is one of the first two equations enough to go
with it?

```python exec
id: chains-solve
```

```hint
The first equation becomes $-0.2p + 0.6q = 0$, so its row for
`solve` is `[-0.2, 0.6, 0]`. What row gives a total probability
of 1?
```

```solution
{{include: setup/matrices/solve.py}}

print(solve([[-0.2, 0.6, 0], [1, 1, 1]]))
---
The answer is about `[0.75, 0.25]`, as in problem 3. You may see
a small rounding difference in the last digit.

The second equation becomes $0.2p - 0.6q = 0$. Multiplying the
first equation by $-1$ gives exactly that. Both tell us $p = 3q$.
The extra information that $p + q = 1$ lets us find a single pair.
```

**10.** Here NumPy calculates 30 steps for the bike station in one
go. Before running the cell, which row would you read if you knew
the station was empty at the start? Afterwards, try changing the
power from `30` to `2`. How does that row compare with problem 2?

```python exec
id: chains-matrix-power
import numpy as np

P = [[0.8, 0.2], [0.6, 0.4]]
print(np.round(np.linalg.matrix_power(np.array(P), 30), 4))
```

<details class="dl-answer"><summary>answer</summary>

An empty station is the second state, so we want the second row.
After 30 steps both rows display as `[0.75 0.25]`. At four decimal
places we can no longer tell which start we used.

After two steps the second row is `[0.72 0.28]`. The first is
`[0.76 0.24]`. A bike being available at the start still makes a
difference of four percentage points at the second check.

</details>

## Where to read more

Spanning Tree (2020). *How Google's PageRank Algorithm Works.*
<https://www.youtube.com/watch?v=meonLcN7LD4>. This video explains the random
surfer from the ranking problems, and the damping factor that stops it being trapped on
one page. About five minutes.
