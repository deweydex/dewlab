---
title: "Making change: brute force, memoization and greedy algorithms — Practice"
practice_for: three-ways-to-make-change
year: "2026-2027"
version: 2026.12.27.1
worlds:
  mazes-and-dungeons: Gems worth 1, 5, 6 or 9 gold.
  maps-and-networks: Stamps worth 1, 4, 9 or 16 cents.
  collections: Irish coins from the penny to the half crown.
  puzzles: A coin puzzle with two sets of values.
---

# Making change: brute force, memoization and greedy algorithms — Practice

Two coin sets can make the greedy shortcut fail in different ways. One
might cost an extra coin quite often. The other might go wrong less
often but cost three extra coins at once. We'll compare both kinds of
mistake.

You could start with a small total by hand or go straight to the
comparison in problem 8. The worked answers are there to open when
you'd like to compare approaches.

## Tools

Running this cell makes the three functions available on this page.
There's no printed output yet. Each value in `coins` or `TOKENS` stands
for an unlimited supply of tokens worth a positive whole number.

```python exec
id: tools-1
TOKENS = [1, 3, 4]

def fewest_tokens_brute_force(amount, denominations):
    if amount == 0:
        return 0
    best = None
    for coin in denominations:
        if coin <= amount:
            rest = fewest_tokens_brute_force(amount - coin, denominations)
            if rest is not None and (best is None or rest + 1 < best):
                best = rest + 1
    return best

def fewest_tokens_cached(amount, denominations, cache=None):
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

def fewest_tokens_greedy(amount, denominations):
    remaining = amount
    count = 0
    for coin in sorted(denominations, reverse=True):
        while remaining >= coin:
            remaining -= coin
            count += 1
    return count if remaining == 0 else None
```

## Checking the guarantee

**1.** With tokens worth `1`, `3` and `4`, how close can we get to `10`
using just two tokens? That gives us a starting point for predicting
the minimum.

```python exec
id: checking-the-guarantee-1
print(fewest_tokens_brute_force(10, TOKENS))
```

```predict
type: number

What will the cell print?
```

<details class="dl-answer"><summary>why</summary>

Even two `4`s only reach `8`. Three tokens can make `10` with `4 + 3 + 3`, so the cell prints `3`. The combination shows three is enough. The
limit on two tokens shows why we can't do better.

</details>

**2.** A search reaches zero when the tokens already chosen make the
exact total. What should the function return to the call that chose the
last token?

```python exec
id: checking-the-guarantee-2
print(fewest_tokens_cached(0, TOKENS))
```

```predict
type: number

What will the cell print?
```

<details class="dl-answer"><summary>why</summary>

The cell prints `0`. Zero is the *base case*, a question the function
can answer directly. In a longer search, the call that chose the
last token would add one to this zero.

Without the two lines for `amount == 0`, the loop at zero would find no
token small enough to fit. The function would return `None`, treating a
successful finish as a dead end.

</details>

## When the shortcut fails

**3.** Let's measure the cost of the shortcut. For
`extra_tokens(amount, coins)`, the result we want is the number of
extra tokens greedy uses above the minimum. A match gives `0`. If
greedy can't finish, the function should return `None`.

For a first check, try making `8` with `[1, 4, 5]` in two ways. How
much does starting with the `5` cost?

```python exec
id: when-the-shortcut-fails-1
def extra_tokens(amount, coins):
    """How many more tokens greedy uses than it needs, or None if it gets stuck."""
    # Your code here.
```

```hint
What would happen if we tried to subtract a number from `None`? You can
check the result of `fewest_tokens_greedy` before using
`fewest_tokens_cached` to find the difference.
```

```inputs
extra_tokens(8, [1, 4, 5])
extra_tokens(6, [1, 3, 4])
extra_tokens(41, [1, 2, 5, 10, 20, 50])
extra_tokens(6, [3, 4])
```

```solution
def extra_tokens(amount, coins):
    """How many more tokens greedy uses than it needs, or None if it gets stuck."""
    greedy = fewest_tokens_greedy(amount, coins)
    if greedy is None:
        return None
    return greedy - fewest_tokens_cached(amount, coins)
---
The four results are `2`, `1`, `0` and `None`. For `8`, greedy takes
four tokens (`5 + 1 + 1 + 1`) where two `4`s would do. For `6` with
`[1, 3, 4]`, greedy needs one extra token. At 41 cents the counts
agree. Without a `1` in the last example, greedy can't finish.
```

