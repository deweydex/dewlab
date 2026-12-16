---
title: "Sides that never end: surds, the square root of 2"
year: "2026-2027"
version: 2026.12.16.1
worlds:
  numbers: Normal numbers, like 3 and 10.
  squiggles: Shapes like ♡ and △, which can stand for any number.
  letters: Letters like b and n, which can stand for any number.
---

# Sides that never end: surds, the square root of 2

How long is the line from one corner of a square to the opposite
corner? We can find out by making that line the side of another
square.

In the smaller grid on the left, the shaded square joins the midpoints
of the four sides. Pick one of the four small squares in that grid.

<img src="tilted-squares.svg" alt="Two grids of small squares. On the left, a grid 2 squares by 2, labelled grid of 4. Inside it is a shaded square, tilted on its corner, labelled tilted square: 2. Each side of the tilted square goes from corner to corner across one small square. On the right, a grid 4 squares by 4, labelled grid of 16, with a bigger tilted square inside it, labelled tilted square: 8.">

```question
id: tilted-squares-1
type: multiple-choice
answer: 2

How much of that small square is shaded?

- All of it
  - Each outside corner of the grid is unshaded. Look at the two
    triangles on either side of the line in your small square.
- Half of it
  - The line across the small square cuts it into two triangles
    of equal size. One is shaded.
- A quarter of it
  - Each small square takes up a quarter of the grid. Within that
    small square, how do the two triangles compare?
- Three quarters of it
  - Imagine folding the small square along the line. The unshaded
    triangle fits exactly over the shaded one.
```

## Counting half squares

In the grid on the left, the tilted square covers half of each of
the 4 small squares. Imagine moving the shaded triangles together.

```question
id: counting-half-squares-1
type: fill-in-the-blank

4 halves make {2|4|8} whole small squares.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Take two shaded triangles and fit them together to make a square.
2. How many triangles are left?
3. Can you make another square with them?

How many squares could you make from 8 of these triangles?

</details>

The amount of flat space a shape covers is its *area*. We’ll use one
small square as our unit of area. The whole grid on the left has
area 4, and the tilted square inside it has area 2.

## A square with area 2

In [Undoing a square: square roots, the side of a square](tutorial:the-side-of-a-square),
we wrote side(9) = 3 for a square of 9 beads with 3 along each side.
We can use the same shorthand here. The tilted square has area 2,
so we’ll call its side length side(2).

Let’s measure lengths in units of one small square’s side. A line
joining opposite corners of a square is called a *diagonal*.

```question
id: a-square-with-area-2-1
type: multiple-choice
answer: 3

Which length matches a side of the tilted square on the left?

- 1 small square long
  - A square with side 1 has area 1 × 1 = 1. The tilted square has
    area 2.
- 2 small squares long
  - A square with side 2 has area 2 × 2 = 4. That is the whole grid.
- The diagonal of one small square
  - Each side goes corner to corner across one small square.
- Half a small square long
  - Half a unit would take us only halfway along the edge of a
    small square. The diagonal is longer than the whole edge.
```

Each side of the tilted square runs from corner to corner across a
small square. That gives us a way to see the length side(2).

## Between 1 and 2

We know what side(2) looks like. To put it on a number line,
let’s compare the areas we get with sides of length 1 and 2.

$$1 \times 1 = 1 \qquad 2 \times 2 = 4$$

```question
id: between-1-and-2-1
type: multiple-choice
answer: 4

Where does side(2) lie on the number line?

- It is 1
  - With sides of length 1, the square would have area 1.
- It is 2
  - 2 × 2 is 4, the whole grid. That is too big.
- It is 1.5
  - Halfway between 1 and 2 is a useful place to try. Squaring 1.5
    gives 2.25, so we can move a little to the left.
- It is between 1 and 2
  - 1 × 1 is too small, and 2 × 2 is too big. So side(2) is somewhere
    between.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. We’re looking for a positive number that gives 2 when squared.
