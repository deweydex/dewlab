---
title: "Markov chains: where repeated steps settle"
year: "2026-2027"
version: 2026.12.20.1
datasets: [dublin-weather]
covers:
  a-weather-machine:
    covers: [CMPS-LO4]
    touches: [CMPS-LO2]
  watching-it-settle:
    covers: [CMPS-LO4]
  a-chain-from-real-weather:
    covers: [CMPS-LO4]
    touches: [CMPS-LO6]
  words-that-follow-words:
    covers: [CMPS-LO4]
    touches: [CMPS-LO1]
  ranking-a-small-web:
    covers: [CMPS-LO4]
---

# Markov chains: where repeated steps settle

If it's raining today, how much difference does that make to the
chance of sunshine ten days from now?

Let's compare two forecasts, one starting in sunshine and the other
in rain. We'll build a model with just two kinds of day, then see
what it misses in three years of Dublin weather data.

The same idea lets us put words together and rank web pages. In
each case, we need a rule for what can come next.

## A weather machine

In our model each day has one of two possible **states**, sunny or
rainy. We'll use invented numbers to start with.

- On a sunny day, the chance of sun tomorrow is 70%.
- On a rainy day, the chance of rain tomorrow is 60%.

The first row of `P` is for a sunny start and the second for a rainy
one. Each row gives the chance of sun tomorrow followed by the chance
of rain. Where would you expect to see the `0.6`?

```python exec
id: a-weather-machine-1
P = [[0.7, 0.3], [0.4, 0.6]]
for row in P:
    print(row, "sums to", sum(row))
```

![Two states, sunny and rainy. An arrow from sunny to rainy carries 30%,
and one back carries 40%. Each state also has an arrow looping back to
itself: 70% on sunny, 60% on rainy.](weather-states.svg)

In this *state diagram*, the two arrows from the rainy circle give
us the second row of `P`. The arrow to sunny accounts for 40% and
the loop back to rainy accounts for 60%. Together they cover every
possibility in our model.

We call `P` a *transition matrix*. A row tells us where we start and
a column tells us where we go next. Every row adds up to 1.

This is a *Markov chain*. Once we know today's state, we have all
the information the model uses to give tomorrow's chances. A rainy
day after a week of sun gets the same forecast as the seventh rainy
day in a row.

To keep track of the probabilities, we'll use a row called a
*state vector*. The outer brackets in `[[1, 0]]` make it a matrix
with one row. The 1 means we're certain it's sunny today. For a
rainy start we'd use `[[0, 1]]`.

Here the row goes on the left in `multiply(today, P)`. With a sunny
start, we take all of the first row of `P` and none of the second.
What two numbers should the cell print?

`multiply` comes from the earlier matrix toolkit. If you're still
working on it, **Reference** above the first cell lets you try the
example with the supplied functions.

```python exec
id: a-weather-machine-2
today = [[1, 0]]
tomorrow = multiply(today, P)
print(tomorrow)
```

The result `[[0.7, 0.3]]` gives a 70% chance of sunshine tomorrow.
It leaves both kinds of day possible.

Now let's start in rain. Can you extend the cell below to print the
probabilities for tomorrow and the day after? There are two ways to
get sunshine on that second day. Tomorrow could be sunny or rainy.

```python exec
id: a-weather-machine-3
today = [[0, 1]]
```

```hint
The previous cell finds `tomorrow`. With the new `today`, we need
to calculate `tomorrow` again. Then that result can take the place
of `today` in the next multiplication.
```

```solution
{{include: setup/matrices/multiply.py}}

P = [[0.7, 0.3], [0.4, 0.6]]
today = [[0, 1]]
tomorrow = multiply(today, P)
after = multiply(tomorrow, P)
print(tomorrow)
print(after)
---
The first result is `[[0.4, 0.6]]`. For the second day, a route
through sunshine contributes $0.4 \times 0.7 = 0.28$ and a route
through rain contributes $0.6 \times 0.4 = 0.24$. Together they give
a 52% chance of sun, so the second result is `[[0.52, 0.48]]`.
```

