---
title: "Hops that add: logarithms of a product, and the slide rule — Practice"
practice_for: hops-that-add
year: "2026-2027"
version: 2026.09.27.2
worlds:
  numbers: Normal numbers, like 3 and 10.
  squiggles: Shapes like ♡ and △, which can stand for any number.
  letters: Letters like b and n, which can stand for any number.
---

# Hops that add: logarithms of a product, and the slide rule — Practice

How much can you work out from the spacing of the marks on
these rulers? We’ll use them to multiply, divide and estimate
part of a hop.

In **Numbers**, some questions ask for the missing factor.
In **Squiggles** and **Letters**, you might be looking for the
exponent instead. Here each shape or letter used as a base
stands for a number greater than 1.

<img src="two-rulers.svg" alt="Two rulers, one above the other, with their 1s at the same place. The top ruler is blue and the bottom one is yellow. Each is marked 1 to 10. The marks are not evenly spaced: the gap from 1 to 2 is the widest, and the gaps get smaller towards 10.">

## 1. Same or different?

```question
id: same-or-different-1
type: multiple-choice
answer: 1

Which two of these expressions give the same number of hops?

First, hops(10 → 100 × 1000).

Second, hops(10 → 100) + hops(10 → 1000).

Third, hops(10 → 100) × hops(10 → 1000).

- The first and the second
  - 100 × 1000 is 100,000, which is 5 hops. And 2 + 3 is 5.
- The first and the third
  - 2 × 3 is 6. But 100,000 has 5 zeros, so it is 5 hops.
- The second and the third
  - 2 + 3 is 5, and 2 × 3 is 6.
```

## 2. Fill the gap

<div class="dl-world" data-world="numbers">

```question
id: fill-the-gap-1--numbers
type: fill-in-the-blank

hops(2 → 16) is 4, and hops(2 → 128) is 7. So 16 times
{8|112|3}
is 128.
```

</div>

<div class="dl-world" data-world="squiggles">

```question
id: fill-the-gap-1--squiggles
type: fill-in-the-blank

hops($\heartsuit \to \heartsuit^4 \times \heartsuit^\square$) is 7. So □ is
{3|11|28}.
```

</div>

<div class="dl-world" data-world="letters">

```question
id: fill-the-gap-1--letters
type: fill-in-the-blank

hops($b \to b^4 \times b^k$) is 7. So $k$ is
{3|11|28}.
```

</div>

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. The first factor accounts for four of the seven hops.
   How many are left?
2. Which is missing in your example, a factor or an exponent?
3. If you need the factor, where would the remaining hops take
   you from 1?

What factor could replace the question mark in hops(2 → 32 × ?)
to give a total of eight hops?

</details>

<details class="dl-answer"><summary>one way through it</summary>

There are three hops left. In **Numbers** that gives us a
factor of $2^3 = 8$, so $16 \times 8 = 128$. The other two
versions ask for the exponent itself. Both □ and $k$ stand
for 3, since $4 + 3 = 7$.

</details>

## 3. Continue the pattern

The mark for 3 is just before the middle of the ruler, about
0.48 of the way along. Where does multiplying by 10 take us?

| Number | 3 | 30 | 300 | 3000 |
|---|---|---|---|---|
| hops(10 → number) | about 0.48 | about 1.48 | ? | ? |

```question
id: continue-the-pattern-1
type: fill-in-the-blank

hops(10 → 300) is about
{2.48|48|0.48}.

hops(10 → 3000) is about
{3.48|4.48|1440}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. From 3 to 30 is one whole hop of ×10. Which part of the
   decimal changes?
2. How many more hops take us from 30 to 300? And from 300
   to 3,000?

How far would we be from 1 if we carried on to 3,000,000?

</details>

## 4. Match three ways

<div class="dl-world" data-world="numbers">

```question
id: match-three-ways-1--numbers
type: multiple-choice
answer: 1

Which of these says the same thing as hops(10 → 10² × 10⁴) = 6?

- $10^2 \times 10^4 = 10^6$
  - Two hops of ×10, then four more, make six hops.
- $10^2 \times 10^4 = 10^8$
  - Eight would come from multiplying the exponents. How many
    factors of 10 are there altogether?
- $10^2 + 10^4 = 10^6$
  - 100 + 10,000 is 10,100. The numbers multiply.
```

</div>

<div class="dl-world" data-world="squiggles">

```question
id: match-three-ways-1--squiggles
type: multiple-choice
answer: 1

Which of these says the same thing as hops(♡ → ♡² × ♡⁴) = 6?

- $\heartsuit^2 \times \heartsuit^4 = \heartsuit^6$
  - Two hops of ×♡, then four more, make six hops.
