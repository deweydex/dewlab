---
title: "Repeating steps with loops — Practice"
practice_for: repeating-yourself
year: "2026-2027"
version: 2026.10.10.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Repeating steps with loops — Practice

These problems explore *loops*{.term} through counting, accumulating,
searching and drawing patterns, with three connections to earlier pages.
For each loop, we can ask what changes during an iteration, what must
be true before the next iteration and how the loop ends. Predicting a
few intermediate values can help us check our reasoning.

## 1. What range gives

In this cell, `list()` shows all the numbers in a range at once.

```python exec
id: range-1
print(list(range(5, 5)))
```

```predict
type: text

What will it print?
```

What lists would these four ranges produce? We can predict each one
and then compare it with the output: `range(5)`,
`range(1, 5)`, `range(0, 10, 3)`, `range(5, 0, -1)`.

<details class="dl-answer"><summary>answer</summary>

`range(5, 5)` gives nothing at all: `[]`. The others give 0 to 4, 1 to 4,
0, 3, 6, 9, and 5 down to 1. The stop value is never included. So
programmers write `range(1, n + 1)` for "1 to n". The `+ 1` is on purpose.

</details>

## 2. How many numbers

How many numbers does `range(1, 101)` give? And `range(0, 100)`?

<details class="dl-answer"><summary>answer</summary>

100 each. They cover different numbers, but there are the same number of
them. With a step of 1 and `stop >= start`, the count is `stop - start`.
What happens when the start is greater than the stop?

</details>

## 3. The odd numbers

How could we display the odd numbers from 1 to 99 on one line? Could
we find two approaches, one that visits only odd numbers and another
that decides whether to display each number?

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

## 4. One to a hundred

Could we accumulate the integers from 1 through 100 in `total`? What
would the accumulator contain after the first three iterations, and
how could we check the final answer independently?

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

## 5. Two sigmas

Could we calculate $\sum_{i=1}^{10} i^2$ in `squares` and
$\sum_{i=1}^{10} \frac{1}{i}$ in `fractions`? Both use the same indices
but accumulate different expressions. Would one loop or two make
your approach clearer?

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

Could we calculate $10!$ with a loop, in `product`? Why does the
accumulator start at 1 rather than 0? What would the same approach
give for $0!$, when there are no factors to multiply?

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

## 7. A sum that never settles

The cell adds $1 + \frac{1}{2} + \frac{1}{3} + \dots$ for 1,000 terms.
What does the sum come to? We could compare partial sums for 1,000,
10,000 and 100,000 terms. Would an experiment with finitely many terms
be enough to establish whether the series converges?

```python exec
id: a-sum-that-never-settles-1
total = 0
for i in range(1, 1001):
    total = total + 1 / i
print(total)
```

<details class="dl-answer"><summary>answer</summary>

About 7.485, and about 9.788. The harmonic series diverges: its partial sums grow without bound.
The growth is slow, however; even $10^{43}$ terms are not enough to
reach 100. The finite computations illustrate this growth but do not
prove divergence.
So "the terms are getting smaller" is not enough to make a sum finite.
[Limits: getting closer without arriving](tutorial:approaching-a-limit)
returns to this.

</details>

## 8. The largest

Could we find the largest number in the non-empty list
`[3, 17, 4, 22, 8]` with a loop, without `max()`, in `largest`? A list
of negative numbers would give us a useful second test. The square brackets make a *list*, which
[Lists and looping over them](tutorial:lists-and-sequences) meets
properly. For now, `for n in numbers:` takes each number in turn, and
`numbers[0]` is the first one.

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

## 9. A loop that never ends

What will this do, and why?

```python
n = 10
while n > 0:
    print(n)
```

<details class="dl-answer"><summary>answer</summary>

It prints 10 forever. Nothing inside the loop changes `n`, so the condition
never becomes `False`. If the intended behaviour is to stop, we need a way for the condition
to become false or another way to exit the loop. What change would
make this particular loop count down to 1?

</details>

## 10. Halving

This loop halves `x` until it drops below 1, and counts the halvings.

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

Seven: 50, 25, 12.5, 6.25, 3.125, 1.5625 and 0.78125. With `x // 2`
instead, it stops at 0, and the loop still ends.

</details>

## 11. While or for

When should you use `while`, and when `for`?

<details class="dl-answer"><summary>one good answer</summary>

A `for` loop iterates over a collection or another iterable, such as a
range of numbers. A `while` loop repeats while a condition holds. Both
can solve many of the same problems; the choice can reflect what we
know about the task. For example, would we rather describe counting to
ten as a sequence of values or a condition on a counter?

</details>

## 12. Past a million

Can you find the smallest power of 2 above 1,000,000, in `power`?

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

## 13. A triangle, and a triangle the other way

<div class="dl-world" data-world="secret-messages">

Puzzle-setters pad a coded message with a dummy letter, often `X`. Can you
print a triangle of `X` five rows tall: one on the first row, and five on
the last? Then the same triangle aligned on the right, so the right edge is
straight?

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

</div>

<div class="dl-world" data-world="pixel-art">

Can you draw a triangle of lit pixels, `#`, five rows tall: one on the first
row, and five on the last? Then the same triangle aligned on the right, with
dark pixels, `.`, in front, so the right edge is straight?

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

</div>

## 14. Three or seven

Among the integers from 1 through 100, how many are divisible by 3
or 7, including those divisible by both? Could we calculate `count`
using a loop and check it with a separate counting argument?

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

Reversing a message is a simple transformation. Could we reverse
`"RETTO"` with a loop? What would happen if we reversed the result
again, or started with an empty message?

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

</div>

<div class="dl-world" data-world="pixel-art">

A row of pixels, written `#` for lit and `.` for dark, can be mirrored left
to right. Could we mirror `"##..#."` with a loop? What property would
let us check the result without drawing the whole picture?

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

</div>

## 16. Five hundred primes

A prime is an integer greater than 1 with exactly two positive divisors:
1 and itself. Could we accumulate the first 500 primes in `total`?
Before exploring 500, we could trace the algorithm for the first five
primes and check their sum by hand.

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

## 17. Adding the digits

Can you add up the digits of 9,876,543, without turning the number into
text, in `total`?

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

## 18. Up and down to one

The Collatz rule says: if a number is even, halve it. If it is odd,
multiply it by three and add one. Starting from 27, how many steps does it
take to reach 1, and how high does it climb on the way? Can you find them in
`steps` and `highest`?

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

## 19. From earlier: a remainder

From *Algorithms, pseudocode and your first Python*. A film is 200 minutes
long. How many whole hours is that, and how many minutes remain?

<details class="dl-answer"><summary>answer</summary>

`200 // 60` is 3 hours, and `200 % 60` is 20 minutes. `//` counts the whole
ones, and `%` gives what is left.

</details>

## 20. From earlier: one step back

From *Variables, data types and text*.

<div class="dl-world" data-world="secret-messages">

A Caesar shift of 10 turned a letter into K. Which letter was it?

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

A brush added 100 to a pixel's red value. The value wraps around to 0 after
255, using `% 256`. The red is now 20. What was it before?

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

From *Making decisions with if, elif and else*. Which branch would
run for 10, 20 and 30? How could we rearrange the tests so that the
categories describe different intervals?

```python
if temperature >= 10:
    weather = "mild"
elif temperature >= 20:
    weather = "warm"
elif temperature >= 30:
    weather = "hot"
```

<details class="dl-answer"><summary>answer</summary>

Python runs the first path whose condition is `True`, and skips the rest.
Every temperature of 20 or 30 is also 10 or more, so the first path
catches them all. With `>=`, the biggest threshold goes first.

</details>
