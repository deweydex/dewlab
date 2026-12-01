---
title: "Repeating steps with loops — Practice"
practice_for: repeating-yourself
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Repeating steps with loops — Practice

Repetition allows a short program to carry out a calculation on
a much larger scale. The problems below explore how we can describe
a sequence of operations, keep track of information from one
iteration to the next and investigate when a computation ends.

Tracing a few iterations by hand often gives us a way to understand
what the whole program is doing.

## 1. What range gives

Python's `range()` describes a sequence of integers. In the next
cell, `list()` lets us see all of its values together.

```python exec
id: range-1
print(list(range(5, 5)))
```

```predict
type: text

What will it print?
```

What sequences would these expressions describe?

- `range(5)`
- `range(1, 5)`
- `range(0, 10, 3)`
- `range(5, 0, -1)`

<details class="dl-answer"><summary>answer</summary>

The original range is empty. The others produce the sequences
0 through 4, 1 through 4, 0, 3, 6, 9, and 5 down through 1.

The stopping value is excluded. We can therefore express the
integers from 1 through a positive integer `n` using
`range(1, n + 1)`.

</details>

## 2. How many numbers

Two ranges can produce different sequences with the same length.
How many values are in `range(1, 101)` and `range(0, 100)`?

<details class="dl-answer"><summary>answer</summary>

Both contain 100 values. For a step of 1, provided the stopping
value is at least the starting value, the difference between
those values gives the length.

What happens if the stopping value is smaller?

</details>

## 3. The odd numbers

We would like to display the odd integers from 1 through 99 on
a single line. There are several ways we might select those values
using a *loop*{.term}.

```python exec
id: the-odd-numbers-1

```

```solution
for n in range(1, 100, 2):
    print(n, end=" ")
print()
---
Or `for n in range(1, 100):` with `if n % 2 == 1:` inside. The first takes
fifty steps; the second takes ninety-nine, with a test at each. Both produce the same sequence. Counting the iterations gives us one
way to compare the work they do.
```

How would we compare the work done by our different approaches?
The number of iterations offers one measure.

## 4. One to a hundred

The sum of the integers from 1 through 100 can be calculated
by keeping a running total. Our variable `total` should
contain that sum at the end of the calculation.

```python exec
id: one-to-a-hundred-1
total = 0

print(total)
```

```inputs
total
```

```solution
total = 0
for i in range(1, 101):
    total = total + i
print(total)
---
5050. The story goes that the young Gauss saw it as fifty pairs, each
adding to 101, which gives the formula $\frac{n(n + 1)}{2}$. The formula gives an independent way to check the sum. We can also
compare the two methods for smaller values of $n$.
```

Could we choose a much larger upper limit and compare the loop's
answer with the formula?

## 5. Two sigmas

Here are two sums whose terms have the same indices but
different expressions:

$$\sum_{i=1}^{10} i^2 \qquad \sum_{i=1}^{10}\frac{1}{i}$$

We want their results in `squares` and `fractions`.
What will each accumulator contain after the first two
iterations?

```python exec
id: two-sigmas-1
squares = 0
fractions = 0

print(squares, fractions)
```

```inputs
squares
fractions
```

```solution
title: with what you've met so far
squares = 0
fractions = 0
for i in range(1, 11):
    squares = squares + i ** 2
    fractions = fractions + 1 / i
print(squares, fractions)
---
385, and about 2.929. The second needs `1 / i`, not `1 // i`: with `//`,
every term after the first is zero, and the sum comes out as 1.
```

```solution
title: a shorter way you'll meet later
squares = sum(i ** 2 for i in range(1, 11))
fractions = sum(1 / i for i in range(1, 11))
print(squares, fractions)
---
`sum(i ** 2 for i in range(1, 11))` is an accumulator loop in one line: it
adds up `i ** 2` for each `i` in the range.
```

## 6. Ten factorial

The factorial of 10, written $10!$, is the product of the
positive integers from 1 through 10. Our accumulator
`product` begins at 1.

```python exec
id: ten-factorial-1
product = 1

print(product)
```

```inputs
product
```

```solution
product = 1
for i in range(1, 11):
    product = product * i
print(product)
---
3,628,800. Starting at 0, it would be 0 forever, because zero times
anything is zero. Each accumulator starts at the value that changes
nothing: 0 for a sum, 1 for a product.
```

Why does that starting value suit a product? We could also
examine the result when there are no factors to multiply,
as in $0!$.

## 7. A sum that never settles

The terms of the harmonic series become smaller as their
indices grow:

$$1 + \frac{1}{2} + \frac{1}{3} + \dots$$

The next program calculates a partial sum of its first
1,000 terms. What happens when we increase that number
by a factor of ten, or a hundred?

```python exec
id: a-sum-that-never-settles-1
total = 0
for i in range(1, 1001):
    total = total + 1 / i