2. Which of the two areas above is less than 2?
3. As the side of a square gets longer, what happens to its area?

Where would you put side(5)? You could start with squares of
side 2 and side 3.

</details>

## Guess and check

We can narrow the gap by trying lengths between 1 and 2. Let’s start
with 1.4 and see what happens if we add a *digit*{.term} after the
decimal point. A digit is one of the symbols 0 to 9.

$$1.4 \times 1.4 = 1.96 \qquad 1.41 \times 1.41 = 1.9881$$

Both areas fall short of 2. The second is closer, so there’s room to
try a slightly longer side. In the program below, Python’s `Decimal`
reads the digits between the quotes. It can square these short
decimals exactly.

```python exec
id: guess-and-check-1
hint: 1.41 × 1.41 was 1.9881. Will a guess a little bigger go past 2? Make a guess now, or run the cell and see.
from decimal import Decimal

guess = Decimal("1.414")
print(guess * guess)
```

```predict
type: choice

Where do you think 1.414 × 1.414 will land?

- A little less than 2
  - The square of 1.414 is 1.999396. How much closer is that to 2
    than the square of 1.41?
- Exactly 2
  - The result starts with 1.999. Rounding it to two decimal
    places gives 2.00, but the full result is a little smaller.
- A little more than 2
  - Increasing the side does increase the area. We still have a
    little way to go before the area reaches 2.
```

Try replacing `"1.414"` with `"1.4142"` and running the program
again. Then try `"1.415"`. Which of those guesses takes the area
past 2?

```question
id: guess-and-check-2
type: fill-in-the-blank

1.414 × 1.414 = 1.999396. So side(2) is more than {1.414|1.415|2}.

1.415 × 1.415 = 2.002225. So side(2) is less than {1.415|1.414|1}.
```

{{include: setup/zen-calm-check.md}}

## One more digit each time

We’ve pinned side(2) down to a gap of one thousandth. To narrow
that gap further, we can give Python the job of trying the next
digit.

The program starts at 0 and takes steps of 1 for as long as the
square of the next guess would be at most 2. Then it takes steps
of 0.1, then 0.01, and so on. Each line shows how far it got with
that size of step.

```python exec
id: one-more-digit-each-time-1
hint: So far the digits are 1.414. Will they continue 1.41414…, or do something else? Make a guess now, or run the cell and see.
from decimal import Decimal

area = 2
side = Decimal(0)
step = Decimal(1)
for places in range(0, 21):
    while (side + step) * (side + step) <= area:
        side = side + step
    print(round(side, places))
    step = step / 10
```

```predict
type: choice

The program shows the first 20 places after the decimal point.
What do you think happens to the digits of side(2) if we keep
going beyond those places?

- They will stop after a few digits
  - For 1/4 we can stop at 0.25. We can check a guess for side(2)
    by squaring it to see if we’ve reached 2.
- They will repeat a pattern, over and over
  - The 3 in 1/3 = 0.333… repeats forever. In 1/11 = 0.090909…
    a pair of digits repeats. How would we know if a pattern lasted?
- They will not stop, and will not repeat
  - A digit can turn up many times. The question is whether a
    whole block of digits repeats forever.
```

You might spot the same digit several times in the output. The 4s
in 1.414 are an example. That’s different from a block of digits
repeating forever.

There’s a limit to the number of digits `Decimal` can use in
a calculation. Let’s keep the loop at 20 places and try changing
the area instead. For `area = 4`, what changes in the output
after the first line? What stays the same?

<details class="dl-answer"><summary>What each line does</summary>

- `area = 2` sets the area of the square.
- `side` holds our current guess and `step` tells us how much to add.
- `range(0, 21)` starts with 0 decimal places and ends with 20.
- The `while` loop tests the next guess before it adds the step.
  The sign `<=` means “less than or equal to”.
