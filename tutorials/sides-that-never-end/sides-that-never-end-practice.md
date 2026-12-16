---
title: "Sides that never end: surds, the square root of 2 — Practice"
practice_for: sides-that-never-end
year: "2026-2027"
version: 2026.12.16.1
worlds:
  numbers: Normal numbers, like 3 and 10.
  squiggles: Shapes like ♡ and △, which can stand for any number.
  letters: Letters like b and n, which can stand for any number.
---

# Sides that never end: surds, the square root of 2 — Practice

How close is 1.4 to the diagonal of a square with sides of length 1?
We’ll use areas to check our estimates and look for ways to describe
the length exactly.

In a few problems, you can switch between numbers, shapes and letters.
The number in side(2) tells us the area of the square. A shape or
letter in the same position can stand for an area too.

## 1. Where on the line?

Imagine a number line marked at 1, 2 and 3. Where would you put
the side lengths of squares with areas 3, 5 and 8?

```question
id: where-on-the-line-1
type: fill-in-the-blank

side(3) is between 1 and {2|3|4}.

side(5) is between 2 and {3|4|5}.

side(8) is between {2|3|4} and 3.

side(8) is closer to {3|2}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Sides of length 1, 2 and 3 give areas of 1, 4 and 9.
2. An area of 3 lies between 1 and 4. Which two lengths does that
   put side(3) between?
3. Halfway between 2 and 3 is 2.5. How does 2.5 × 2.5 compare
   with 8? Which side of the halfway mark is side(8) on?

Where would side(15) go?

</details>

## 2. Which sides are whole?

Let’s take each whole number from 1 to 20 as the area of a square.
How many of those squares have a whole number as their side length?

For each area, the program tries whole lengths from 1 up to that
number. It prints a line each time the area matches.

```python exec
id: which-sides-are-whole-1
for area in range(1, 21):
    for side_length in range(1, area + 1):
        if side_length * side_length == area:
            print("side of", area, "is", side_length)
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. We could start with the lengths instead. Squaring 1 gives 1,
   squaring 2 gives 4 and squaring 3 gives 9.
2. What’s the first length whose square goes past 20?
3. How many whole lengths came before it, starting at 1?

If the areas ran from 1 to 100, how many lines would you expect?

</details>

<details class="dl-answer"><summary>answer</summary>

Four squares fit. Their side lengths are 1, 2, 3 and 4, giving
areas of 1, 4, 9 and 16. The next whole length, 5, would give an
area of 25.

</details>

## 3. Guess and check side(3)

We’ve placed side(3) between 1 and 2. Can we narrow the gap to a
hundredth? The cell starts with a guess of 1.7 for the length and
prints the area. You can change the number between the quotes.

```python exec
id: guess-and-check-side-3-1
from decimal import Decimal

guess = Decimal("1.7")
print(guess * guess)
```

`Decimal` lets Python square these short decimals exactly.

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. With a side of 1.7, does the area fall short of 3 or go past it?
2. What happens when you change the length to 1.73, then 1.74?
3. Which two lengths give areas on either side of 3?

What would you try next to narrow the gap to a thousandth?

</details>

<details class="dl-answer"><summary>one way through it</summary>

A side of 1.7 gives an area of 2.89, so we can increase the length.

- A side of 1.73 gives 1.73 × 1.73 = 2.9929.
- A side of 1.74 gives 1.74 × 1.74 = 3.0276.

The first area is below 3 and the second is above it. That puts
side(3) between 1.73 and 1.74.

</details>

## 4. Fill the gap

What do we get when we take the side length of a square and multiply
it by itself? Which answer will always work for the area shown?

<div class="dl-world" data-world="numbers">

```question
id: fill-the-gap-1--numbers
type: fill-in-the-blank

side(2) × side(2) = {2|4|1}

side(7) × side(7) = {7|49|14}
```

</div>

<div class="dl-world" data-world="squiggles">

```question
id: fill-the-gap-1--squiggles
type: fill-in-the-blank

side(♡) × side(♡) = {♡|♡ × ♡|2 × ♡}

side(△) × side(△) = {△|△ × △|2 × △}
```

</div>

<div class="dl-world" data-world="letters">

```question
id: fill-the-gap-1--letters
type: fill-in-the-blank

side(n) × side(n) = {n|n × n|2n}

side(k) × side(k) = {k|k × k|2k}
```

</div>

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Imagine a square with area 9. Each side has length 3.
2. Multiplying the length by itself gives 3 × 3. Where have we seen
   that number before?
3. If we leave the area as a symbol, what will we get when
   we square the side length?

</details>

