---
title: "Fractions: one whole pizza, many slices"
year: "2026-2027"
version: 2026.12.30.1
---

# Fractions: one whole pizza, many slices

Can we shade **more slices** and still cover **less pizza**?

Let’s keep the size of the pizza fixed. We’ll change how we
cut the circle and see what a count of slices can tell us.

<img src="one-pizza.svg" alt="A round pizza, not cut into slices.">

```question
id: one-pizza-1
type: fill-in-the-blank

The picture shows {one|two|half a} pizza.
```

## Cutting it again

Imagine cutting the pizza in half, then halving each piece.
One more round of halving gives us eight equal slices.

<img src="cut-again.svg" alt="Three pizzas of the same size, side by side. The first is cut into 2 equal slices, the second into 4, the third into 8.">

```question
id: cutting-it-again-1
type: multiple-choice
answer: 3

The circle on the left shows two slices. The circle on the right
shows eight. Is there more pizza on the right?

- Yes, more slices means more pizza
  - Eight is four times as many pieces. Compare the outside edges
    of the two circles. Has the area grown?
- No, it has less pizza
  - One of the eight slices is smaller than a half. How many
    of the eight would cover the left half?
- No, it has the same amount of pizza
  - The three circles are the same size. Only the cuts are different.
```

Four of the eight slices fit into each half. The cuts give us
smaller pieces while the whole stays the same size.

## A name for one slice

Suppose we knew only that one slice was shaded. The three
pictures above give us three possible sizes for that slice.
Here’s the one we’ll use first.

<img src="one-of-four.svg" alt="A pizza cut into 4 equal slices. One slice is shaded.">

```question
id: a-name-for-one-slice-1
type: multiple-choice
answer: 2

How much of the pizza is shaded?

- It is 4 pizzas
  - There are 4 slices, but together they make only one pizza.
- It is 1 out of 4 equal slices of one pizza
  - Four copies of the shaded slice would fill the circle.
- It is half the pizza
  - A second shaded slice would bring us up to half.
```

We call the shaded part **one quarter**. We can write the
*fraction* on one line as 1/4 or with one number above the other.

$$\frac{1}{4}$$

- The **bottom number**, 4, tells us how many equal slices
  make one whole. Each slice is a quarter.
- The **top number**, 1, counts how many quarters we’ve shaded.

Equal size matters. If we cut a circle into four uneven pieces,
the smallest piece and the largest can’t both be a quarter.

## More than one slice

<img src="more-of-four.svg" alt="Four pizzas, each cut into 4 equal slices. The first has 1 slice shaded, the second 2, the third 3, and the fourth all 4.">

All four pictures use quarters. Reading from left to right,
which number in the fraction changes as the shading spreads?

```question
id: more-than-one-slice-1
type: fill-in-the-blank

In the third picture, the shaded part covers {3/4|4/3|1/3} of the pizza.
```

```question
id: more-than-one-slice-2
type: multiple-choice
answer: 2

In the last picture all four quarters are shaded. How much
pizza does 4/4 represent?

- A quarter of a pizza
  - One quarter is one slice. This pizza has all four.
- One whole pizza
  - The shading reaches every part of the circle.
- Four pizzas
  - There are four slices, and all four come from the same pizza.
```

<details class="dl-hint"><summary>Comparing the last two pictures</summary>

How much of the third circle is still unshaded? Imagine
shading just that part. Where would another quarter fit?

</details>

{{include: setup/zen-calm-check.md}}

## Every slice

Now the cuts change from picture to picture. Each label
counts the shaded slices out of the total.

<img src="every-slice.svg" alt="Four pizzas with every slice shaded. The first is cut into 3 slices, the second into 5, the third into 8, the fourth into 12.">

```question
id: every-slice-1
type: multiple-choice
answer: 4

Which of the fractions 3/3, 5/5, 8/8 and 12/12 represent
one whole pizza?

- Only 3/3
  - Three thirds fill the first circle. Is any part of the next
    circle unshaded?
- Only 12/12
  - 12/12 has the most slices, but each slice is smaller.
- None of them
  - Each picture shows a full circle, with nothing missing.
- All of them
  - In every picture the count of shaded slices matches the total.
```

## The idea of this page

A whole pizza has several names, depending on how we cut it.

$$\frac{3}{3} = \frac{5}{5} = \frac{8}{8} = \frac{12}{12} = 1$$

We can also build a whole one slice at a time. With fifths,
the sum looks like this.

$$\underbrace{\frac{1}{5} + \frac{1}{5} + \frac{1}{5} + \frac{1}{5} + \frac{1}{5}}_{5 \text{ slices}} = 1$$

Could we write the rule before we know the number of slices?
Let a heart stand for a whole number from 1 upwards. Both
hearts in the fraction stand for the **same** number.

$$\frac{\heartsuit}{\heartsuit} = 1$$

Even one piece works. An uncut pizza gives us 1/1.
Zero is different. We can shade zero slices, but we can’t
divide a whole into zero parts. A fraction needs a non-zero
bottom number.

```question
id: the-idea-of-this-page-1
type: fill-in-the-blank

Seven slices, each one seventh of a pizza, make {1|7|1/7} whole pizza.
```