- `print(round(side, places))` shows the result at that stage.
- `step = step / 10` makes the step a tenth as large for the next
  pass through the loop.

</details>

Twenty places show us how close we’ve come. Could the digits
still settle into a pattern later on?

Every decimal that ends or eventually repeats can be written as
a fraction. In problem 10 on the practice page, we’ll see why
no fraction of two whole numbers can equal side(2). That’s how
we know the digits go on without settling into a repeating pattern.

```question
id: one-more-digit-each-time-2
type: multiple-choice
answer: 2

The program shows 1.4142135623 after 10 decimal places. Is that
exactly side(2)?

- Yes, ten places is exact
  - Check the next line of output. There’s a 7 in the next place,
    so the length increases a little.
- No, its square is a tiny bit less than 2
  - 1.4142135623 × 1.4142135623 is about 1.9999999998. The next
    digits add a tiny bit more.
- No, its square is a tiny bit more than 2
  - The program checks each increase first. If the area would go
    past 2, the program tries smaller steps.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Compare 1.4142135623 with the number on the next line.
2. Did that next step increase the length?
3. Could the program have taken that step if the area had reached 2?

You can check by squaring 1.4142135623 in the first program.

</details>

## A bigger tilted square

The grid on the right is 4 squares across and 4 squares down.
Imagine folding each of the four unshaded corners in towards the
centre. Together they would cover the tilted square exactly.

```question
id: a-bigger-tilted-square-1
type: fill-in-the-blank

The grid has 16 small squares. The tilted square covers half the grid.
So its area is {8|4|16}.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Each row has 4 small squares. How many are in all 4 rows?
2. The tilted square and the four corners together cover the grid.
3. If both parts have the same area, how much belongs to each?

What area would the tilted square have in a grid of 6 by 6?

</details>

The tilted square has area 8, so its side is side(8).

## Two diagonals long

Trace a side of the larger tilted square. It runs along a diagonal
of one small square and then along a diagonal of the next. Each
diagonal has length side(2), so we can write

$$\text{side}(8) = 2 \times \text{side}(2)$$

```question
id: two-diagonals-long-1
type: fill-in-the-blank

side(2) is about 1.414. So side(8) is about {2.828|1.414|4}.
```

We can check the first 20 decimal places in two ways. In the
program under “One more digit each time”, try `area = 8` and run
it again. Compare the last line with the result below,
where we double our estimate of side(2) from the first run.

```python exec
id: two-diagonals-long-2
from decimal import Decimal

print(2 * Decimal("1.41421356237309504880"))
```

Both give 2.82842712474619009760. The two diagonals in the picture
explain why the lengths are equal, however many digits we write down.

## More tilted squares

In a grid of 6 by 6, the tilted square has area 18. Its side runs
along 3 diagonals, giving us side(18) = 3 × side(2).

There’s a clue in the way we can write the area, $18 = 2 \times 3 \times 3$.
The 3 occurs twice in the area and once in the length. How would you
write the length for a different number of diagonals?

Here a heart or a letter stands for a count of diagonals, so we use
positive whole numbers.

<div class="dl-world" data-world="numbers">

```question
id: more-tilted-squares-1--numbers
type: fill-in-the-blank

side(2 × 10 × 10) = {10|100|20} × side(2)
```

</div>

<div class="dl-world" data-world="squiggles">

```question
id: more-tilted-squares-1--squiggles
type: fill-in-the-blank

side(2 × ♡ × ♡) = {♡|♡ × ♡|2 × ♡} × side(2)
```

</div>

<div class="dl-world" data-world="letters">

```question
id: more-tilted-squares-1--letters
type: fill-in-the-blank

side(2 × k × k) = {k|k × k|2k} × side(2)
```

</div>

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. With 2 diagonals along a side, the area is 2 × 2 × 2.
2. With 3 diagonals, the area is 2 × 3 × 3.
3. In your example, which number or symbol counts the diagonals?
   Each one has length side(2).

