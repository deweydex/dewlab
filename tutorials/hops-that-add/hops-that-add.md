---
title: "Hops that add: logarithms of a product, and the slide rule"
year: "2026-2027"
version: 2026.12.16.1
worlds:
  numbers: Normal numbers, like 3 and 10.
  squiggles: Shapes like ♡ and △, which can stand for any number.
  letters: Letters like b and n, which can stand for any number.
---

# Hops that add: logarithms of a product, and the slide rule

How could we use addition to multiply two numbers? Let’s start
with a product we can check by counting zeros.

$$100 \times 1000 = 100{,}000$$

Starting at 1, two hops of ×10 take us to 100. We write that
as hops(10 → 100) = 2. To reach 1,000 from 1 takes three hops.
What happens to those counts when we multiply 100 by 1,000?

```question
id: a-hundred-times-a-thousand-1
type: multiple-choice
answer: 1

What is hops(10 → 100,000)?

- 5
  - 100,000 has five zeros. Each hop of ×10 puts one zero on the end.
- 6
  - Multiplying the two counts gives 2 × 3 = 6. Where would six
    hops of ×10 take us?
- 100,000
  - That’s the number we land on. How many times did we multiply
    by 10 to get there?
```

## Two hops, then three more

Imagine pausing at 100 after the first two hops. Multiplying
by 1,000 means taking three more hops of ×10 from there.

$$1 \xrightarrow{\times 10} 10 \xrightarrow{\times 10} 100 \xrightarrow{\times 10} 1000 \xrightarrow{\times 10} 10{,}000 \xrightarrow{\times 10} 100{,}000$$

```question
id: two-hops-then-three-more-1
type: fill-in-the-blank

hops(10 → 100) + hops(10 → 1000) is
{2 + 3|2 × 3|100 + 1000}.

That is
{5|6|1100}
hops in total.
```

The *product*{.term} of 100 and 1,000 is 100,000. We got there
by adding the two counts, 2 + 3. Would that still work if we
changed the size of a hop?

## Hops of two

This time we double with each hop. Three doublings take us
from 1 to 8. Two take us from 1 to 4. Where would we land if
we took those two extra hops starting at 8?

```question
id: hops-of-two-1
type: fill-in-the-blank

8 × 4 is
{32|12|16}.

hops(2 → 32) is
{5|6|16}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. What are the first three stops after 1 if we double each time?
2. From the third stop, where do two more doublings take us?
3. How does that compare with multiplying the third stop by 4?

What other pair of powers of 2 would get us to the same place?

</details>

We reach 32 in five doublings. We can split them into three
and two, or four and one. That gives us two ways to make the
same product, $8 \times 4$ and $16 \times 2$.

## The same fact, seen before

In *Multiplying powers: joining two stacks*, we counted how
many copies of the base we had. Each copy of 2 accounts for
one doubling. How would we write the five doublings as a power?

```question
id: the-same-fact-seen-before-1
type: multiple-choice
answer: 1

Which line says the same thing as
hops(2 → 8) + hops(2 → 4) = hops(2 → 32)?

- $2^3 \times 2^2 = 2^5$
  - Three hops of ×2, then two more, make five hops of ×2.
- $2^3 + 2^2 = 2^5$
  - Adding 8 and 4 gives 12. Which operation would take us
    from 8 to 32?
- $3 \times 2 = 6$
  - Two groups of three hops would give six hops. Here the
    second group has two.
```

The exponents tell us how many hops we took.
In $2^3 \times 2^2 = 2^{3+2}$, we can see the three doublings
to reach 8 and the two more that take us to 32.

## Your turn

In **Numbers**, the second example changes the base to 3.
In **Squiggles** and **Letters**, each symbol stands for a base
greater than 1. What can you work out without choosing its value?

<div class="dl-world" data-world="numbers">

```question
id: your-turn-1--numbers
type: fill-in-the-blank

hops(10 → 1000) is 3, and hops(10 → 10,000) is 4. So
hops(10 → 1000 × 10,000) is
{7|12|10,000,000}.

9 × 27 is 243. So hops(3 → 243) is
{5|6|243}.
```

</div>

<div class="dl-world" data-world="squiggles">

```question
id: your-turn-1--squiggles
type: fill-in-the-blank

hops(♡ → ♡⁴ × ♡³) is
{7|12|♡⁷}.

hops(△ → △ × △⁵) is
{6|5|△⁶}.
```

</div>

<div class="dl-world" data-world="letters">

```question
id: your-turn-1--letters
type: fill-in-the-blank

hops(b → b⁴ × b³) is
{7|12|b⁷}.