## 5. The same, or different?

```question
id: the-same-or-different-1
type: fill-in-the-blank

side(8) and 2 × side(2) are {the same number|different numbers}.

side(8) and 4 are {different numbers|the same number}.

side(8) and side(2) + side(2) are {the same number|different numbers}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. In the larger tilted square from the lesson, each side runs
   along two diagonals. Each diagonal has length side(2).
2. How could you write the total length as a sum? As a product?
3. What area would a side of 4 give?

Would adding side(4) to side(4) give us side(8)?

</details>

## 6. The side of 18

In a grid of 6 by 6, the tilted square covers half the grid, so its
area is 18. Each side crosses 3 small squares from corner to corner.

What happens in other grids? Each shape or letter here stands for
a count of diagonals along one side, a positive whole number.

<div class="dl-world" data-world="numbers">

```question
id: the-side-of-18-1--numbers
type: fill-in-the-blank

side(18) = side(2 × 3 × 3) = {3|9|6} × side(2)

So side(18) is about {4.24|2.83|9}.
```

</div>

<div class="dl-world" data-world="squiggles">

```question
id: the-side-of-18-1--squiggles
type: fill-in-the-blank

side(2 × △ × △) = {△|△ × △|2 × △} × side(2)

side(2 × ★ × ★) = {★|★ × ★|2 × ★} × side(2)
```

</div>

<div class="dl-world" data-world="letters">

```question
id: the-side-of-18-1--letters
type: fill-in-the-blank

side(2 × m × m) = {m|m × m|2m} × side(2)

side(2 × p × p) = {p|p × p|2p} × side(2)
```

</div>

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. One diagonal has length side(2), about 1.414.
2. What length would 3 diagonals give us? Where does the 3 appear
   in 2 × 3 × 3?
3. In each expression, which number or symbol counts the diagonals?

How would you write side(32) as a multiple of side(2)?

</details>

## 7. Two paths to side(50)

We can write $50 = 2 \times 5 \times 5$. In a grid of 10 by 10 the
tilted square has area 50, with 5 diagonals along each side.

That gives us two ways to estimate side(50). We can multiply our
estimate of side(2) by 5, or we can let the program below work
directly from the area. How many decimal places will agree?

```python exec
id: two-paths-to-side-50-1
from decimal import Decimal

area = 50

side = Decimal(0)
step = Decimal(1)
for places in range(0, 21):
    while (side + step) * (side + step) <= area:
        side = side + step
    print(round(side, places))
    step = step / 10
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. The last line of output shows the program’s estimate of side(50).
2. To compare it with the other estimate, you can add
   `print(5 * Decimal("1.41421356237309504880"))` on a new line
   at the end of the cell, starting at the left margin.
3. When you run it again, how do the last two lines compare?

Could you use both methods for side(32)?

</details>

<details class="dl-answer"><summary>one way through it</summary>

Both give 7.07106781186547524400. All 20 places after the point
agree in this example.

We can also see why the *exact* lengths agree. The 5 diagonals fit
end to end along one side, so side(50) = 5 × side(2). That argument
holds however many digits we’ve calculated.

</details>

## 8. What went differently here?

We’ve found that 1.4 × 1.4 = 1.96. Can we write side(2) = 1.4?
What would you change to make the statement accurate?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. If 1.4 were the exact length, what area would we get?
2. How far is 1.96 from that area?
3. Would a slightly longer side bring us closer?

</details>

<details class="dl-answer"><summary>one way through it</summary>

The area is 0.04 short of 2, so the length 1.4 is a little too
small. We could write “side(2) is about 1.4” or use the symbol
for “approximately equal to”, side(2) ≈ 1.4.

What if we added 0.04 to the length? Would a side of 1.44 give
an area of exactly 2?

</details>

## 9. From earlier: the simplest name

In *Equivalent fractions: the same amount, different names* we
looked for different ways to write the same number. We can write
1.4 as $\frac{14}{10}$. What’s that fraction in its simplest form?

<details class="dl-answer"><summary>answer</summary>

Dividing the top and bottom by 2 gives $\frac{7}{5}$. We’ll use
that fraction to look at the diagonal again.

</details>

## 10. A stretch: a fraction for side(2)?

Squaring $\frac{7}{5}$ gives $\frac{49}{25}$, just $\frac{1}{25}$
short of 2. How close can we get with other fractions?

Python’s `Fraction(7, 5)` gives us $\frac{7}{5}$. The cell prints
its square as an exact fraction. You could change the two numbers
to test $\frac{17}{12}$, $\frac{41}{29}$ and $\frac{99}{70}$.
What pattern do you notice in the results?

