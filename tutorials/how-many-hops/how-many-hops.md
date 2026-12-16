---
title: "Counting hops: logarithms, how many times did we multiply?"
year: "2026-2027"
version: 2026.12.16.1
worlds:
  numbers: Normal numbers, like 3 and 10.
  squiggles: Shapes like ♡ and △, which can stand for any number.
  letters: Letters like b and n, which can stand for any number.
---

# Counting hops: logarithms, how many times did we multiply?

We start at 1. Each curve in the picture marks a *hop*{.term}.
On this line, one hop multiplies the number we're at by 10.

<img src="hops-of-ten.svg" alt="A number line with stops at 1, 10, 100 and 1,000. Above the line, three arcs, each labelled ×10, hop from 1 to 10, from 10 to 100 and from 100 to 1,000.">

```question
id: hops-of-ten-1
type: multiple-choice
answer: 1

How many hops of ×10 go from 1 to 1,000?

- 3
  - We go from 1 to 10, then to 100 and finally to 1,000.
- 4
  - There are four stops on the line. The hops are the curves between
    the stops.
- 1,000
  - 1,000 is the last stop. How many curves lead up to it?
```

## Counting the zeros

What changes each time we multiply by 10?

$$1 \xrightarrow{\times 10} 10 \xrightarrow{\times 10} 100 \xrightarrow{\times 10} 1000$$

Starting from 1, each hop adds a zero at the end. That gives us a
way to count the hops without drawing any curves.

```question
id: counting-the-zeros-1
type: fill-in-the-blank

100,000 has
{5|4|6}
zeros.

So it takes
{5|4|100,000}
hops of ×10 to go from 1 to 100,000.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. One hop takes us to 10. How many zeros does it have?
2. After two hops we're at 100. How many zeros are there now?
3. How does the pattern continue up to 100,000?

What if our target were 1 itself?

</details>

## A name for counting hops

Let's give this count a name.

$$\text{hops}(10 \to 1000) = 3$$

We read this as "three hops of ×10 to reach 1,000". We start at 1.
The 10 tells us what to multiply by each time. The arrow points to
the number we want to reach.

```question
id: a-name-for-counting-hops-1
type: fill-in-the-blank

hops(10 → 100) is
{2|10|100}.

hops(10 → 10,000) is
{4|5|1000}.

hops(10 → 10) is
{1|0|10}.
```

We can read the same fact in two directions.

- $10^3 = 1000$ tells us where three hops of ×10 land.
- hops(10 → 1000) = 3 tells us how many hops of ×10 it takes to get there.

## Hops of two

Now each hop multiplies by 2.

<img src="hops-of-two.svg" alt="A number line with stops at 1, 2, 4, 8 and 16. Above the line, four arcs, each labelled ×2, hop from each stop to the next.">

```question
id: hops-of-two-1
type: multiple-choice
answer: 1

What is hops(2 → 16)?

- 4
  - Four doublings take us from 1 through 2, 4 and 8 to 16.
- 8
  - Dividing 16 by 2 gives 8. That tells us where we were one hop
    earlier. How many hops took us from 1 to 8?
- 5
  - There are five stops on the line. The hops are the curves between
    them.
```

Each time we fold a sheet of paper in half, we double the number
of layers. The numbers follow the same pattern as the stops on
this line. We used this idea in
[Powers: the long way and the short way](tutorial:the-long-way).

We'll use *folds* as a short name for counting hops of ×2.

$$\text{folds}(16) = \text{hops}(2 \to 16) = 4$$

```question
id: hops-of-two-2
type: fill-in-the-blank

folds(32) is
{5|16|6}.

folds(64) is
{6|32|8}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Start with the four folds that give you 16 layers.
2. How many layers would one more fold give you?
3. What would happen if you folded once more?

How many folds would give 1,024 layers? You could carry on the
pattern on paper.

</details>

{{include: setup/zen-calm-check.md}}

## Hops of any size