**4.** Now we have only `3`s and `4`s. Before running the next cell,
predict what `print(fewest_tokens_greedy(5, [3, 4]))` will show. How
about a target of `6`?

You can try both calls in the cell below, then replace
`fewest_tokens_greedy` with `fewest_tokens_brute_force`. Which of the
two totals is impossible?

```python exec
id: when-the-shortcut-fails-2
hint: After taking a 4, how much is left in each case? Compare the value of remaining with the condition in the last line of fewest_tokens_greedy.
```

<details class="dl-answer"><summary>answer</summary>

Greedy returns `None` both times. Taking a `4` leaves `1` or `2`, and
neither remainder can be made with the available values. The last line
returns a count only when `remaining == 0`.

For `5`, brute force also returns `None`. A single token falls short
and two tokens make at least `6`. For `6`, brute force finds `3 + 3`
and returns `2`. A greedy search can get stuck even when a solution
exists.

</details>

## Counting the work

**5.** How many times does the brute-force function run, including the
opening call? Let's write `brute_calls(amount, coins)` to return the
count without calling `fewest_tokens_brute_force` itself.

For a target of `3` with `[1, 3, 4]`, one branch starts with a `1` and
one with a `3`. You could sketch those calls first. The recursive
counter follows the same branches as the original search, so the small
test amounts are useful here.

```python exec
id: counting-the-work-1
def brute_calls(amount, coins):
    """How many calls fewest_tokens_brute_force makes for this amount."""
    # Your code here.
```

```hint
Each call counts as one, even when no token fits. For each token small
enough to use, how many calls would you add for the amount left over? A
loop or `sum` can combine the counts.
```

```inputs
brute_calls(10, TOKENS)
brute_calls(20, TOKENS)
brute_calls(6, [1])
```

```solution
def brute_calls(amount, coins):
    """How many calls fewest_tokens_brute_force makes for this amount."""
    return 1 + sum(brute_calls(amount - coin, coins) for coin in coins if coin <= amount)
---
The counts are 168 for `10` and 20,736 for `20`. With only a `1` token,
there's just one path. For `6` we visit 6, 5, 4, 3, 2, 1 and 0, making
seven calls.

For the sketch at `3`, the opening call counts once. Taking a `1` leads
to calls for 2, 1 and 0. Taking a `3` leads straight to another call
for 0. That's five calls altogether.
```

**6.** A handful of two `1`s and a `2` makes `4`. How many different
orders can we put those three tokens in?

This time `count_orders(amount, coins)` should count every sequence
that makes the target, including sequences using other handfuls. For
example, `1, 1, 2` and `2, 1, 1` count separately.

```python exec
id: counting-the-work-2
def count_orders(amount, coins):
    """How many different orders of coins make the amount."""
    # Your code here.
```

```hint
Group the sequences by their first token. Once you've chosen a token,
the same question applies to the remaining amount. When we reach zero,
we've completed one sequence. How does that differ from counting how
many more tokens we need?
```

```inputs
count_orders(4, [1, 2])
count_orders(10, [1, 2])
count_orders(6, [1, 3, 4])
```

```solution
def count_orders(amount, coins):
    """How many different orders of coins make the amount."""
    if amount == 0:
        return 1
    return sum(count_orders(amount - coin, coins) for coin in coins if coin <= amount)
---
For `4`, the `2` can go first, second or last among the two `1`s. Four
`1`s and a pair of `2`s give two more sequences, making five. For `10`
there are 89.

With `[1, 2]`, every sequence starts with a `1` or a `2` when the total
is at least two. So each count is the sum of the previous two counts.
Starting at a target of zero we get the Fibonacci numbers 1, 1, 2, 3,
5, 8, 13 and so on.

For `6` with `[1, 3, 4]`, the four handfuls give nine orders. Six `1`s
and two `3`s each give one order. A `3` among three `1`s gives four,
and a `4` among two `1`s gives three.
```

**A puzzle in the call counts.** The brute-force counts for `[1, 3, 4]`
hide a pattern. At targets 10 and 12 we get $168 = 13^2 - 1$ and
$441 = 21^2$. The next Fibonacci number after 13 and 21 is 34.