print(total)
```

<details class="dl-answer"><summary>answer</summary>

The first 1,000 terms add to about 7.485; the first 10,000
to about 9.788; and the first 100,000 to about 12.090.
The partial sums grow slowly, but the series diverges.

A finite computation alone cannot establish that the partial
sums grow without bound. We can investigate why by grouping
terms: the groups of terms from 3 to 4, 5 to 8, 9 to 16,
and so on, each add to at least one half.

[Limits: getting closer without arriving](tutorial:approaching-a-limit)
develops these questions further.

</details>

## 8. The largest

Imagine reading the numbers in a collection one at a time.
We want to remember its greatest value as `largest`,
without calling `max()`.

The square brackets in the cell describe a list. For now,
`for n in numbers:` visits the numbers in order, and
`numbers[0]` retrieves the first value.
[Lists and looping over them](tutorial:lists-and-sequences)
will explore that representation in more depth.

```python exec
id: the-largest-1
numbers = [3, 17, 4, 22, 8]

print(largest)
```

```inputs
largest
```

```solution
numbers = [3, 17, 4, 22, 8]
largest = numbers[0]
for n in numbers:
    if n > largest:
        largest = n
print(largest)
---
22. The detail to remember is starting at `numbers[0]`, not at 0. Starting
at 0, a list of negative numbers would report 0 as its largest, and 0 is
not in the list.
```

Our collection contains at least one number. What happens
if all its values are negative? A list with only one element
offers another example worth checking.

## 9. A loop that never ends

We can reason about the following program without running
it. What does its condition tell us about each successive
iteration?

```python
n = 10
while n > 0:
    print(n)
```

<details class="dl-answer"><summary>answer</summary>

The value of `n` remains 10 throughout the loop, so
the condition remains true and the program keeps
displaying 10.

If we wanted the numbers from 10 down through 1, we
could change the value of `n` on each iteration.
Which value would first make the condition false?

</details>

## 10. Halving

Suppose we begin at 100 and repeatedly halve the current
value. How many halvings do we need before that value
is strictly less than 1?

```python exec
id: halving-1
x = 100
count = 0
while x >= 1:
    x = x / 2
    count = count + 1
print(count)
```

```predict
type: number

How many times does it halve 100 before the value drops below 1?
```

<details class="dl-answer"><summary>why</summary>

The successive results are 50, 25, 12.5, 6.25, 3.125,
1.5625 and 0.78125. Seven halvings are needed.

With integer division, the values would follow a different
sequence ending at 0. How many iterations would that version
take?

</details>

## 11. While or for

We have used `for` to accumulate a fixed number of terms
and `while` to keep halving a value until it reaches a
particular range.

What information did we have at the beginning of each
calculation? How might that influence our choice of loop?

<details class="dl-answer"><summary>one good answer</summary>

A `for` loop expresses a computation in terms of values
from an iterable. A `while` loop expresses it in terms of
a condition that must continue to hold.

Many problems admit both approaches. For example, we could
count from 1 through 10 by iterating over a range or by
maintaining our own counter and checking its value.

</details>

## 12. Past a million

We want to find the smallest integer power of 2 that is
strictly greater than one million. The variable `power`
should contain the resulting value.

```python exec
id: past-a-million-1
power = 1

print(power)
```

```inputs
power
```

```solution
power = 1
while power <= 1_000_000:
    power = power * 2
print(power)
---
1,048,576, which is $2^{20}$. Python lets you write `1_000_000` with
underscores, to make big numbers easier to read. The binary unit of 1,048,576 bytes is a mebibyte (MiB); a megabyte
(MB) is 1,000,000 bytes. Older usage sometimes called both a megabyte.
```

If we started at a different threshold, how could we check
that our result was the *smallest* qualifying power rather
than simply a power greater than the threshold?

## 13. A triangle, and a triangle the other way

<div class="dl-world" data-world="secret-messages">

Imagine using X characters to make a patterned block of
text. We want five lines, containing respectively one,
two, three, four and five Xs. Then we want another triangle
with its right-hand edge aligned vertically.

```python exec
id: a-triangle-1--secret-messages

```

```solution
for row in range(1, 6):
    print("X" * row)
for row in range(1, 6):
    print(" " * (5 - row) + "X" * row)
