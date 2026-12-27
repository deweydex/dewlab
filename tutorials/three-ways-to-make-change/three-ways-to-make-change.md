---
title: "Making change: brute force, memoization and greedy algorithms"
year: "2026-2027"
version: 2026.12.27.1
covers:
  trying-every-combination:
    covers: [CMPS-LO9]
  remembering-what-we-already-worked-out:
    covers: [CMPS-LO9]
    touches: [CMPS-LO5]
  the-greedy-shortcut:
    covers: [CMPS-LO9]
    touches: [CMPS-LO5]
  how-the-work-grows:
    covers: [CMPS-LO5]
  how-many-ways:
    covers: [CMPS-LO9]
  choosing-a-strategy:
    covers: [CMPS-LO9]
worlds:
  mazes-and-dungeons: Gems worth 1, 5, 6 or 9 gold.
  maps-and-networks: Stamps worth 1, 4, 9 or 16 cents.
  collections: Irish coins from the penny to the half crown.
  puzzles: A coin puzzle with two sets of values.
---

# Making change: brute force, memoization and greedy algorithms

Suppose we need to make `6` with tokens worth `1`, `3` or `4`. We can
use as many of each as we like. Taking the largest token first leaves
only `2` to make. Could we finish with fewer tokens by starting
smaller?

Let's see which of three methods we can trust to find the minimum, and
how much work each method does.

## Trying every combination

One way to check a suggestion is to try every possible first token. For
each choice we have a smaller version of the same problem. The token
values are called *denominations*. We'll use positive whole numbers
throughout.

Before running the cell, you might like to find a way to make `6` and
predict the number Python will print. The function returns a count, so
we'll need our own record of which tokens make the total.

```python exec
id: trying-every-combination-1
TOKENS = [1, 3, 4]
calls = {"brute force": 0, "cached": 0}    # for counting calls, later on this page

def fewest_tokens_brute_force(amount, denominations):
    """Fewest tokens for amount, trying every denomination at every step."""
    calls["brute force"] += 1
    if amount == 0:
        return 0
    best = None
    for coin in denominations:
        if coin <= amount:
            rest = fewest_tokens_brute_force(amount - coin, denominations)
            if rest is not None and (best is None or rest + 1 < best):
                best = rest + 1
    return best

print(fewest_tokens_brute_force(6, TOKENS))
```

Starting with a `3` leaves another `3` to make. A second `3` takes us
to zero, where we need no more tokens. On the way back, each call adds
one for the token just used. The result is `2`. No single token is
worth `6`, so two is the minimum.

When a function calls itself, as `fewest_tokens_brute_force` does here,
we call the technique *recursion*.
[Recursion: finding every file in a folder tree](tutorial:finding-everything-inside-a-folder)
shows how to follow a chain of calls.

The loop tries every token small enough to fit. If a choice leaves an
amount we can't make, `rest` is `None` and the loop moves on. Otherwise
`rest + 1` becomes the new `best` if we have no answer yet or we've
found a shorter one. If every choice fails, `best` stays `None`.

This exhaustive search is called *brute force*. Even after finding a
way to make `6` with two tokens, the function still tries the other
possibilities.

### Your turn

How few tokens can make `10`? You could start with a combination or
with the largest total two tokens can make. Together, the two checks
can show why a smaller count is impossible.

You can check the count below with
`print(fewest_tokens_brute_force(10, TOKENS))`.

```python exec
id: trying-every-combination-2
```

## Remembering what we already worked out

How often do we solve the problem of making `2` while searching for the
best way to make `6`? In the first two moves alone, we can take a `4`,
a `1` followed by a `3`, or a `3` followed by a `1`.

![The call tree from six. Three of its branches arrive at the amount two,
each by a different first move, and each one is solved again from the
start.](repeated-question.svg)

There's a fourth route beyond the diagram. Four `1`s also leave `2`.
Whichever route we took, we still need two `1`s.

We can keep the answer in a *cache*, a store of results we can look up
again. Here the cache is a
[dictionary](tutorial:looking-things-up-by-name).
The key is the amount left to make. The value is the minimum number of
tokens for that amount, or `None` if no combination works.