```question
id: the-idea-of-this-page-2
type: fill-in-the-blank

Here ♡ stands for a whole number greater than 1. A pizza has ♡
equal slices. Together, ♡ slices make {1|♡|1/♡} whole pizza.
```

## Very thin slices

<img src="very-thin.svg" alt="Three pizzas, each with one slice shaded. The first is not cut, so the whole pizza is shaded. The second is cut into 10 slices, the third into 24, and the one shaded slice gets thinner each time.">

This time the top number stays at 1. The bottom numbers are
1, 10 and 24. What happens to the size of the shaded part?

```question
id: very-thin-slices-1
type: multiple-choice
answer: 2

A pizza is cut into 1000 equal slices. Each slice is 1/1000 of the
pizza. How much pizza do all 1000 slices make?

- A very small amount
  - One slice is very small. There are a thousand of them, though.
- One whole pizza
  - 1000/1000 is every slice of one pizza.
- 1000 pizzas
  - All 1000 slices come from the same single pizza.
```

A thousandth may be hard to see in a drawing. We can still
tell the difference between 999/1000 and a whole pizza. The
first is one slice short.

{{include: setup/zen-calm-check.md}}

## A pizza you can change

Let’s try the opening puzzle. You can draw two circles of the
same size on paper or use the Python cell below to draw one
circle at a time.

The first run uses six equal slices. Before pressing **Run**,
choose the description you expect to match the picture.
Then compare your choice with the drawing. The circle may
appear below a list of drawing details.

```python exec
id: a-pizza-you-can-change-1
import matplotlib.pyplot as plt

slices = 6
shaded = 6

colours = ["orange"] * shaded + ["none"] * (slices - shaded)
plt.pie([1] * slices, colors=colours,
        wedgeprops={"edgecolor": "grey", "linewidth": 2})
```

```predict
type: choice

What will the drawing show when `slices` and `shaded` are both 6?

- One whole pizza, all orange
- Six pizzas
  - The six slices share a centre. How many circles do they make?
- Six orange dots
```

To change the drawing, edit just two numbers and run the cell
again. Use whole numbers throughout.

- `slices` sets the number of equal parts in the circle.
  Start at 1 or more.
- `shaded` counts the orange parts. Choose any number from
  0 up to `slices`, including both ends.

Try `slices = 3` and `shaded = 2`. Sketch the result or jot
down the fraction before you run the cell again with
`slices = 6` and `shaded = 3`. Which drawing has more orange
slices? Which has more orange **area**?

<details class="dl-answer"><summary>Comparing the two drawings</summary>

Imagine cutting each third in half. The two orange thirds
become four orange sixths. In the second drawing only three
sixths are orange. We’ve shaded one more slice, yet the
orange area has shrunk by one sixth of the circle.

</details>

Three of the six slices cover exactly half the circle. With
seven equal slices, how close can you get to half if you
can only shade whole slices?

<details class="dl-answer"><summary>What each line does</summary>

- `slices = 6` and `shaded = 6` give names to the total number
  of slices and the number to shade.
- `colours = ...` makes a list of colours, one for each slice.
  `"orange"` fills a slice and `"none"` leaves the inside clear.
- `plt.pie(...)` draws a circle cut into equal slices, and paints each
  slice with its colour from the list.

</details>

## Your rule, in your words

How would you recognise a fraction equal to 1 without drawing
a circle? You could try explaining your rule aloud, on paper
or in the Notes panel.

<details class="dl-answer"><summary>One way to say it</summary>

The bottom number tells us how many equal parts make a whole.
When we count exactly that many parts, we have one whole.
So a fraction with the same non-zero number above and below
the line equals 1.

</details>

## Make your own

How many different ways can you write 1 using just the
digits 1, 2 and 3, a fraction line and a plus sign? Use
each digit once. You can put the sum above or below the line.

<details class="dl-answer"><summary>Checking for another arrangement</summary>

Since $1 + 2 = 3$, both $\frac{1 + 2}{3}$ and
$\frac{3}{1 + 2}$ work. Swapping the 1 and 2 gives two
more ways to write the same number. No other pair of
these digits adds up to the remaining digit.

</details>

## Looking back

We’ve kept the size of the pizza fixed. Suppose we shade half
a small pizza and half a large pizza. The fractions match.
Would the shaded areas match too?

The next page explores different ways of showing the same
amount. For a preview, start with two equal circles. Shade
2 of 4 equal slices in the first. How many of 8 equal slices
would cover the same area in the second?

You can sketch the two circles or use the Notebook starter
below. The first run draws the quarters. For the second,
change `slices` to 8 and choose a value for `shaded`.

```python challenge
# Two pizzas. How many of the 8 slices match 2 of the 4?
import matplotlib.pyplot as plt

slices = 4
shaded = 2

colours = ["orange"] * shaded + ["none"] * (slices - shaded)
plt.pie([1] * slices, colors=colours,
        wedgeprops={"edgecolor": "grey", "linewidth": 2})
```

## Read more

Montessori classrooms teach this idea with *fraction insets*. These are
metal circles that fit into a frame. One circle is whole. The next is
cut into 2 pieces, the next into 3, and so on, up to 10. [Wikipedia's page on
fractions](https://en.wikipedia.org/wiki/Fraction) has the words and
signs people use for them around the world.