We've tried hops of ×10 and hops of ×2. What changes if we choose
a different number?

The choice of world under the title lets you try this with numbers,
shapes or letters. Each shape or letter stands for a fixed number
greater than 1. You might try 3 first.

<div class="dl-world" data-world="numbers">

```question
id: hops-of-any-size-1--numbers
type: fill-in-the-blank

1 → 3 → 9 → 27. So hops(3 → 27) is
{3|9|27}.

5³ is 125. So hops(5 → 125) is
{3|5|25}.
```

</div>

<div class="dl-world" data-world="squiggles">

```question
id: hops-of-any-size-1--squiggles
type: fill-in-the-blank

♡³ is ♡ × ♡ × ♡. So hops(♡ → ♡³) is
{3|♡|1}.

hops(★ → ★⁷) is
{7|★|14}.
```

</div>

<div class="dl-world" data-world="letters">

```question
id: hops-of-any-size-1--letters
type: fill-in-the-blank

b³ is b × b × b. So hops(b → b³) is
{3|b|1}.

hops(n → n⁷) is
{7|n|14}.
```

</div>

In a power like $5^3$, the 3 tells us how many times to multiply
by 5, starting at 1. We know the hop count before we've even
worked out where we'll land.

## A counting machine

Let's try counting whole hops in Python. The *base*{.term} is the
number we multiply by each time. The *target* is where we want to
land.

The machine starts at `position = 1` with `count = 0`. While the
position is below the target, it takes another hop and adds one
to the count.

To keep moving towards a larger target, the base has to be greater
than 1. For these experiments we'll use whole numbers such as 2, 3
or 10 for the base and a target of at least 1.

```python exec
id: a-counting-machine-1
def hops(base, target):
    position = 1
    count = 0
    while position < target:
        position = position * base
        count = count + 1
    return count

print(hops(10, 1000))
print(hops(2, 16))
print(hops(2, 1024))
```

```predict
type: number

What will the last line print for the number of doublings from
1 to 1,024?
```

The first two results, 3 and 4, match the pictures. The last is 10,
because $2^{10}$ is 1,024. To try hops of ×3, change the last line to
`print(hops(3, 81))`.

Here's one to think through on paper only. If every hop multiplied
by 1, where would we be after ten hops? Would the loop ever stop
if the target were 10?

## A hop that does not land

Can we land on 5,000 by taking whole hops of ×10 from 1?

$$1000 \xrightarrow{\times 10} 10000$$

We can imagine taking part of the hop from 1,000 to 10,000.
Where would that put our count?

```question
id: a-hop-that-does-not-land-1
type: multiple-choice
answer: 1

What can we say about hops(10 → 5000)?

- It is between 3 and 4
  - Three hops land on 1,000. Four hops land on 10,000. We pass
    5,000 on the way.
- It is 500
  - Dividing 5,000 by 10 takes us one hop backwards to 500.
- It is exactly 4
  - Four hops land on 10,000. That takes us past 5,000.
```

```python exec
id: a-hop-that-does-not-land-2
print(hops(10, 5000))
```

```predict
type: choice

What will the Python counting machine print for `hops(10, 5000)`?

- 4
- 3
  - After three hops the machine is at 1,000. What does the loop
    do when the position is still below 5,000?
- Something between 3 and 4
  - We need part of the fourth hop to land on 5,000. How much does
    the code add to `count` each time?
```

The machine prints 4. At 1,000, `position < target` is still true.
It takes another whole hop, lands on 10,000 and stops.

The machine tells us when we first **reach or pass** 5,000. We want
to know how many hops would take us **exactly to** 5,000. That's
three whole hops and part of a fourth.

Is the count closer to three or to four? Where would three and a
half hops take us?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Two half hops together must multiply by 10. What number
   multiplied by itself gives 10? You may remember it from
   [Halfway powers: fractional exponents, two half steps make one](tutorial:halfway-steps).
2. A half hop multiplies by $\sqrt{10}$. Starting from 1,000, that
   takes us to about 3,162.