```python exec
id: remembering-what-we-already-worked-out-1
def fewest_tokens_cached(amount, denominations, cache=None):
    calls["cached"] += 1
    if cache is None:
        cache = {}
    if amount == 0:
        return 0
    if amount in cache:
        return cache[amount]
    best = None
    for coin in denominations:
        if coin <= amount:
            rest = fewest_tokens_cached(amount - coin, denominations, cache)
            if rest is not None and (best is None or rest + 1 < best):
                best = rest + 1
    cache[amount] = best
    return best

print(fewest_tokens_cached(6, TOKENS))
```

Saving a result and reusing it when the same problem comes up again is
called *memoization*. The first call creates the dictionary and passes
it along to the other calls. Zero needs no entry because the function
returns `0` before checking the cache.

There's a catch if supplies change. Imagine we have only one `3` and
plenty of `1`s and `4`s. Starting from `6`, we can leave `3` in two
ways. If we used our only `3`, we now need three `1`s. If we used three
`1`s, we can finish with one `3`. We'd have to include the remaining
stock in the key.

Back with unlimited tokens, let's count function calls. Each count
includes the opening call, visits to zero and, for the cached version,
calls answered by a lookup. The next cell resets both counters for each
amount.

```python exec
id: remembering-what-we-already-worked-out-2
for amount in [10, 12, 14, 16, 18, 20, 22, 24]:
    calls["brute force"] = 0
    calls["cached"] = 0
    fewest_tokens_brute_force(amount, TOKENS)
    fewest_tokens_cached(amount, TOKENS)
    print(f"amount={amount}: brute force {calls['brute force']:>6} calls, cached {calls['cached']} calls")
```

```predict
type: number

The cached version makes 26 calls for 10 and 32 for 12. If each
increase of 2 adds another 6 calls, what number will appear at the end
of the last line, for 24?
```

Compare the two counts for `20`. Both functions find the same minimum,
but brute force needs 20,736 calls. With a cache, 56 calls suffice.
Many of those 56 calls return an answer without starting another
search.

### Your turn

For a target of `100`, how many calls would you expect the cached
version to make? The cell below is for checking your estimate with
`fewest_tokens_cached` alone. There's quite a difference between the
number of tokens returned and the number of calls recorded.

For brute force, we can use the pattern in the table to estimate the
work. Running brute force at `100` would take far too long.
Even the jump from `20` to `24` takes us past 140,000 calls.

```python exec
id: remembering-what-we-already-worked-out-3
hint: Set calls["cached"] = 0, call fewest_tokens_cached(100, TOKENS), then print calls["cached"]. How many steps of 2 take you from 24 to 100?
```

## How the work grows

In the table, adding two to the target adds six calls to the cached
count. The brute-force count grows by a factor of about 2.6 each time.
How might we show both patterns on one graph when the counts are so far
apart?

```python exec
id: how-the-work-grows-1
import matplotlib.pyplot as plt

amounts = list(range(2, 25, 2))
brute_calls = []
cached_calls = []
for amount in amounts:
    calls["brute force"] = 0
    calls["cached"] = 0
    fewest_tokens_brute_force(amount, TOKENS)
    fewest_tokens_cached(amount, TOKENS)
    brute_calls.append(calls["brute force"])
    cached_calls.append(calls["cached"])

plt.plot(amounts, brute_calls, marker="o", label="brute force")
plt.plot(amounts, cached_calls, marker="o", label="cached")
plt.yscale("log")
plt.xlabel("amount")
plt.ylabel("calls (log scale)")
plt.legend()
```

The vertical axis uses a *log scale*. The distance from 10 calls to 100
is the same as the distance from 100 to 1,000. Each step between those
labels multiplies the count by ten.

Brute force comes close to a straight line on this graph because the
count grows by roughly the same factor at each step. We call this
*exponential growth*. At `100`, the function would need about $10^{21}$
calls.

The cached count shows *linear growth*. From a target of `4` onwards,
each extra unit adds three calls. Each new amount has three possible
first tokens. The cache lets us reuse the smaller answers within a run. At
`100`, the counter reaches just 296.

Counting calls gives us a way to compare how the work grows across
different computers. A lookup and a full search both count as one call
at the point where they start, so the graph can't tell us the time in
seconds.
[Searching a list: linear and binary search](tutorial:finding-things)
uses a similar comparison.

## The greedy shortcut

What if we always took the largest token that fits and never went back
to reconsider a choice? This is a *greedy* algorithm. For our opening
puzzle, follow the choices from `6` down to zero. Which count do you
expect the cell to print?