## Watching it settle

Let's follow the chance of sunshine for ten days from a sunny start.
The loop uses the full result for the next step. Only the numbers
we see are rounded to four decimal places.

```predict
Looking ahead to the ten-day loop, will the displayed chance of
sun keep falling from a sunny start? The cell here starts in rain.

- Yes, towards 0
  - A sunny day can give way to rain. What could bring the chance of sun back up?
- No, it stops somewhere between 0 and 1
  - Two days can look the same when we round. Try displaying a few more digits.
- It goes back up to 1
  - A return to sunshine is possible. Would that make sunshine certain?
```

```python exec
id: watching-it-settle-1
state = [[1, 0]]
for day in range(1, 11):
    state = multiply(state, P)
    print(day, [round(v, 4) for v in state[0]])
```

Days 9 and 10 both show `[0.5714, 0.4286]`. Try changing the `4`
in `round(v, 4)` to `6`. Which digits still change?

For the other forecast, you can reuse the loop below the new
starting row. Compare the chance of sun on day 1 and on day 10
with the results from the sunny start.

```python exec
id: watching-it-settle-2
state = [[0, 1]]
```

```solution
{{include: setup/matrices/multiply.py}}

P = [[0.7, 0.3], [0.4, 0.6]]
state = [[0, 1]]
for day in range(1, 11):
    state = multiply(state, P)
    print(day, [round(v, 4) for v in state[0]])
---
From rain, the chance of sun rises from 0.4 on day 1 to about
0.571425 on day 10. From sun, it falls from 0.7 to about 0.571431.
The gap is still there, but it no longer shows at four decimal places.
```

Both forecasts approach the same row, $[4/7, 3/7]$. We can check
the first entry by following the two routes to sun again.

$$
\frac{4}{7} \times 0.7 + \frac{3}{7} \times 0.4 = \frac{4}{7}
$$

The rest of the probability, $3/7$, still belongs to rain. A row of
probabilities that stays unchanged after one step is a *stationary distribution*.
We write $\boldsymbol{\pi} P = \boldsymbol{\pi}$,
where $\boldsymbol{\pi}$ stands for that row. The weather can keep
changing even when the probabilities stay the same.

NumPy's `matrix_power` gives both forecasts together. In $P^{10}$,
the first row starts from sun and the second from rain.

```python exec
id: watching-it-settle-3
import numpy as np

print(np.round(np.linalg.matrix_power(np.array(P), 10), 4))
```

Both rows display as `[0.5714 0.4286]`. Does that happen with every
transition matrix?

For a test, imagine the weather has to change every day. In the
cell above, try `np.array([[0, 1], [1, 0]])` in place of `np.array(P)`.
Compare 10 steps with 11. Which starting day gives sun after an
even number of steps?

Here the two rows keep swapping places. A forecast that starts
at `[[0.5, 0.5]]` would stay there, but neither of our two certain
starts ever reaches it.

## A chain from real weather

Let's see how much one day can tell us about the next in Dublin.
Our file uses NASA POWER estimates for the area around Dublin from
2023 to 2025. It gives the sunlight energy reaching each square
metre of ground each day, in kilowatt-hours. There's no rainfall
column, so we'll change our two states to *bright* and *dull*.

A bright December day might get less sunlight than a dull June day.
We'll group the values from all three Januaries together, then do
the same for February and each of the other months.

For each month, the code sorts the sunlight values and picks the
middle one. If there are two middle values it takes the higher one.
Anything above that value counts as bright. A tie counts as dull.