You could check the case of 10 diagonals by trying `area = 200` in
the program. Compare the result with 10 × side(2).

</details>

{{include: setup/zen-calm-check.md}}

## Your rule, in your words

How would you explain the link between the two tilted squares?
You could sketch the diagonals, talk it through or put your
explanation in the Notes panel.

<details class="dl-answer"><summary>one way to say it</summary>

A diagonal across one small square has length side(2). The tilted
square of area 8 has two of those diagonals along each side. That
gives us side(8) = 2 × side(2), even though we can only write
part of the decimal for side(2).

</details>

## The usual way to write it

On the last page, we read $\sqrt{49}$ as “the square root of 49”.
The same sign works for our two tilted squares.

$$\text{side}(2) = \sqrt{2} \qquad \text{side}(8) = \sqrt{8}$$

With that sign, our observation about the diagonals becomes

$$\sqrt{8} = 2\sqrt{2}$$

Writing a number next to a square root means we multiply them.
So $2\sqrt{2}$ is another way to write $2 \times \sqrt{2}$.
You can use either side(2) or √2 for the same length.

Python uses `2 ** 0.5` to raise 2 to the power of a half. The next
page explores why that gives us the square root. Which two lines of
output would you expect to match?

```python exec
id: the-usual-way-to-write-it-1
print(2 ** 0.5)
print(8 ** 0.5)
print(2 * 2 ** 0.5)
```

The last two lines agree. For this calculation Python uses
floating-point numbers, which keep about 16 significant digits.
If you compare the results with the longer decimals above, you
may notice a difference near the end.

```question
id: the-usual-way-to-write-it-2
type: fill-in-the-blank

√2 means {side(2)|2 × 2|2 ÷ 2}.

√18 = {3|9|6} × √2
```

Where does the word *surd* in the title come in? When we take
the square root of a whole number and we can’t write the result
as a fraction of two whole numbers, we have a *surd*. Both
$\sqrt{2}$ and $\sqrt{8}$ are surds. We can write $\sqrt{8}$
exactly as $2\sqrt{2}$ even though we can never finish writing
its decimal.

The word *surd* comes from the Latin *surdus*, meaning “deaf”.

## Make your own

Here are a few starting points for making and solving five problems
of your own.

- Draw the tilted square in a grid of 10 by 10. How long is a side?
- Pick a square number and double it. Can you write the square root
  of the result using √2?
- Find the first 10 decimal places of side(3) or side(5) with Python.
- Choose a positive whole number for ♡ in side(2 × ♡ × ♡).

Which problem could you solve by drawing a picture? How else could
you check your answer?

## Looking back

We can write side(9) exactly as 3. What makes it possible to give
an exact length for side(2) as well, even though its decimal goes
on forever?

If you’d like to investigate further, the program below starts with
side(3). Which whole numbers from 1 to 20 give a side whose decimal
ends? You might list the square numbers first, then try changing
`area` to check a few of your choices.

Some decimal areas give sides whose decimals end too. For example,
`area = Decimal("1.44")` gives a side of 1.2. Can you find another
pair by starting with the side?

```python challenge
# Find side(area), one more digit each time.
from decimal import Decimal

area = 3
side = Decimal(0)
step = Decimal(1)
for places in range(0, 21):
    while (side + step) * (side + step) <= area:
        side = side + step
    print(round(side, places))
    step = step / 10
```

## Read more

A clay tablet from Mesopotamia shows a square and its diagonals.
An approximation to √2 written along one diagonal about 3,700 years
ago agrees with our calculation as far as 1.41421. You can see a
photograph of the tablet on Wikipedia’s page about
[YBC 7289](https://en.wikipedia.org/wiki/YBC_7289). Its page on the
[square root of 2](https://en.wikipedia.org/wiki/Square_root_of_2)
includes several proofs that no fraction gives √2 exactly.