If the counts alternate between one less than a square and a square,
what would you expect at 14 and 16? You could check with `brute_calls`
from problem 5 or use the table in the lesson.

<details class="dl-answer"><summary>how far does the pattern go?</summary>

At 14 we get $34^2 - 1 = 1{,}155$. At 16 we get $55^2 = 3{,}025$. The
pattern holds to the end of the table, with 89, 144, 233 and 377 as the
next four numbers to square. The table gives us evidence for a pattern.
Explaining why the pattern continues is a further challenge.

</details>

## Reading the trade-off

**7.** Caching and greedy choices both save work. Why does the cached search
still find the minimum whenever a solution exists? An example where
greedy misses the minimum could help make your case.

<details class="dl-answer"><summary>answer</summary>

The cached function still compares every first token that fits. With an
unlimited supply of the same tokens, the fewest needed for the
remainder depends only on the amount left. A lookup gives the same
answer as another search.

Greedy commits to one choice. With `[1, 3, 4]` and a target of `6`,
taking the `4` rules out `3 + 3` straight away.

</details>

## Your world

**8.** How many extra coins can the greedy shortcut cost us in a given
range? Each set below includes `1`, so we can always make the exact
total.

For `worst_gap(limit, coins)`, we'll check amounts from `1` to `limit`
inclusive. The result is a pair `(extra, amount)` giving the largest
number of extra coins and the **first** amount where the gap reaches
that size. If the counts always agree, the result should be `(0, None)`.

You can use `extra_tokens` from problem 3 if you've written it, or
compare the two functions in Tools directly.

<div class="dl-world" data-world="mazes-and-dungeons">

The gems are worth 1, 5, 6 and 9 gold. At 12 and 13 gold, greedy starts
with a 9. If the two amounts tie for the worst gap, which amount should
we keep?

```python exec
id: your-world-1--mazes-and-dungeons
DUNGEON_GEMS = [1, 5, 6, 9]


def worst_gap(limit, coins):
    """(extra coins, first amount) for greedy's worst mistake up to limit."""
    # Your code here.
```

```hint
Compare the counts at 12 and 13. When you visit the amounts in
increasing order, should an equal gap replace the one you've already
recorded?
```

```inputs
worst_gap(100, DUNGEON_GEMS)
worst_gap(30, DUNGEON_GEMS)
worst_gap(100, [1, 7, 10])
```

```solution
def worst_gap(limit, coins):
    """(extra coins, first amount) for greedy's worst mistake up to limit."""
    worst = (0, None)
    for amount in range(1, limit + 1):
        extra = fewest_tokens_greedy(amount, coins) - fewest_tokens_cached(amount, coins)
        if extra > worst[0]:
            worst = (extra, amount)
    return worst
---
At 12 gold, `9 + 1 + 1 + 1` uses two more gems than `6 + 6`. At 13,
both combinations gain a `1`, so the gap stays the same. We keep the
earlier amount. The result is `(2, 12)` for both limits. With
`[1, 7, 10]`, five coins against two at 14 give `(3, 14)`.
```

</div>

<div class="dl-world" data-world="maps-and-networks">

For the square stamps worth 1, 4, 9 and 16 cents, a letter needing 18
cents can take two 9s. Could choosing the largest stamp ever cost us
**two** extra stamps by the time we reach 100 cents?

```python exec
id: your-world-1--maps-and-networks
STAMPS = [1, 4, 9, 16]


def worst_gap(limit, coins):
    """(extra coins, first amount) for greedy's worst mistake up to limit."""
    # Your code here.
```

```hint
At 18 cents, the gap is one stamp. Look for an earlier gap of the same
size as well as a larger one. Starting from `(0, None)`, which part of
the pair should you compare with each new gap?
```

```inputs
worst_gap(100, STAMPS)
worst_gap(30, STAMPS)
worst_gap(100, [1, 7, 10])
```