```python exec
id: the-greedy-shortcut-1
def fewest_tokens_greedy(amount, denominations):
    """Fewest tokens, always taking the largest that fits."""
    remaining = amount
    count = 0
    for coin in sorted(denominations, reverse=True):
        while remaining >= coin:
            remaining -= coin
            count += 1
    return count if remaining == 0 else None

print(fewest_tokens_greedy(6, TOKENS))
```

The function returns `3`. Taking a `4` leaves room for two `1`s. We get
the right total, but `3 + 3` would have saved a token.

Here we are using the greedy rule as a *heuristic*, a shortcut that can
give a useful answer without guaranteeing the best one. A single
counterexample at `6` rules out a guarantee for `[1, 3, 4]`.

Let's try the six euro coin values below one euro. Can we still find a
difference at `6` cents?

```python exec
id: the-greedy-shortcut-2
ORDINARY_COINS = [1, 2, 5, 10, 20, 50]   # euro coins, in cents

for amount in [6, 41, 63]:
    greedy = fewest_tokens_greedy(amount, ORDINARY_COINS)
    guaranteed = fewest_tokens_cached(amount, ORDINARY_COINS)
    print(f"amount={amount}: greedy={greedy}, guaranteed correct={guaranteed}")
```

The two counts agree on all three lines. Three matches leave open what
happens at other amounts.

Now suppose the values are `1`, `7` and `10`. Both `14` and `21` are
multiples of seven. Before running the comparison, you could try making
each total with `7`s alone and then starting with a `10`.

```python exec
id: the-greedy-shortcut-4
KINGDOM_COINS = [1, 7, 10]

for amount in [14, 15, 21]:
    greedy = fewest_tokens_greedy(amount, KINGDOM_COINS)
    guaranteed = fewest_tokens_cached(amount, KINGDOM_COINS)
    print(f"amount={amount}: greedy={greedy}, guaranteed correct={guaranteed}")
```

For `14`, greedy uses five coins where two `7`s suffice. Adding one to
the target gives six coins against three. But at `21`, both methods
return `3`. We can use either `10 + 10 + 1` or `7 + 7 + 7`. Equal
counts can hide different combinations.

### Your turn

Back with `TOKENS = [1, 3, 4]`, can you predict the next disagreement
after `6`? You could look for a pattern in the amounts or see how large
the gap between the two counts can get. The cell below is yours to try
a few cases or search a whole range.

```python exec
id: the-greedy-shortcut-3
hint: A loop over range(1, 41) can compare fewest_tokens_greedy(amount, TOKENS) with fewest_tokens_cached(amount, TOKENS). For each disagreement, try printing the amount and amount % 4.
```

<details class="dl-answer"><summary>why the gaps repeat</summary>

The first gaps are at `6`, `10`, `14` and `18`. In each case greedy
ends with `4 + 1 + 1`. Replacing those three tokens with `3 + 3` saves
one.

For example, three fours only reach `12`. To make `14` we need at
least four tokens, and the swap gives us `4 + 4 + 3 + 3`.

The same reasoning works for any number of fours. If greedy takes
$k$ fours and leaves `2`, we need at least $k + 1$ tokens. Swapping
the last four and the two ones for two threes reaches that minimum.

For a remainder of zero, one or three, greedy already reaches the
minimum with fours and at most one other token. The amount `2` itself
needs two ones, so the first gap really is at `6`.

</details>

## How many ways?

So far we've been looking for the smallest handful. Now let's count
*all* the different handfuls that make `6`. A `4` and two `1`s count
once, whichever token we pick up first. You might start by separating
the handfuls that include a `4` from those that don't.

```python exec
id: how-many-ways-1
def count_ways(amount, coins):
    """How many different handfuls of coins make the amount. Order does not matter."""
    if amount == 0:
        return 1
    if amount < 0 or not coins:
        return 0
    return count_ways(amount - coins[0], coins) + count_ways(amount, coins[1:])

print(count_ways(6, TOKENS))
```

```predict
type: number

How many different handfuls will the cell count for 6?
```

There are four possibilities. We can use six `1`s, three `1`s and a
`3`, two `3`s, or two `1`s and a `4`.

The function makes a similar split using the first value in the list.
One branch takes a token worth `coins[0]` and keeps all the values
available. The other rules out that value altogether with `coins[1:]`.
Each handful belongs to exactly one branch.

Reaching zero now counts as **one** way to finish. We add nothing more
to the handful. Returning zero here would erase every successful
combination from the count.