```python exec
id: a-fraction-for-side-2-1
from fractions import Fraction

guess = Fraction(7, 5)
print(guess * guess)
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. We can write 2 as $\frac{50}{25}$. How far is 49 from twice 25?
2. For each new result, how does the top number compare with
   twice the bottom number?
3. What happens to the size of the gap as the bottom number grows?

How close would $\frac{577}{408}$ take us?

</details>

<details class="dl-answer"><summary>answer</summary>

After squaring each fraction, the top number is one more or one
less than twice the bottom number. Here’s how it works for the
first two.

$$\frac{49}{25} = 2 - \frac{1}{25} \qquad \frac{289}{144} = 2 + \frac{1}{144}$$

For $\frac{577}{408}$ the square is $\frac{332929}{166464}$,
just $\frac{1}{166464}$ above 2. Each gap is one part of a whole.
As the number of parts grows, each part gets smaller.

Could a fraction ever give us 2 exactly when we square it? The
examples can only tell us about the fractions we tried. Let’s
suppose we’ve found a fraction whose square is exactly 2 and
reduced it to its simplest form.

- Its top number squared would have to be twice its bottom number
  squared. That makes the top number even, since an odd number
  squared is odd.
- Squaring an even number gives a multiple of 4. There’s a factor
  of 2 in each copy we multiply.
- The bottom number squared is half of that multiple of 4, so
  it’s even too. That means the bottom number is even as well.

We could still divide the top and bottom by 2. That contradicts
our starting point, so no fraction can equal side(2) exactly.

</details>

## 11. Grouping the factors {#11-looks-scary-is-simple}

<div class="dl-world" data-world="numbers">

What is side(2 × 100 × 100)? How could you use the digits of
side(2) to estimate the length?

</div>

<div class="dl-world" data-world="squiggles">

How could you write side(2 × ♡ × ♡ × ♡ × ♡) as a multiple
of side(2)? What length would that give if ♡ stood for 10?

</div>

<div class="dl-world" data-world="letters">

How could you write side(2 × k × k × k × k) as a multiple
of side(2)? What length would that give if k stood for 10?

</div>

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. In problem 6, the area was 2 × 3 × 3. We had two copies of 3
   in the area and one in the length.
2. In 2 × 100 × 100, which number plays the same part as 3?
3. If you have four copies of the same symbol, how could you
   split them into two equal groups? What’s in one group?

</details>

<details class="dl-answer"><summary>one way through it</summary>

In the numerical example the area contains two copies of 100,
so the length contains one.

$$\text{side}(2 \times 100 \times 100) = 100 \times \text{side}(2)$$

Moving the decimal point in 1.41421356… two places to the right
gives about 141.421356. You can check the first few places with
`area = 20000` in the program from problem 7.

With four copies of a symbol, we can group them in pairs. A pair
appears twice in the area, so it appears once in the length.

- With shapes, the length is ♡ × ♡ × side(2).
- With letters, it’s k × k × side(2).

For a value of 10, each pair gives 100. That brings us back to
the same square as in the numerical example.

</details>

## 12. From earlier: square numbers

We use side(144) for the side length of a square with area 144
and edge(125) for the edge length of a cube with volume 125.
How many copies of each length would we multiply to check it?

```question
id: from-earlier-square-numbers-1
type: fill-in-the-blank

side(144) = {12|72|14}

edge(125) = {5|25|41}
```

## 13. The usual way to write it

We can write side(2) as $\sqrt{2}$ and side(8) as $2\sqrt{2}$.
For a positive whole number, its square root is a *surd* if we
can’t write that root as a fraction of two whole numbers.

```question
id: the-usual-way-to-write-it-1
type: fill-in-the-blank

√18 = {3√2|9√2|6√2}

√50 = {5√2|25√2|10√2}

Of √9, √10 and √16, the surd is {√10|√9|√16}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Which lengths did you find for side(18) and side(50) in
   problems 6 and 7?
2. How could you write those lengths using √2?
3. Which two of 9, 10 and 16 are square numbers? What does that
   tell you about their roots?

How would you write √32 using √2?

</details>

## 14. Five of your own

What would you like to try next? Here are some starting points
for making and solving five problems of your own.

- A tilted square sits inside a grid of 20 by 20. How long is a side?
- What changes in side(2 × ♡ × ♡) when you double the number
  that ♡ stands for?
- Which two lengths a hundredth apart have squares on either side of 7?
- How close can you get to 3 by squaring a fraction?

Which of your problems would you explain with a drawing? Which
would you check by squaring your answer?