```python exec
id: a-chain-from-real-weather-1
text = await load_text("dublin-weather.csv")
rows = []
for line in text.strip().split("\n")[1:]:
    parts = line.split(",")
    rows.append((int(parts[1]), float(parts[6])))

by_month = {}
for month, sun in rows:
    by_month.setdefault(month, []).append(sun)
middle = {month: sorted(suns)[len(suns) // 2] for month, suns in by_month.items()}

bright = [sun > middle[month] for month, sun in rows]
print(len(bright), "days,", sum(bright), "of them bright")
print(bright[:10])
```

`parts[1]` gives the month and `parts[6]` the sunlight. We sorted
the values to find each month's cut-off, but `bright` still lists
the days in date order. Each `True` counts as 1 in `sum(bright)`.
The note under the output tells you which copy of the data you used.

About half the days are bright. If we already know today is bright,
would we give tomorrow the same chance?

Let's build `P_real` from pairs of consecutive days. For example,
bright, bright, dull gives two pairs. The first adds 1 to the
bright-to-bright count and the second adds 1 to bright-to-dull.

Use bright first and dull second for both rows and columns. Can you
print the four counts, then turn each row into probabilities? With
1,096 days there should be 1,095 pairs.

```python exec
id: a-chain-from-real-weather-2
counts = [[0, 0], [0, 0]]
```

```hint
`zip(bright, bright[1:])` pairs each day with the next. We've put
bright first, so `True` needs index 0. The expression `0 if today else 1`
gives the row. Tomorrow's value gives the column. Each count in a
row shares the same denominator, the total for that row.
```

```solution
text = await load_text("dublin-weather.csv")
rows = []
for line in text.strip().split("\n")[1:]:
    parts = line.split(",")
    rows.append((int(parts[1]), float(parts[6])))
by_month = {}
for month, sun in rows:
    by_month.setdefault(month, []).append(sun)
middle = {month: sorted(suns)[len(suns) // 2] for month, suns in by_month.items()}
bright = [sun > middle[month] for month, sun in rows]

counts = [[0, 0], [0, 0]]
for today, tomorrow in zip(bright, bright[1:]):
    counts[0 if today else 1][0 if tomorrow else 1] += 1
P_real = [[c / sum(row) for c in row] for row in counts]
print(counts)
print([[round(v, 3) for v in row] for row in P_real])
---
With the copy saved on {{snapshot: dublin-weather}}, the counts are
`[[327, 212], [213, 343]]`. Of the 539 pairs that start bright,
327 end bright. That's about 61%. The last day in the file is
bright too, but there's no next day for it to pair with.

Rounded to three decimal places, `P_real` is
`[[0.607, 0.393], [0.383, 0.617]]`. After a dull day the chance
of a bright day in this model is about 38%.
```

To compare the ten-day forecasts, you can reuse the `matrix_power`
cell with `P_real` in place of `P` once you've built it. With the
saved data, both rows give about `[0.493, 0.507]` to three decimal
places. The share of bright days in the file, 540 out of 1,096, also
rounds to 0.493. At four decimal places you can see a difference.

What does the model miss? Let's look at days when **today is bright**
and we know both yesterday's and tomorrow's weather.

- After two bright days, 211 of 326 next days were bright (64.7%).
- After a dull day followed by a bright one, 116 of 213 next days
  were bright (54.5%).

Our model gives both groups the same forecast. The difference in
this sample gives us a reason to test whether keeping two days of
history improves forecasts on another year's data.

## Words that follow words

Instead of asking what follows a bright day, we could ask what
follows the word “it”. We'll use part of the opening of Dickens's
*A Tale of Two Cities*, with capitals and punctuation removed.

Each distinct word becomes a state. As you read the passage, look
for a word that always has the same neighbour on its right and one
that has several different neighbours.

```python exec
id: words-that-follow-words-1
text = ("it was the best of times it was the worst of times "
        "it was the age of wisdom it was the age of foolishness "
        "it was the epoch of belief it was the epoch of incredulity "
        "it was the season of light it was the season of darkness "
        "it was the spring of hope it was the winter of despair")
words = text.split()
states = sorted(set(words))
index = {word: i for i, word in enumerate(states)}
print(len(states), "different words")
print(states)
```