3. Is 5,000 before or after that point?

Where would 2,000 sit in relation to the halfway point?

</details>

## Counting digits

The first stop, 1, already has one digit. Each whole hop of ×10
adds another. Three hops take us to 1,000, the first number with
four digits.

Every whole number from 1,000 to 9,999 has four digits. It's only
at the next stop, 10,000, that we need a fifth.

That gives us a way to count the digits in any positive whole
number. We count the whole hops of ×10 we can take from 1 without
going past our number, then add 1 for the digit we started with.

```question
id: counting-digits-1
type: fill-in-the-blank

12,345 has
{5|4|6}
digits.

So hops(10 → 12,345) is between
{4 and 5|5 and 6|3 and 4}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Which two powers of 10 lie on either side of 12,345?
2. Count the hops from 1 to each of those stops.
3. How many digits do you need to write the smaller stop?

How many digits does a whole number have if we reach it in more
than eight hops of ×10, but fewer than nine?

</details>

## The usual way to write it

Here's how you might see our first result written in a maths book.

$$\log_{10} 1000 = 3$$

Read this as "the log to base 10 of 1,000 is 3". *Log* is short for
*logarithm*. The small 10 is the base. The logarithm gives us the
missing exponent in $10^{?} = 1000$.

Here, $10^3 = 1000$, so $\log_{10} 1000 = 3$. For the paper folds,
$2^4 = 16$, so $\log_2 16 = 4$.

What about a target between two stops? The first line below,
`import math`, lets us use Python's `math.log10` and `math.log2`.
Compare the last result with the one from our counting machine.

```python exec
id: the-usual-way-to-write-it-1
import math

print(math.log10(1000))
print(math.log2(16))
print(math.log10(5000))
```

Python displays the first two results as `3.0` and `4.0`. They're
the same counts we found earlier. The last result, about `3.699`,
puts 5,000 closer to four hops than to three.

Our counting machine can only take whole hops. The logarithm tells
us how much of that last hop we need as well. You can use either
hops(10 → 5000) or $\log_{10} 5000$ to write that number.

What about a base between 0 and 1? On paper, two hops of ×0.5
take us from 1 to 0.5 and then to 0.25. That's a logarithm too,
$\log_{0.5}(0.25) = 2$. Our Python loop is designed to count
upwards, so we'll leave this example on paper.

{{include: setup/zen-calm-check.md}}

## Your rule, in your words

Choose a number at least 1 for ♡. How would you explain hops(10 → ♡)
to someone who's seen the picture but hasn't met the notation?
You could try saying it aloud or writing it in the Notes panel.

<details class="dl-answer"><summary>one way to say it</summary>

Starting at 1, how many hops of ×10 take us to ♡? That's the
exponent in $10^{?} = \heartsuit$. If ♡ is 5,000, we need three
whole hops and part of a fourth.

</details>

## Make your own

Try making five hop problems of your own. You might include one
with folds, one with a shape such as hops(△ → △⁹), and one where
the target falls between two stops. Which would you give to someone
else to try first?

## Looking back

Why does counting the zeros work for 1,000? Would it work for
5,000 too?

With a base of 10, the counting machine below gives 4 for both
5,000 and 10,000. How could we change it to print "between 3 and 4"
for 5,000 and still print 4 for 10,000? One place to look is the
value of `position` after the last hop.

As before, we'll use whole numbers greater than 1 for the base
and targets of at least 1.

```python challenge
# Count hops of the base, starting at 1, until we reach the target.
def hops(base, target):
    position = 1
    count = 0
    while position < target:
        position = position * base
        count = count + 1
    return count

print(hops(10, 5000))
```

## Read more

The [short introduction to logarithms](https://simple.wikipedia.org/wiki/Logarithm)
on Simple English Wikipedia uses the usual notation. For more on
hops of ×10 and their history, see the article on the
[common logarithm](https://en.wikipedia.org/wiki/Common_logarithm).