Could we use the amount alone as a cache key? With `3` left to make,
`[1, 3, 4]` gives two ways and `[3, 4]` gives just one. The next
function keeps track of which values are still available as well.

```python exec
id: how-many-ways-2
def count_ways_cached(amount, coins, cache=None):
    """count_ways, remembering each (amount, coins left) it has answered."""
    if cache is None:
        cache = {}
    if amount == 0:
        return 1
    if amount < 0 or not coins:
        return 0
    key = (amount, len(coins))
    if key not in cache:
        cache[key] = (count_ways_cached(amount - coins[0], coins, cache)
                      + count_ways_cached(amount, coins[1:], cache))
    return cache[key]

print(count_ways_cached(100, ORDINARY_COINS))
```

With coins from 1 cent to 50 cents, there are 4,562 ways to make €1.
Within this call, we only ever drop values from the front of the list.
So `len(coins)` tells us exactly which values remain. Two unrelated
lists of the same length wouldn't give us that guarantee.

## Choosing a strategy

For the original question about the fewest tokens, we can compare the
work each method does with the conclusion we can draw from the result.

| Method | What does the function do? | What do we learn? |
|---|---|---|
| Brute force | Tries every sequence that fits | The minimum, or that no combination works |
| Memoization | Reuses answers for smaller amounts | The same result while repeating less work |
| Greedy | Sorts the values and repeatedly takes the largest that fits | The count for one combination, or that the shortcut got stuck |

Brute force makes a useful check on small examples. Caching takes space
for a dictionary but makes larger searches practical. Greedy avoids
exploring alternatives. To rely on greedy for a minimum, we'd need a
reason why the rule works for our particular coin values.

### Your turn

Suppose a vending machine gives change from 1 to 99 cents using the six
values in `ORDINARY_COINS`. Assume there's always enough of each coin. How
could we check **every** possible amount before the first sale?

If the machine runs out of one kind of coin, which part of the check
would you revisit?

## Your world

Let's look for counterexamples. The goal is a function
`greedy_gaps(limit, coins)` that returns a list of the amounts from `1`
to `limit` inclusive where greedy uses more coins than necessary, in
increasing order.

Each set here includes `1`, so greedy can always finish. An empty list
means the two counts agree throughout the range we checked. The
comparison uses `fewest_tokens_greedy` and `fewest_tokens_cached` from
above.

<div class="dl-world" data-world="mazes-and-dungeons">

Gems are worth 1, 5, 6 or 9 gold. Starting with a 9 works well for 10
gold. How far can we push the same idea before a pair of smaller gems
wins?

```python exec
id: your-world-1--mazes-and-dungeons
DUNGEON_GEMS = [1, 5, 6, 9]


def greedy_gaps(limit, coins):
    """Every amount up to limit where greedy uses more coins than it needs."""
    # Your code here.
```

```hint
Try pairing a 5 with a 6. How would greedy make the same total? In a
loop over `range(1, limit + 1)`, save the amount whenever the greedy
count is larger.
```

```inputs
greedy_gaps(30, DUNGEON_GEMS)
len(greedy_gaps(100, DUNGEON_GEMS))
greedy_gaps(100, [1, 2, 5, 10, 20, 50])
```

```solution
def greedy_gaps(limit, coins):
    """Every amount up to limit where greedy uses more coins than it needs."""
    return [amount for amount in range(1, limit + 1)
            if fewest_tokens_greedy(amount, coins) != fewest_tokens_cached(amount, coins)]
---
The first gap is at 11 gold. A 5 and a 6 beat `9 + 1 + 1`. At 12, two
6s save two gems compared with `9 + 1 + 1 + 1`. There are 10 gaps
up to 30 and 40 up to 100. The cent coins give an empty list up to 100.
```

</div>

<div class="dl-world" data-world="maps-and-networks">

The stamp values are the first four square numbers, 1, 4, 9 and 16
cents. For 18 cents we could start with the largest square or use the
same smaller square twice. Where else does the largest square cost us
space on the envelope?

```python exec
id: your-world-1--maps-and-networks
STAMPS = [1, 4, 9, 16]


def greedy_gaps(limit, coins):
    """Every amount up to limit where greedy uses more coins than it needs."""
    # Your code here.
```

```hint
For 18 cents, compare the number of stamps in `16 + 1 + 1` with the
number in `9 + 9`. A loop can collect the amounts where the first
count, from greedy, is larger than the minimum.
```