- $\heartsuit^2 \times \heartsuit^4 = \heartsuit^8$
  - What would you get if you wrote out two hearts followed
    by four more, with a multiplication sign between each pair?
- $\heartsuit^2 + \heartsuit^4 = \heartsuit^6$
  - This adds the values of the two powers. Which operation
    joins them in the question?
```

</div>

<div class="dl-world" data-world="letters">

```question
id: match-three-ways-1--letters
type: multiple-choice
answer: 1

Which of these says the same thing as hops(b → b² × b⁴) = 6?

- $b^2 \times b^4 = b^6$
  - Two hops of ×b, then four more, make six hops.
- $b^2 \times b^4 = b^8$
  - Multiplying 2 and 4 gives 8. How many copies of $b$ would
    you see if you wrote out both factors?
- $b^2 + b^4 = b^6$
  - With $b = 2$, this starts with 4 + 16. How does that
    compare with 4 × 16?
```

</div>

We can describe the pattern in words too. When we multiply
powers of the same base, we add their exponents.

## 5. Closer to 0, to a half, or to 1?

On the bottom ruler, the distance from 1 to 10 represents one
hop of ×10. Which marks sit close to the middle?

```question
id: closer-to-1
type: fill-in-the-blank

hops(10 → 9) is closer to
{1|a half|0}.

hops(10 → 3) is closer to
{a half|0|1}.

hops(10 → 1.2) is closer to
{0|a half|1}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

The middle mark is halfway(10), about 3.16. How close are 3
and 9 to that point? For 1.2, it might help to picture the
space between the first two marks.

Where would you put 2 in the same comparison?

</details>

<details class="dl-answer"><summary>one way through it</summary>

Reading from left to right, 1.2 is about 0.08 of the way along,
3 is about 0.48 and 9 is about 0.95. So the nearest points are
the start, the middle and the end respectively.

</details>

## 6. Where on the ruler?

Together, the distances for 2 and 5 fill the ruler because
$2 \times 5 = 10$. The mark for 2 is about 0.3 of the way along.

```question
id: where-on-the-ruler-1
type: multiple-choice
answer: 1

Where does 5 sit on the ruler?

- After the middle, about 0.7 of the way along
  - 0.3 + 0.7 is 1. The two hops together make one whole hop.
- In the middle, because 5 is half of 10
  - On a scale running from 0 to 10 in equal steps, 5 would be
    halfway. Here the halfway mark is about 3.16.
- Before the middle
  - 5 is bigger than halfway(10), which sits in the middle.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

The distance for 2 takes up about 0.3 of a hop. How much more
would make a whole hop?

You could use the same reasoning for $4 \times 2.5 = 10$.
If 4 is about 0.6 of the way along, where would 2.5 sit?

</details>

## 7. Reading the slide rule

In this picture, the top ruler has slid along. Its 1 sits over the
bottom 2.

<img src="two-times-three.svg" alt="The two rulers again. The blue top ruler has slid to the right, so its 1 sits over the 2 on the yellow bottom ruler. Dashed lines mark two places. One is the top 1 over the bottom 2, labelled 1 over 2. The other is the top 3 over the bottom 6, labelled 3 over 6.">

```question
id: reading-the-slide-rule-1
type: fill-in-the-blank

The top 4 sits over the bottom
{8|6|10}.

The bottom 10 lines up with the top
{5|8|10}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. The top 1 sits over the bottom 2. Which factor does that
   slide give us?
2. Which number on the top ruler would we multiply by that
   factor to reach 10?
3. What happens when we try to read the result under the top 6?

Imagine sliding the top 1 over the bottom 3. Which mark would
now sit under the top 3?

</details>

<details class="dl-answer"><summary>one way through it</summary>

The top 4 sits over 2 × 4, which is 8. The bottom 10 is under the
top 5, because 2 × 5 is 10. The top 6 is past the end of the bottom
ruler, because 2 × 6 is 12, and the bottom ruler stops at 10.

</details>

## 8. Checking a worked example {#8-what-went-differently-here}

Does the following argument work?

> hops(10 → 100 × 1000) is hops(10 → 100) × hops(10 → 1000). That is
> 2 × 3, which is 6.

Which step would you keep, and which would you change?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. How many zeros are there in the product of 100 and 1,000?
2. Starting at 1, how many hops of ×10 would give that result?
3. Which operation on the counts 2 and 3 agrees with your check?

</details>

<details class="dl-answer"><summary>one way through it</summary>

The two counts are right. It takes two hops to reach 100, then
three more to multiply by 1,000. The multiplication sign between
the counts should be a plus. Five hops take us to 100,000.
Six would take us all the way to a million.

</details>

## 9. Two paths, one answer

<div class="dl-world" data-world="numbers">

