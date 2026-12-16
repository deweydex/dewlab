---
title: "Before we start: how this module works"
year: "2026-2027"
version: 2026.12.16.1
---

# Before we start: how this module works

How many times could you fold a sheet of paper in half? If you
have a sheet of A4 handy, you could try the first couple of folds.
As the paper gets thicker, how many more do you think you’ll manage?

```question
id: paper-folds-1
type: multiple-choice
answer: 2

Roughly how many times can you fold a sheet of A4 printer paper in
half by hand?

- About 3 times
  - The paper is already getting thicker, but there’s usually room
    for a few more folds.
- About 7 times
  - Seven folds leave a small, stiff stack of 128 layers. How far
    you get depends on the paper and how you fold it.
- About 12 times
  - Britney Gallivan managed 12 folds in 2002. She used a strip of
    paper more than a kilometre long.
- About 50 times
  - The paper soon gets too stiff to fold by hand. We can still
    work out how thick it would be after 50 folds.
```

With every fold, the paper covers half as much of the table and the
number of layers doubles. We can keep doubling on paper long after
the sheet itself gets too stiff to fold.

Suppose we start with paper a tenth of a millimetre thick. After 50
doublings, the stack would reach about three quarters of the way to
the Sun. There’s a way to check that at the end of this page.

## What this module is for

We’ll use pictures and everyday objects to explore fractions, powers,
roots and logarithms. A fold gives us a fraction, 1/2. Keep track of
the layers and you get the *powers* of 2. A logarithm lets us ask the
question the other way round. If we know how many layers there are,
how many times did we fold the paper?

The slash in *The Zen of Slashes and Surds* is the line in 1/2. The
surds turn up when we look at squares. A square with an area of 2
square metres has sides exactly $\sqrt{2}$ metres long. The square
root of 2 is an example of a *surd*. No whole number divided by
another gives us that value exactly.

## Finding a rule again {#nothing-to-memorise}

Think of a route you know well. You may have looked up the directions
the first few times you went that way. Now you can probably find your
way even if a street is closed.

That’s the kind of *fluency* we’re aiming for in maths. We’ll practise
using an idea in different situations. If a rule slips your mind,
you’ll have a picture or an example to help you work it out again.

## What a guess can tell us {#a-guess-comes-first}

A guess gives you something to compare with what happens. Perhaps you
managed a different number of folds from the one in the answer. Was
your paper thinner, or did you fold it a different way?

Some questions about a program ask how sure you are. If you choose
**I’m not sure yet**, you can make a guess or choose **Run it and see**.

## Choosing your pace {#calm-is-the-goal}

The *Zen* in the title is a reminder that you can set the pace.
From time to time you’ll see a box like this one.

{{include: setup/zen-calm-check.md}}

## How the hints work {#small-steps-up-a-mountain}

Some problems have a hint and a worked answer. You can open either
one when you want it.

How many layers will you have after folding a sheet of paper in half
3 times?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Start with 1 layer. The first fold gives you 2.
2. Fold again. You now have 2 layers on top of another 2.
3. How many layers are there now? Double that number once more.

</details>

<details class="dl-answer"><summary>answer</summary>

8 layers. Each fold doubles the number of layers, so we go from
1 to 2, then to 4, then to 8.

</details>

## Hearts, letters or numbers

Here are three ways to write the same pattern.

$$\heartsuit \times \heartsuit \times \heartsuit \qquad a \times a \times a \qquad 5 \times 5 \times 5$$

Each heart stands for the same number. The letter *a* does the same
job in algebra. If you choose 5 for the heart or for *a*, you get
the calculation on the right. Choose 2 instead and you get
2 × 2 × 2, the number of layers after 3 folds.

On some pages you’ll see **Choose a world for this page**. You can
switch between **Numbers**, **Squiggles** (the shapes) and **Letters**
to explore the same idea through different examples.

## Pictures, questions and a little Python

Some pages include short programs written in Python. Even if you’ve
never written any code, you can press **Run** to draw a picture or
check a calculation. Try changing one number and running the program
again to see what difference it makes.

<details class="dl-why"><summary>Why this way?</summary>

One reason to use a program is that we can carry on where our hands
have to stop. Once we’ve seen what a fold does to the paper, we can
tell the computer to double the thickness as many times as we like.
The rule comes from the paper.

</details>

## Looking back

How many layers would you expect after 4 folds? You might picture
the paper, double the last number or write out the multiplication.

How could we check the claim about reaching three quarters of the
way to the Sun? The program below starts with paper 0.1 mm thick
and prints the thickness after each of the first seven folds.
You can try it by choosing **Open it in the Notebook**.

```python challenge
# How thick is a sheet of paper, folded again and again?
thickness_mm = 0.1
for fold in range(1, 8):
    thickness_mm = thickness_mm * 2
    print(fold, "folds:", thickness_mm, "mm")
```

In Python, `range(1, 8)` starts at 1 and stops just before 8. What
would you change to include fold 50?

There are 1,000,000 millimetres in a kilometre. Divide the last
thickness by 1,000,000 to compare it with the distance to the Sun,
about 150,000,000 km.

## Read more

The pictures in this module draw on Maria Montessori’s use of beads
and fraction pieces to explore maths by hand. Her first book in
English, [*The Montessori Method*](https://www.gutenberg.org/ebooks/39863)
(1912), is free to read.

[Britney Gallivan’s story](https://en.wikipedia.org/wiki/Britney_Gallivan)
includes the formula she worked out for the length of paper she’d
need to make those 12 folds.
