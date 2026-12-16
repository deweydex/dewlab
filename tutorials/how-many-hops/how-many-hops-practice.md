---
title: "Counting hops: logarithms, how many times did we multiply? — Practice"
practice_for: how-many-hops
year: "2026-2027"
version: 2026.09.27.1
worlds:
  numbers: Normal numbers, like 3 and 10.
  squiggles: Shapes like ♡ and △, which can stand for any number.
  letters: Letters like b and n, which can stand for any number.
---

# Counting hops: logarithms, how many times did we multiply? — Practice

How many hops take us from 1 to a target? Sometimes we can count
them straight from the picture. Sometimes we need part of a hop.

On this page you can switch between numbers, shapes and letters
under the title. The examples change, but we're always looking for
the exponent. Each shape or letter used as a base stands for a
number greater than 1.

<img src="hops-of-ten.svg" alt="A number line with stops at 1, 10, 100 and 1,000. Above the line, three arcs, each labelled ×10, hop from 1 to 10, from 10 to 100 and from 100 to 1,000.">

## 1. Same or different?

```question
id: same-or-different-1
type: multiple-choice
answer: 2

We can count the zeros in 1,000, the digits in 1,000 or the hops
of ×10 from 1 to 1,000. Which two counts agree?

- The zeros and the digits
  - 1000 has 3 zeros. It has 4 digits, because the 1 is a digit too.
- hops(10 → 1000) and the zeros
  - Each hop of ×10 puts one zero on the end. Three hops, three zeros.
- hops(10 → 1000) and the digits
  - Three hops land on 1000. But 1000 has 4 digits.
```

## 2. A million

```question
id: a-million-1
type: fill-in-the-blank

1,000,000 has
{6|7|3}
zeros.

So hops(10 → 1,000,000) is
{6|7|100,000}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Start at 1. How many zeros does each hop of ×10 add?
2. Count the zeros in 1,000,000. How many hops would you need?

A million is $10^6$. What does the 6 count? Try the same idea
with a billion (1,000,000,000).

</details>

## 3. Hops of three

<div class="dl-world" data-world="numbers">

```question
id: hops-of-three-1--numbers
type: fill-in-the-blank

1 → 3 → 9 → 27 → 81. So hops(3 → 81) is
{4|27|5}.
```

</div>

<div class="dl-world" data-world="squiggles">

```question
id: hops-of-three-1--squiggles
type: fill-in-the-blank

△⁴ is △ × △ × △ × △. So hops(△ → △⁴) is
{4|△|16}.
```

</div>

<div class="dl-world" data-world="letters">

```question
id: hops-of-three-1--letters
type: fill-in-the-blank

k⁴ is k × k × k × k. So hops(k → k⁴) is
{4|k|16}.
```

</div>

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. If your example uses a shape or letter, try giving it the value 3.
2. Start at 1 and multiply by 3. Write down each stop.
3. When you reach 81, count the hops between the stops.

What would one more hop give you?

</details>

<details class="dl-answer"><summary>one way through it</summary>

The stops are 1, 3, 9, 27 and 81. There are four hops between
them. The 4 in $3^4 = 81$ counts those hops. With a shape or a
letter in place of 3, the exponent tells us the count in just the
same way.

</details>

## 4. Continue the pattern

<div class="dl-world" data-world="numbers">

hops(2 → 8) is 3. hops(2 → 4) is 2. hops(2 → 2) is 1.

```question
id: continue-the-pattern-1--numbers
type: fill-in-the-blank

The next one is hops(2 → 1), which is
{0|1|−1}.
```

</div>

<div class="dl-world" data-world="squiggles">

hops(♡ → ♡³) is 3. hops(♡ → ♡²) is 2. hops(♡ → ♡) is 1.

```question
id: continue-the-pattern-1--squiggles
type: fill-in-the-blank

The next one is hops(♡ → 1), which is
{0|1|♡}.
```

</div>

<div class="dl-world" data-world="letters">

hops(b → b³) is 3. hops(b → b²) is 2. hops(b → b) is 1.

```question
id: continue-the-pattern-1--letters
type: fill-in-the-blank