---
No inner loop is needed, because `*` repeats a string. For the second
triangle the spaces are the whole trick. How do you know it is `5 - row`,
not `5 - row - 1`? Try the first and last rows, not the middle ones:
off-by-one slips live at the edges.
```

Could our program construct a block of any given height?
What relationship between the number of spaces and Xs
would keep the right-hand edge aligned?

</div>

<div class="dl-world" data-world="pixel-art">

Our picture uses # for a lit pixel and . for a dark one.
We want a five-row triangle with one lit pixel in the
first row and five in the last. Then we want a right-aligned
version of the same triangle, with dark pixels to its left.

```python exec
id: a-triangle-1--pixel-art

```

```solution
for row in range(1, 6):
    print("#" * row)
for row in range(1, 6):
    print("." * (5 - row) + "#" * row)
---
No inner loop is needed, because `*` repeats a string. For the second
triangle the dark pixels, `.`, in front are the whole trick. How do you know it is `5 - row`,
not `5 - row - 1`? Try the first and last rows, not the middle ones:
off-by-one slips live at the edges.
```

Could we extend the calculation to a triangle of any
given height? We might also investigate the total number
of lit pixels without counting them individually.

</div>

## 14. Three or seven

How many integers from 1 through 100 are divisible by 3
or by 7? An integer divisible by both should be counted once.

The variable `count` will contain the answer. We can
investigate the result using both a program and a counting
argument.

```python exec
id: three-or-seven-1
count = 0

print(count)
```

```inputs
count
```

```solution
title: with what you've met so far
count = 0
for i in range(1, 101):
    if i % 3 == 0 or i % 7 == 0:
        count = count + 1
print(count)
---
43. There are 33 multiples of 3 and 14 of 7, and 33 + 14 is 47, not 43:
the four multiples of 21 were counted twice. Taking them away once is
called inclusion–exclusion, and
[Venn diagrams: drawing sets and their overlaps](tutorial:venn-diagrams)
turns it into a picture.
```

```solution
title: a shorter way you'll meet later
count = sum(1 for i in range(1, 101) if i % 3 == 0 or i % 7 == 0)
print(count)
---
This adds 1 for every `i` that passes the test, so it counts them.
```

## 15. Backwards

<div class="dl-world" data-world="secret-messages">

A simple way of transforming a message is to reverse its
characters. Starting with "RETTO", we want the reversed
message in `backwards`.

```python exec
id: backwards-1--secret-messages
message = "RETTO"
backwards = ""

print(backwards)
```

```inputs
backwards
```

```hint
An accumulator can add to the front as well as the end. What does
`letter + backwards` do, where `backwards + letter` would add to the end?
```

```solution
message = "RETTO"
backwards = ""
for letter in message:
    backwards = letter + backwards
print(backwards)
---
Each new letter goes in front of the ones before it, so the last letter
ends up first: `OTTER`.
```

Can we make a new message whose reversal is identical to
the original? What would reversing any message twice
produce?

</div>

<div class="dl-world" data-world="pixel-art">

A horizontal reflection changes the order of the pixels
in each row. Here we have one row, "##..#.", and want
its reflection in `mirrored`.

```python exec
id: backwards-1--pixel-art
row = "##..#."
mirrored = ""

print(mirrored)
```

```inputs
mirrored
```

```hint
An accumulator can add to the front as well as the end. What does
`pixel + mirrored` do, where `mirrored + pixel` would add to the end?
```

```solution
row = "##..#."
mirrored = ""
for pixel in row:
    mirrored = pixel + mirrored
print(mirrored)
---
Each new pixel goes in front of the ones before it, so the row comes out
mirrored: `.#..##`. Do it to every row of a picture, and the picture faces
the other way.
```

What would happen if we reflected a whole picture twice?
Could we use that relationship to test a function that
mirrors every row?

</div>

## 16. Five hundred primes

A prime number is an integer greater than 1 with exactly
two positive divisors. We want to add the first 500 prime
numbers together, storing the result as `total`.

Unlike summing the integers from 1 through 500, we do not
yet know how far through the integers we will need to go.
How can the program recognise when it has found enough
primes?

```python exec
id: five-hundred-primes-1
total = 0
found = 0
n = 1

print(total)
```

```inputs
total
```

```hint
The outer loop is a `while`, because nobody knows in advance which number
is the 500th prime. Inside it, a second loop tries each divisor `d` from 2
upwards. Do you need to try divisors bigger than the square root of `n`?
```

```solution
total = 0
found = 0
n = 1
while found < 500:
    n = n + 1
    is_prime = True
    d = 2
    while d * d <= n:
        if n % d == 0:
            is_prime = False
        d = d + 1
    if is_prime:
        total = total + n
        found = found + 1