```question
id: two-paths-one-answer-1--numbers
type: fill-in-the-blank

Path 1: 4 × 8 × 16 is
{512|28|128}.

hops(2 → 512) is
{9|24|256}.

Path 2: hops(2 → 4) + hops(2 → 8) + hops(2 → 16) is 2 + 3 + 4, which is
{9|24|28}.
```

</div>

<div class="dl-world" data-world="squiggles">

```question
id: two-paths-one-answer-1--squiggles
type: fill-in-the-blank

Path 1: ♡² × ♡³ × ♡⁴ is
{♡⁹|♡²⁴|3♡⁹}.

hops(♡ → ♡⁹) is
{9|24|♡}.

Path 2: 2 + 3 + 4 is
{9|24|28}.
```

</div>

<div class="dl-world" data-world="letters">

```question
id: two-paths-one-answer-1--letters
type: fill-in-the-blank

Path 1: b² × b³ × b⁴ is
{b⁹|b²⁴|3b⁹}.

hops(b → b⁹) is
{9|24|b}.

Path 2: 2 + 3 + 4 is
{9|24|28}.
```

</div>

The cell checks the same example in all three worlds. For ♡
or $b$, we’ve chosen 2. Which `print` call works out the
product first?

The loop counts whole hops until it reaches or passes the target.
For this loop, let’s use whole numbers greater than 1 for
the base and targets of at least 1.
With a base of 1, the loop could keep running indefinitely.

```python exec
id: two-paths-one-answer-2
def hops(base, target):
    position = 1
    count = 0
    while position < target:
        position = position * base
        count = count + 1
    return count

print(hops(2, 4 * 8 * 16))
print(hops(2, 4) + hops(2, 8) + hops(2, 16))
```

<details class="dl-answer"><summary>one way through it</summary>

The first calculation multiplies $4 \times 8 \times 16$ to
get 512. Nine doublings from 1 take us there. The second adds
the three counts, $2 + 3 + 4$. Both lines print 9.

Each factor here is a power of 2. What would happen if we
changed the 4 to a 3 and the 8 to a 5 in both lines?

</details>

## 10. A stretch: sliding back

Multiplying adds hops. Dividing takes hops away.

```question
id: a-stretch-sliding-back-1
type: fill-in-the-blank

hops(10 → 1000 ÷ 10) is 3 − 1, which is
{2|4|100}.

hops(2 → 32 ÷ 4) is 5 − 2, which is
{3|7|8}.
```

How would the slide rule show $8 \div 2$? Imagine placing the
top 2 over the bottom 8. Which mark is now below the top 1?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

On the top ruler, go back from 2 to 1. That halves the number.
The same distance on the bottom ruler takes us back from 8 to
which number?

What would you line up to find $9 \div 3$?

</details>

<details class="dl-answer"><summary>one way through it</summary>

The top 1 sits over the bottom 4. We can check by reading the
same pair of scales in the other direction. Doubling 4 takes
us back to 8.

</details>

## 11. An exact sum from two estimates? {#11-looks-scary-is-simple}

The distances for 4 and 25 are about 0.6 and 1.4 hops of ×10.
Can we find their sum exactly without working out any more
decimal places?

```question
id: looks-scary-is-simple-1
type: fill-in-the-blank

4 × 25 is
{100|29|425}.

So hops(10 → 4) + hops(10 → 25) is exactly
{2|1|3}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

Adding the rounded values gives us a useful guess. For an
exact answer, what product do the two distances represent?
How many whole hops would take us there?

Would the same argument work for hops(10 → 2) + hops(10 → 50)?

</details>

## 12. From earlier: folds

Starting with a single sheet of paper, how many folds in half
give us 32 layers? We call that number folds(32).

Since $32 = 4 \times 8$, how does folds(32) compare with
folds(4) + folds(8)?

<details class="dl-answer"><summary>answer</summary>

Two folds give us four layers. Three more folds multiply that
stack by eight, giving 32 layers in all. So folds(32) is
$2 + 3 = 5$.

</details>

## 13. From earlier: halfway

Suppose we want to get from 1 to 100 by multiplying by the
same number twice. Where will the first step take us? How many hops of ×10 take us
to halfway(100), and how many take us all the way to 100?

<details class="dl-answer"><summary>answer</summary>

Multiplying by 10 twice takes us from 1 to 100, so halfway(100)
is 10. We need one hop to reach 10 and two to reach 100.

</details>

## 14. Five of your own

What five problems would you put on a practice page? You
might include some of these.

- hops of ×10 for a product of three numbers
- two numbers that do not land on a stop, but whose product does
- a shape, like hops(△ → △⁵ × △⁷)
- a multiplication the slide rule in the pictures could show
- a division, by sliding back

Which one would you pair with a hint? What would you leave
for the reader to work out?