The next one is hops(b → 1), which is
{0|1|b}.
```

</div>

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Our first stop is 1. If the target is also 1, how far have
   we moved?
2. Check your answer against the pattern. What happens to the
   count each time the target moves back one stop?

On paper, try going one step further back. If a forward hop doubles
the number, what does a backward hop do? What could hops(2 → 1/2)
mean?

</details>

## 5. Any shape

How much of the calculation do you need to do before you know the
hop count?

<div class="dl-world" data-world="numbers">

```question
id: any-shape-1--numbers
type: fill-in-the-blank

7⁵ is 16,807. So hops(7 → 16,807) is
{5|7|35}.
```

</div>

<div class="dl-world" data-world="squiggles">

```question
id: any-shape-1--squiggles
type: fill-in-the-blank

hops(♡ → ♡⁵) is
{5|♡|5 × ♡}.
```

</div>

<div class="dl-world" data-world="letters">

```question
id: any-shape-1--letters
type: fill-in-the-blank

hops(n → n⁵) is
{5|n|5n}.
```

</div>

<details class="dl-answer"><summary>one way through it</summary>

Starting at 1, we multiply by the base five times. If the base is 7,
we land on $7^5 = 16807$. If the base is $\heartsuit$, we land on
$\heartsuit^5$. We can read the count straight from the exponent
in hops($\heartsuit \to \heartsuit^5$) or hops(n → n⁵).

</details>

## 6. Counting digits

Moving from 999 to 1,000 takes us from three digits to four.
Where's the next point at which we'll need an extra digit?

```question
id: counting-digits-1
type: fill-in-the-blank

5000 has
{4|3|5}
digits.

999,999 has
{6|5|7}
digits.

So hops(10 → 999,999) is between
{5 and 6|6 and 7|4 and 5}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. What's the smallest six-digit number? How many hops of ×10
   take you there?
2. The next hop takes you to a million. Which of these
   two stops is closer to 999,999?

How many digits would you need for 10 × 999,999?

</details>

## 7. What is between?

We can narrow down a hop count by finding the stops on either
side of the target.

```question
id: what-is-between-1
type: fill-in-the-blank

hops(10 → 50) is between
{1 and 2|4 and 5|5 and 50}.

hops(2 → 20) is between
{4 and 5|10 and 11|2 and 3}.

hops(10 → 5000) is between
{3 and 4|4 and 5|500 and 5000}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. For hops of ×2, the stops are 1, 2, 4, 8, 16, 32, …
2. Which two stops are on either side of 20?
3. How many hops take you from 1 to each of those stops?

Where would you place hops(2 → 100)?

</details>

## 8. Match three ways

<div class="dl-world" data-world="numbers">

```question
id: match-three-ways-1--numbers
type: multiple-choice
answer: 1

Which of these says the same thing as hops(2 → 32) = 5?

- $2^5 = 32$
  - Five hops of ×2, starting at 1, land on 32.
- $32 \div 2 = 16$
  - That is one hop backwards from 32.
- $5 \times 2 = 10$
  - Five lots of 2 give us 10. Five doublings from 1 take us further.
```

</div>

<div class="dl-world" data-world="squiggles">

```question
id: match-three-ways-1--squiggles
type: multiple-choice
answer: 1

Which of these says the same thing as hops(♡ → ♡³) = 3?

- $\heartsuit \times \heartsuit \times \heartsuit = \heartsuit^3$
  - Three hops of ×♡, starting at 1, land on $\heartsuit^3$.
- $\heartsuit + \heartsuit + \heartsuit = 3 \times \heartsuit$
  - The left side adds three hearts. What happens when we multiply
    them instead?
- $\heartsuit^3 \div \heartsuit = \heartsuit^2$
  - That is one hop backwards from $\heartsuit^3$.
```

</div>

<div class="dl-world" data-world="letters">

```question
id: match-three-ways-1--letters
type: multiple-choice
answer: 1

Which of these says the same thing as hops(b → b³) = 3?

- $b \times b \times b = b^3$
  - Three hops of ×b, starting at 1, land on $b^3$.
- $b + b + b = 3b$
  - The left side adds three copies of $b$. What happens when we
    multiply them instead?
- $b^3 \div b = b^2$
  - That is one hop backwards from $b^3$.