hops(n → n × n⁵) is
{6|5|n⁶}.
```

</div>

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Which number or symbol tells you what to multiply by each time?
2. For each factor, how many hops would take you there from 1?
   For example, 9 takes two hops of ×3. A single △ or a single
   $n$ takes one hop of its own base.
3. How could you combine those counts to reach the product?

</details>

What if we swapped the two factors? In the first example, the
pause would come after a different number of hops. Where would
we finish?

## A counting machine

The Python function below starts at 1 and counts whole hops
until it **reaches or passes** the target. For these examples
we’ll choose targets we can land on exactly.

The loop needs to move forwards. In this cell we’ll use whole
numbers greater than 1 for the base and targets of at least 1.
With a base of 1, the position would never change and the loop
could run forever.

```python exec
id: a-counting-machine-1
def hops(base, target):
    position = 1
    count = 0
    while position < target:
        position = position * base
        count = count + 1
    return count

print(hops(10, 100) + hops(10, 1000))
print(hops(10, 100 * 1000))
```

```predict
type: number

The first `print` adds two counts. The second counts the hops
to the product. What number will the second line display?
```

Both lines print 5. We can check our doubling example by
replacing the last two lines with `print(hops(2, 8) + hops(2, 4))`
and `print(hops(2, 8 * 4))`. How could you change just one factor
in both lines so that each result increases by one?

{{include: setup/zen-calm-check.md}}

## A ruler of hops

What would a ruler look like if equal distances meant equal
numbers of hops? Here are two copies of just such a ruler.
Where are the marks closest together?

<img src="two-rulers.svg" alt="Two rulers, one above the other, with their 1s at the same place. The top ruler is blue and the bottom one is yellow. Each is marked 1 to 10. The marks are not evenly spaced: the gap from 1 to 2 is the widest, and the gaps get smaller towards 10.">

From 1 to 10 is one whole hop of ×10. The mark for 2 shows how
far along that hop we are when we’ve doubled. The mark for 3
shows how far along we are when we’ve tripled.

```question
id: a-ruler-of-hops-1
type: fill-in-the-blank

hops(10 → 1) is
{0|1|10}.

hops(10 → 10) is
{1|10|0}.
```

The distance from 1 to any mark gives us its hop count.
For a number between 1 and 10 that’s a fraction of a hop.

## Not evenly spaced

```question
id: not-evenly-spaced-1
type: multiple-choice
answer: 1

Look at the bottom ruler. Which gap is wider, 1 to 2 or 9 to 10?

- 1 to 2
  - Going from 1 to 2 doubles the starting number. Going from
    9 to 10 takes a much smaller factor, 10/9.
- They are the same
  - Both pairs differ by 1. How do the factors compare?
- 9 to 10
  - Doubling 9 would take us all the way to 18.
    How much of that distance do we need to reach 10?
```

The gap from 1 to 2 is wider. Now compare the gaps from 1 to 2,
from 2 to 4 and from 4 to 8. Each move doubles the starting
number, so all three gaps have the same width.

## The middle of the ruler

```question
id: the-middle-of-the-ruler-1
type: multiple-choice
answer: 1

Which number sits in the middle of the ruler, half a hop from 1?

- About 3.16, which is halfway(10)
  - Two half hops make one whole hop of ×10, and 3.16 × 3.16 is about
    10.
- 5
  - 5 is half of 10. But two hops of ×5 go from 1 to 25, past 10.
- 5.5
  - 5.5 is halfway from 1 to 10 when we add. This ruler multiplies.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Suppose the number at the middle mark is $m$. The first
   half hop takes us from 1 to $m$.
2. The second half hop multiplies by $m$ again. Where should
   $m \times m$ land?
3. Would $m = 3$ put us just short of that point or beyond it?

How could we use the same idea to locate the quarter mark?

</details>

## Sliding the rulers

Now the top ruler slides to the right. Its 1 sits over the 2 on the
bottom ruler.

<img src="two-times-three.svg" alt="The two rulers again. The blue top ruler has slid to the right, so its 1 sits over the 2 on the yellow bottom ruler. Dashed lines mark two places. One is the top 1 over the bottom 2, labelled 1 over 2. The other is the top 3 over the bottom 6, labelled 3 over 6.">

```question
id: sliding-the-rulers-1
type: fill-in-the-blank

The top 3 sits over the bottom
{6|5|9}.
```

There are two distances to follow in the picture.

- Sliding the top ruler puts its 1 above the bottom 2. We’ve
  moved a distance of hops(10 → 2).
- Going from 1 to 3 on the top ruler adds hops(10 → 3).

Together those distances take us from 1 to 6 on the bottom
ruler. We can read the calculation straight off the two scales.

```question
id: sliding-the-rulers-2
type: multiple-choice
answer: 1

Sliding one ruler along the other adds two distances. What does that
do to the two numbers?

- It multiplies them
  - 2 × 3 is 6, and the top 3 sits over the bottom 6.
- It adds them
  - Adding 2 and 3 gives 5. Which mark is directly below the 3?
- It takes one away from the other
  - 3 − 2 is 1. The top 3 is far from the bottom 1.
```

## Two times four

Without sliding the ruler again, where would you expect the
top 4 to sit?

<img src="two-times-four.svg" alt="The two rulers again. The blue top ruler has slid to the right, so its 1 sits over the 2 on the yellow bottom ruler. Dashed lines mark two places. One is the top 1 over the bottom 2, labelled 1 over 2. The other is the top 4 over the bottom 8, labelled 4 over 8.">