1. `text.split()` cuts the text into a list of words.
2. `set(words)` keeps one copy of each different word, and `sorted`
   puts them in alphabetical order. These are the `states`.
3. `index` is a dictionary that gives each word its row number. It is
   built with a dictionary comprehension, which works like a list
   comprehension but makes a dictionary. Comprehensions are in
   [Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids),
   and dictionaries are in
   [Dictionaries: looking things up by name](tutorial:looking-things-up-by-name).

The row for “it” will tell us what follows it. Which column do you
expect to have the largest count?

```python exec
id: words-that-follow-words-2
counts = [[0] * len(states) for _ in states]
for word, next_word in zip(words, words[1:]):
    counts[index[word]][index[next_word]] += 1
print(counts[index["it"]])
```

`zip(words, words[1:])` gives us neighbouring pairs again. For each
pair we add 1 to the row for the first word and the column for the
second. The row for “it” has a single 10 in the column for “was”.

To turn counts into probabilities, we can divide by the row total.
One word needs special treatment. What follows “despair”?

```python exec
id: words-that-follow-words-3
P_words = []
for row in counts:
    total = sum(row)
    P_words.append([c / total if total else 0 for c in row])
print("after 'it':", dict(zip(states, [round(v, 2) for v in P_words[index["it"]]])))
```

All ten occurrences of “it” lead to “was”, so its probability in
that row is 1. That's a statement about this passage.

“Despair” occurs only at the end. Its row has a total of zero, so
`if total else 0` avoids dividing by zero. This row is a stop signal
for our generator. It makes `P_words` different from a transition
matrix, where every row must add up to 1.

Which words can follow “the”? The next cell leaves out the entries
with zero probability.

```python exec
id: words-that-follow-words-4
after_the = dict(zip(states, [round(v, 3) for v in P_words[index["the"]]]))
print({k: v for k, v in after_the.items() if v > 0})
```

Some of these words have twice the chance of others. Can you find the
reason in the text the matrix was built from?

<details class="dl-answer"><summary>answer</summary>

"age", "epoch" and "season" each come after "the" twice in the text,
as in "the age of wisdom" and "the age of foolishness". The other four
come after "the" once. "the" appears 10 times, so twice is 0.2 and once
is 0.1.

</details>

In the weather example we kept track of every possibility at once.
Here we'll follow one path through the words.

Starting at “it”, `generate` looks up the current word's row and
uses the probabilities as weights. A word with twice the weight
has twice the chance of being picked. `random.choices` gives us
a list containing one word, so `[0]` takes that word out.

The starting word is already in `result`. With 12 more steps
available, how many words could the longest output contain?

```python exec
id: words-that-follow-words-5
import random

def generate(start, steps):
    result = [start]
    current = start
    for _ in range(steps):
        row = P_words[index[current]]
        if sum(row) == 0:
            break
        current = random.choices(states, weights=row)[0]
        result.append(current)
    return " ".join(result)

print(generate("it", 12))
```

You might get 13 words, or fewer if the walk reaches “despair”
before the last step. A run can repeat part of the passage or
produce a phrase such as “it was the season of incredulity”.

If you try a few runs, can you find a phrase missing from the
original? Look up its neighbouring pairs in the passage. Even a
new phrase uses pairs we've seen before.

[A Markov chain from a whole book: a dictionary of dictionaries](tutorial:a-chain-reads-a-book)
takes this idea further. With thousands of different words, it's
worth asking how much space we need for all those zero entries.

## Ranking a small web

This time the states are pages. Our *random surfer* follows one
link per step, choosing equally among the links on the current page.

- A links to B and C.
- B links only to A.
- C links to A and B.

Both A and B have two links pointing to them. Is that enough for
a tie? We start with an equal chance of being on each page. The
loop calculates the probabilities after 20 clicks.