```

</div>

For a third way to describe the count, think of folding paper in
half. If your example uses a shape or a letter, take its value to
be 2. How many folds do you need, and how many layers will you
have?

## 9. What went differently here?

Here's one way we might try to find hops(2 → 16).

> 16 ÷ 2 is 8, so it must have taken eight hops of ×2 to reach 16.

What does the 8 tell us? Check the claim by starting at 1 and
doubling eight times.

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. In one row, we can write the hop counts from 0 to 8.
2. A second row can show the stops. We start with 1 under the 0
   and double as we go.
3. Which hop count sits above 16? Which stop sits below the hop
   count of 8?

</details>

<details class="dl-answer"><summary>one way through it</summary>

Eight hops take us to 256. The division 16 ÷ 2 gives the stop
just before 16, which is 8. To count the hops, look at the whole
journey from 1 through 2, 4 and 8 to 16. That takes four hops.

</details>

## 10. A counting machine

The Python machine starts at 1 and takes whole hops until it reaches
or passes the target. Which of the problems above could it answer
exactly?

This loop needs the position to grow with each hop. For the base
we'll use a whole number greater than 1, such as 2, 3 or 10. The
target can be any number from 1 upwards.

```python exec
id: a-counting-machine-1
def hops(base, target):
    position = 1
    count = 0
    while position < target:
        position = position * base
        count = count + 1
    return count

print(hops(3, 81))
print(hops(10, 1000000))
```

The two counts are 4 and 6. What happens if we add
`print(hops(10, 5000))`? How does the machine's answer fit with
the one you gave in question 7?

<details class="dl-answer"><summary>one way through it</summary>

After three hops we're at 1,000. A fourth takes us past 5,000
and on to 10,000. The machine counts all four hops. Question 7
asks how many hops take us exactly to 5,000, which is somewhere
between three and four.

</details>

## 11. A stretch: a very big number

How many digits does $2^{100}$ have? See if you can estimate the
answer before you run the cell. One useful starting point from
*Powers: the long way and the short way* is that $2^{10}$ is 1,024,
which is a little more than 1,000.

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Ten hops of ×2 take us just past three hops of ×10, since
   $2^{10}$ is about $10^3$.
2. Think of $2^{100}$ as ten copies of $2^{10}$ multiplied together.
3. Roughly how many hops of ×10 would that be? How many digits
   would you expect at that stop?

Try the same estimate for $2^{20}$.

</details>

Python can count the digits for you. `str` turns a number into text,
and `len` counts the characters in the text.

```python exec
id: a-stretch-a-very-big-number-1
print(len(str(2 ** 100)))
```

<details class="dl-answer"><summary>one way through it</summary>

Replacing each 1,024 with 1,000 gives us an estimate.
$2^{100}$ is $(2^{10})^{10}$, so our estimate is $1000^{10} = 10^{30}$.

That's a 1 followed by 30 zeros, or 31 digits. We've rounded down
ten times, so it's worth checking whether the actual number has
crossed the next stop. The cell counts 31 digits. Our estimate
was close enough.

</details>

## 12. From earlier: the golden beads

In *Powers: the long way and the short way*, we built a cube with
$10^3 = 1000$ golden beads. What is hops(10 → 1000)? Where can you
see the three hops in the cube?

<details class="dl-answer"><summary>answer</summary>

Ten beads make a row. Ten rows make a square of 100 beads, and
ten such squares make a cube of 1,000. Each step multiplies by
10, so hops(10 → 1000) is 3.

</details>

## 13. From earlier: halfway hops

In *Halfway powers*, we found halfway(10,000) by looking for a
number that gives 10,000 when multiplied by itself. That number
is 100. How does hops(10 → 100) compare with hops(10 → 10,000)?

<details class="dl-answer"><summary>answer</summary>

Two hops of ×10 take us from 1 to 100. Two more take us from
100 to 10,000. Taking the square root of 10,000 halves the hop
count from four to two.

</details>

## 14. Five of your own

Here are five starting points for problems of your own.

- Choose a large power of 10.
- Fold a sheet of paper in half a few times and count the layers.
- Pick a target between two stops.
- Use a shape, as in hops(△ → △¹²).
- Choose a number greater than 1 as both the base and the target.

Which problem would you solve by drawing the hops? Which could
you answer straight from the way you've written it?