```inputs
greedy_gaps(30, STAMPS)
len(greedy_gaps(100, STAMPS))
greedy_gaps(100, [1, 2, 5, 10, 20, 50])
```

```solution
def greedy_gaps(limit, coins):
    """Every amount up to limit where greedy uses more coins than it needs."""
    return [amount for amount in range(1, limit + 1)
            if fewest_tokens_greedy(amount, coins) != fewest_tokens_cached(amount, coins)]
---
At 18 cents, two 9s beat a 16 and two 1s. The first gap comes even
earlier. Three 4s make 12, while greedy takes a 9 and three 1s. The
list has 7 amounts up to 30 and 38 up to 100. With the cent coins the
list stays empty up to 100.
```

</div>

<div class="dl-world" data-world="collections">

In Ireland before decimalisation, a shilling was worth 12 pence, a
florin 24 and a half crown 30. Our selection also includes the penny,
threepence and sixpence.

Four shillings can fit in two coins. How many coins would we use if we
started with a half crown? The first test goes up to 60 pence so we can
see what happens on either side of four shillings.

```python exec
id: your-world-1--collections
OLD_COINS = [1, 3, 6, 12, 24, 30]


def greedy_gaps(limit, coins):
    """Every amount up to limit where greedy uses more coins than it needs."""
    # Your code here.
```

```hint
The functions work in pence, so four shillings is `4 * 12`. Compare the
two counts for that amount. You can repeat the comparison for each
amount up to and including `limit`, collecting the amounts where greedy
uses more.
```

```inputs
greedy_gaps(60, OLD_COINS)
len(greedy_gaps(100, OLD_COINS))
greedy_gaps(100, [1, 2, 5, 10, 20, 50])
```

```solution
def greedy_gaps(limit, coins):
    """Every amount up to limit where greedy uses more coins than it needs."""
    return [amount for amount in range(1, limit + 1)
            if fewest_tokens_greedy(amount, coins) != fewest_tokens_cached(amount, coins)]
---
Two florins make 48 pence. Greedy takes a half crown, a shilling and a
sixpence. The same extra coin shows up from 48 to 53 pence. At 54 a
half crown and a florin work together. There are 12 gaps up to 100
pence, compared with none up to 100 cents for the cent coins.
```

</div>

<div class="dl-world" data-world="puzzles">

What difference can one unit make? The coins in `DRAGON_COINS` are
worth 1, 6 and 10. The earlier set had a 7 in place of the 6. Which set
would you expect to give more gaps in the first 100 amounts?

```python exec
id: your-world-1--puzzles
DRAGON_COINS = [1, 6, 10]


def greedy_gaps(limit, coins):
    """Every amount up to limit where greedy uses more coins than it needs."""
    # Your code here.
```

```hint
Use the same loop for either set of values by passing `coins` to both
functions. Once you have the list of gaps, you can compare its length
with `len(greedy_gaps(100, [1, 7, 10]))`.
```

```inputs
greedy_gaps(30, DRAGON_COINS)
len(greedy_gaps(100, DRAGON_COINS))
greedy_gaps(100, [1, 2, 5, 10, 20, 50])
```

```solution
def greedy_gaps(limit, coins):
    """Every amount up to limit where greedy uses more coins than it needs."""
    return [amount for amount in range(1, limit + 1)
            if fewest_tokens_greedy(amount, coins) != fewest_tokens_cached(amount, coins)]
---
Two 6s make 12, where greedy uses a 10 and two 1s. There are 12 gaps up
to 30. Up to 100, the set with a 6 has 54 gaps, exactly twice the 27 we
find with a 7. The cent coins have none in the same range.

Does the set with more gaps also have the biggest gap? The practice
page gives us a way to check.
```

</div>

## Where to read more

Cormen, T. H., Leiserson, C. E., Rivest, R. L. and Stein, C. (2022).
*Introduction to Algorithms* (4th ed.). MIT Press. Chapter 14 covers
dynamic programming, including how to solve a problem by reusing
answers to smaller problems. Chapter 15 covers greedy algorithms, with examples
of how to prove a greedy choice is safe.

Spanning Tree (2020). *How to Count Dice Rolls: An Introduction to Dynamic
Programming.* <https://www.youtube.com/watch?v=oifN-YVlrq8>. It counts the
ways dice can add to a total. First it tries everything, then it
remembers answers in a table. These are the same two steps this page
takes with coins. The video is about nine minutes long.