```question
id: two-times-four-1
type: multiple-choice
answer: 1

Which calculation can we read from the two dashed lines?

- 2 × 4 = 8
  - The top 1 sits over 2, and the top 4 sits over 8.
- 2 + 4 = 6
  - Adding the two numbers would give 6. Which mark lines up
    with the 4?
- 4 − 2 = 2
  - The bottom 2 lines up with the start of the top ruler.
    Where does the top 4 line up?
```

A pair of sliding scales like these is called a *slide rule*.
In 1620 Edmund Gunter made a scale with marks spaced this way.
Around 1622 William Oughtred put two such scales together.

For centuries, engineers and scientists used slide rules to
multiply and divide. By about 1974, pocket calculators were
taking over.

```question
id: two-times-four-2
type: fill-in-the-blank

From 1622 to 1974 is
{about 350|about 35|about 3500}
years.
```

## A stretch: sliding back

The last picture also gives us a division. We know the product,
8, and one factor, 4. What was the other factor?

The top 4 is already over the bottom 8. This time we’ll read
back along the top ruler to its 1.

```question
id: a-stretch-sliding-back-1
type: fill-in-the-blank

The top 1 sits over the bottom
{2|4|12}.

So 8 ÷ 4 is
{2|4|12}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. The bottom 8 is hops(10 → 8) from the start of the scale.
2. Following the top ruler back from 4 to 1 takes away
   hops(10 → 4).
3. Which mark on the bottom ruler does that leave us above?

How could you read $6 \div 3$ from the earlier picture?

</details>

## The usual way to write it

We can describe the first slide using the notation we started with.

$$\text{hops}(10 \to 2 \times 3) = \text{hops}(10 \to 2) + \text{hops}(10 \to 3)$$

In standard notation, hops(10 → 2) is $\log_{10} 2$. We read
this as “log base 10 of 2”. The word *log* is short for
*logarithm*{.term}. Here’s the same slide written with logarithms.

$$\log_{10}(2 \times 3) = \log_{10} 2 + \log_{10} 3$$

The rule works for any two positive numbers $a$ and $b$.
When the base is understood, we can leave it out of the
notation. All three logarithms must use the same base.

$$\log(a \times b) = \log a + \log b$$

To find the logarithm of a product, we can add the logarithms
of its factors.

Earlier, our Python loop could only count whole hops. With
`import math` we can use `math.log10` to measure part of a hop
too. The first pair of calculations below checks the picture
for $2 \times 3$. The second checks $2 \times 4$.

```python exec
id: the-usual-way-to-write-it-1
import math

print(math.log10(2) + math.log10(3))
print(math.log10(6))
print(math.log10(2) + math.log10(4))
print(math.log10(8))
```

```predict
type: choice

Will the first two `print` calls show the same number?

- Yes, the same number
- No, different numbers
  - Both 2 and 3 are partway along the ruler. Does the rule
    depend on taking whole hops?
```

The first pair gives about 0.778, so the top 3 sits just over
three quarters of the way along the bottom ruler, above 6.
The second pair gives about 0.903. How well does that fit the
position of 8 in the second picture?

These are approximate distances. Python can round the last
digit differently when we change the examples.

{{include: setup/zen-calm-check.md}}

## Your rule, in your words

How does adding two lengths on a slide rule let us multiply?
You might use the picture of $2 \times 3$ to talk someone
through it or sketch the two distances in your notes.

<details class="dl-answer"><summary>one way to say it</summary>

Each length measures a number of hops. The first length takes
us from 1 to 2. Adding the length from 1 to 3 triples the
number we’ve reached, so we land on 6.

</details>

## Make your own

Which five problems would you choose for someone learning to
use the ruler? You could include a doubling, a product written
with shapes and a calculation that runs past the end of the
scale. How would you help someone spot that last one?

## Looking back

On the ruler, which gap has the same width as the one from
2 to 3? How could you check your choice by multiplying?

The program below gives us a puzzle. The first line of output
is 4 and the second is 3. Both are trying to count the hops
for $20 \times 50$. Where does the extra hop come from?

We can trace the last value of `position` for each target.
How might the program report “between 1 and 2” when it goes
past 20? For this experiment, we’ll keep the base at 10 and
use targets of at least 1.

```python challenge
# The counting machine counts whole hops, and passes a target it cannot land on.
def hops(base, target):
    position = 1
    count = 0
    while position < target:
        position = position * base
        count = count + 1
    return count

print(hops(10, 20) + hops(10, 50))
print(hops(10, 20 * 50))
```

## Read more

The page before this one on hops is
[Counting hops: logarithms, how many times did we multiply?](tutorial:how-many-hops).
The Simple English Wikipedia page on the
[slide rule](https://simple.wikipedia.org/wiki/Slide_rule) shows real
slide rules, and how they multiply and divide. The longer English page
on the [slide rule](https://en.wikipedia.org/wiki/Slide_rule) tells its
history, from Gunter and Oughtred to the calculators that replaced it.