print(total)
---
824,693. A factor bigger than the square root of `n` always has a partner
smaller than it, so there is nothing new to find above the square root.
That is why the test is `d * d <= n`, and it is what makes the program fast
enough to finish.
```

Before investigating the full calculation, we could
compare our program's result for the first five primes
with a sum worked out by hand. Perfect squares such as
49 and 121 also offer useful cases for testing our
decision about primality.

## 17. Adding the digits

We would like to find the sum of the decimal digits of
9,876,543, storing the result as `total`. Our challenge
is to do so using arithmetic rather than converting
the number to a string.

```python exec
id: adding-the-digits-1
n = 9876543
total = 0

print(total)
```

```inputs
total
```

```hint
What does `n % 10` give? What does `n // 10` do to `n`?
```

```solution
n = 9876543
total = 0
while n > 0:
    total = total + n % 10
    n = n // 10
print(total)
---
42. `% 10` takes the last digit, and `// 10` removes it. That pair walks through the decimal digits of a non-negative integer.
What should the sum be for zero, or for a number ending in several
zeros?
```

This operation could become part of a larger investigation.
For example, what relationship can we observe between a
positive integer's divisibility by 3 and the divisibility
of its digit sum by 3?

## 18. Up and down to one

The Collatz rule describes a sequence of integers. For
each even number, the next is half that number; for each
odd number, the next is three times the number plus one.

Beginning at 27, we want to know how many steps the sequence
takes to reach 1, and its greatest value along the way.
The variables `steps` and `highest` will record those
results.

```python exec
id: up-and-down-to-one-1
n = 27
steps = 0
highest = 27

print(steps, highest)
```

```inputs
steps
highest
```

```solution
n = 27
steps = 0
highest = 27
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    steps = steps + 1
    if n > highest:
        highest = n
print(steps, highest)
---
111 steps, and it climbs as high as 9,232. Whether the rule eventually reaches 1 for every positive integer is
the Collatz conjecture, an unsolved problem. Running the loop for 27
establishes that particular case, not the general claim. A step limit
could make an experimental program return even when we do not know
whether the mathematical process terminates.
```

We can explore other positive starting values. Is a
sequence that starts with a larger number necessarily
longer? An experimental version of the program could
include a step limit so that it reports progress even
when a sequence has not yet reached 1.

## 19. From earlier: a remainder

A film lasts 200 minutes. How many complete hours are
in its duration, and how many minutes remain?

<details class="dl-answer"><summary>answer</summary>

The quotient `200 // 60` is 3 and the remainder
`200 % 60` is 20. We can reconstruct the duration as
$3 \times 60 + 20$ minutes.

</details>

## 20. From earlier: one step back

<div class="dl-world" data-world="secret-messages">

We know that applying a Caesar shift of ten places to
a letter produced K. What letter would have produced
that result?

```python exec
id: from-earlier-one-letter-back-1--secret-messages
letter = "K"
shift = 10

```

```solution
letter = "K"
shift = 10
position = ord(letter) - ord("A")
moved = (position - shift) % 26
print(chr(moved + ord("A")))
---
A. Moving back is the same shift with a minus, and `% 26` brings a number
below 0 back to the end of the alphabet.
```

</div>

<div class="dl-world" data-world="pixel-art">

A brush adds 100 to the red component of a pixel,
wrapping around after 255. We now have a red value of
20. What was its value before the transformation?

```python exec
id: from-earlier-one-step-back-1--pixel-art
red_now = 20
brush = 100

```

```solution
red_now = 20
brush = 100
print((red_now - brush) % 256)
---
176. Moving back is the same step with a minus, and `% 256` brings a number
below 0 back to the top of the scale. Check it forwards: 176 + 100 is
276, and `276 % 256` is 20.
```

</div>

## 21. From earlier: the order of the questions

In [Making decisions with if, elif and else](tutorial:making-decisions)
we explored how the order of conditions affects the path
through a program.

Consider the following classification. Which word would
be selected at 10, 20 and 30 degrees?

```python
if temperature >= 10:
    weather = "mild"
elif temperature >= 20:
    weather = "warm"
elif temperature >= 30:
    weather = "hot"
```

<details class="dl-answer"><summary>answer</summary>

The first condition is true for all three temperatures.
Python chooses that branch and skips the rest, so all
three are classified as "mild".

Testing the highest threshold first allows each branch
to describe a different interval. We would also need
to decide how to classify a temperature below 10.

</details>