```solution
def worst_gap(limit, coins):
    """(extra coins, first amount) for greedy's worst mistake up to limit."""
    worst = (0, None)
    for amount in range(1, limit + 1):
        extra = fewest_tokens_greedy(amount, coins) - fewest_tokens_cached(amount, coins)
        if extra > worst[0]:
            worst = (extra, amount)
    return worst
---
The result is `(1, 12)` for both limits. Three 4s beat `9 + 1 + 1 + 1`.
Greedy needs an extra stamp again at 18, but no amount up to 100 costs
two extra stamps. For `[1, 7, 10]`, the gap reaches three at 14, giving
`(3, 14)`.
```

</div>

<div class="dl-world" data-world="collections">

One half crown was worth 30 pence and a florin was worth 24. If we test
only up to the value of the largest coin, could we miss a problem with
two florins?

```python exec
id: your-world-1--collections
OLD_COINS = [1, 3, 6, 12, 24, 30]


def worst_gap(limit, coins):
    """(extra coins, first amount) for greedy's worst mistake up to limit."""
    # Your code here.
```

```hint
Start with `(0, None)`. If every gap through 30 pence is zero, the
starting pair should survive. What changes when the range includes `24 + 24`?
```

```inputs
worst_gap(100, OLD_COINS)
worst_gap(30, OLD_COINS)
worst_gap(100, [1, 7, 10])
```

```solution
def worst_gap(limit, coins):
    """(extra coins, first amount) for greedy's worst mistake up to limit."""
    worst = (0, None)
    for amount in range(1, limit + 1):
        extra = fewest_tokens_greedy(amount, coins) - fewest_tokens_cached(amount, coins)
        if extra > worst[0]:
            worst = (extra, amount)
    return worst
---
Up to 30 pence the result is `(0, None)`. Up to 100 the result is `(1, 48)`. Two florins make 48 pence, while greedy takes a half crown, a
shilling and a sixpence. With `[1, 7, 10]` the gap reaches three coins
at 14, giving `(3, 14)`.
```

</div>

<div class="dl-world" data-world="puzzles">

Up to 100, greedy uses extra coins for 54 amounts with `[1, 6, 10]` and
only 27 with `[1, 7, 10]`. Which set gives the larger single mistake?

```python exec
id: your-world-1--puzzles
DRAGON_COINS = [1, 6, 10]


def worst_gap(limit, coins):
    """(extra coins, first amount) for greedy's worst mistake up to limit."""
    # Your code here.
```

```hint
You only need to keep the largest difference so far and the first
amount where you found it. Try comparing four 6s with the coins greedy
chooses for 24.
```

```inputs
worst_gap(100, DRAGON_COINS)
worst_gap(30, DRAGON_COINS)
worst_gap(100, [1, 7, 10])
```

```solution
def worst_gap(limit, coins):
    """(extra coins, first amount) for greedy's worst mistake up to limit."""
    worst = (0, None)
    for amount in range(1, limit + 1):
        extra = fewest_tokens_greedy(amount, coins) - fewest_tokens_cached(amount, coins)
        if extra > worst[0]:
            worst = (extra, amount)
    return worst
---
With a 6, both limits give `(2, 24)`. Four 6s make 24, while greedy
uses two 10s and four 1s. With a 7, we get `(3, 14)`. Two 7s beat a 10
and four 1s. The set with half as many gaps produces the bigger single
mistake.
```

</div>

## From earlier

**9.** In a [dictionary](tutorial:looking-things-up-by-name), a key
tells us where to look for a value. Here the key and the value are both
`2`. Once you've checked your prediction, try changing only the second
line to `cache[2] = 3`. Will either part of the output change?

```python exec
id: from-earlier-1
cache = {}
cache[2] = 2
print(3 in cache, 2 in cache)
```

```predict
type: choice

What will the cell print?

- False True
- True True
  - An amount can have an answer even if the cache has no entry for it yet.
- False False
  - The assignment creates an entry for the key `2` in the empty dictionary.
```

<details class="dl-answer"><summary>why</summary>

Both runs print `False True`. The test `3 in cache` looks for a key of
`3`. Changing the stored value leaves `2` as the only key, so only `2 in cache` succeeds. The cached function uses the same test to decide
whether to reuse an answer.

</details>

## Where to read more

SimonDev (2021). *What can "The Simpsons" teach us about Dynamic
Programming?* <https://www.youtube.com/watch?v=6z4ePR7YYa8>. SimonDev
shows a few problems that repeat the same work, and shows how
remembering answers saves it. The video is about fifteen minutes long.