```predict
Looking ahead to the web example after this word generator, imagine
following links at random. A links to B and C, B only to A, and C
to A and B. Which page gets the largest share of visits in the long run?

- A
  - Every visit to B leads to A. What share of visits to C also leads there?
- B
  - Both A and C link to B. How do they divide their visitors?
- C
  - Only A links to C. How much of A's share can reach C in one step?
```

```python exec
id: ranking-a-small-web-1
P_web = [[0, 0.5, 0.5], [1, 0, 0], [0.5, 0.5, 0]]

visits = [[1/3, 1/3, 1/3]]
for step in range(20):
    visits = multiply(visits, P_web)
print("A, B, C:", [round(v, 4) for v in visits[0]])
```

The output `[0.4444, 0.3333, 0.2222]` gives the chances of being
on A, B and C after 20 clicks. It describes many possible journeys.
One trip of 20 clicks could visit the pages in quite different
proportions.

In the long run, A gets a share of $4/9$, B gets $3/9$ and C gets
$2/9$. We can check A's share. B sends all of its visitors to A
and C sends half, so A receives $3/9 + 1/9 = 4/9$. B gets only
half of A's visitors and half of C's.

This is the idea behind *PageRank*. In the classic version, the
surfer sometimes jumps to a page chosen at random. Our example
follows links at every step.

## Looking back

One row tells us what can happen next from a particular state.
We used those rows in two ways. The weather and web calculations
followed the probabilities of all the states. The word generator
picked one next state at a time.

The first column of `P_web` adds up to 1.5. How can that be right
when every row has to add up to 1?

For a challenge, suppose we add a fourth page, D, with a link to A.
No page links to D yet. Give all four pages an equal chance at the
start. What share does D have after one click and after 50?

Now let C link to D as well as A and B, with all three links equally
likely. Compare D's share and its place in the ranking. Can one
change without the other?

```python challenge
def multiply(a, b):
    columns = [[row[j] for row in b] for j in range(len(b[0]))]
    return [[sum(x * y for x, y in zip(row, column)) for column in columns] for row in a]


P_web = [[0, 0.5, 0.5], [1, 0, 0], [0.5, 0.5, 0]]
visits = [[1/3, 1/3, 1/3]]
for step in range(50):
    visits = multiply(visits, P_web)
print([round(v, 4) for v in visits[0]])
```

## Where to read more

Josh Starmer (StatQuest) (2020). *Markov Chains Clearly Explained! Part 1.*
<https://www.youtube.com/watch?v=i3AkTO9HLXo>. A visual introduction
to the steps in a Markov chain.

Brin, S. and Page, L. (1998). *The Anatomy of a Large-Scale Hypertextual Web
Search Engine.* Computer Networks and ISDN Systems, 30(1-7), 107–117.
<http://infolab.stanford.edu/~backrub/google.html>. The paper describes
how links between pages can help a search engine rank results.

Dickens, C. (1859). *A Tale of Two Cities.* The word counts here come
from the opening of the novel.

Shannon, C. E. (1948). *A Mathematical Theory of Communication.* Bell System
Technical Journal, 27(3), 379–423. Section 2 builds English text from letter
and word transition frequencies. The method in *Words that follow words*,
on this page, comes from this paper.

Veritasium (2025). *The Strange Math That Predicts (Almost) Anything.*
<https://www.youtube.com/watch?v=KZeIEiBrT_w>. This video tells how an
argument between two Russian mathematicians led to Markov chains, and where they appeared
later: card shuffling, nuclear physics and web search. About thirty-two
minutes.

Stand-up Maths (2016). *The Mathematics of Winning Monopoly.*
<https://www.youtube.com/watch?v=ubQXz5RBBtU>. Matt Parker and Hannah Fry
treat a Monopoly board as a Markov chain, and find where players settle,
and so which squares are worth buying. About nineteen minutes.
