---
title: "Everything is ones and zeros"
year: "2026-2027"
version: 2026.12.16.1
covers:
  counting-with-two-digits:
    covers: [MIT-1.4]
  from-a-number-to-its-bits:
    covers: [MIT-1.4]
    touches: [MIT-1.1]
  how-many-bits-is-enough:
    covers: [MIT-1.4]
    touches: [MIT-1.1]
  adding-in-binary:
    covers: [MIT-1.4]
  hexadecimal-binary-written-short:
    covers: [MIT-1.4]
  tools-for-your-toolkit:
    touches: [MIT-1.4]
  a-digit-drawn-in-pixels:
    covers: [MIT-1.4]
  how-ff8800-makes-orange:
    covers: [MIT-1.4]
  why-01-02-is-not-03:
    covers: [MIT-1.4]
    touches: [MIT-1.1]
---

# Everything is ones and zeros

How much information would we need to send someone a picture of
an 8? Here’s one we can draw on a grid. Each `#` marks a square
that’s lit and each dot marks one that’s dark.

```text
.##.
#..#
#..#
.##.
#..#
#..#
.##.
```

I could send you the whole picture as a single number, `0x6996996`.
Can you see a connection between the rows of the picture and the
digits after the `0x`?

We’ll build a program that can draw the 8 from that number. Along
the way we’ll count and add using just 0 and 1, then see how a
single digit can describe four squares at once. The same idea will
help us read a colour code like `#FF8800`.

There’s one more question for the end of the page. If a computer can
keep track of every dot in a picture, why does it have trouble
storing a number as small as one tenth?

> **The space we’re in.** For most of this page we’ll use whole numbers
> from 0 upwards, the family ℕ from
> [Numbers a computer can hold](tutorial:numbers-a-computer-can-hold).
> We’ll write the same number in several ways. Python lets us choose
> which one to use.

## Warm-up

To draw the 8 we’ll need to pick out a digit and work with text.
Here are two examples from earlier pages.

```question
id: everything-is-warm-up-1
type: fill-in-the-blank

On [Numbers a computer can hold](tutorial:numbers-a-computer-can-hold)
we counted places from the right, starting at 0. What does
`digit_at(2026, 1)` return? {2}
```

```question
id: everything-is-warm-up-2
type: multiple-choice
answer: 1

On [Four questions for any puzzle](tutorial:four-questions), the same `*`
did two different jobs. What does `print(2 * "na")` show?

- `nana`
  - `*` with text and a whole number repeats the text.
- `4`
  - This multiplies 2 by 2, as if `"na"` were a number.
- `na 2`
  - This puts the two side by side, as `print("na", 2)` would.
- nothing: Python cannot multiply text
  - Python can repeat text with `*`, though it cannot multiply two pieces of text.
```

## Counting with two digits

In 305 the 3 is worth three hundreds, the 0 tells us there are
no tens and the 5 gives us five ones. Moving one place to the
left makes a digit worth ten times as much. We call this system
*decimal*, or base 10.

What if we only had two digits? We could use 0 and 1 to record
whether a switch was off or on. Each of those digits is a *bit*,
short for *binary digit*.

In *binary*, or base 2, we still count in columns. This time the
value of each column is double the one to its right. Let’s see
how that works for `1101`.

| Column worth | 8 | 4 | 2 | 1 |
|---|---|---|---|---|
| Bits of `1101` | 1 | 1 | 0 | 1 |

The 1s tell us to include 8, 4 and 1. The 0 tells us to leave
out 2. Written as powers of 2, the same calculation looks like
this. The small 2 beside `1101` tells us the base.

$$1101_2 = 1 \times 2^3 + 1 \times 2^2 + 0 \times 2^1 + 1 \times 2^0 = 8 + 4 + 0 + 1$$

What total do you get? Python uses the prefix `0b` to read a
number in binary. The two lines below give us a way to check
both readings of the table.

```python exec
id: everything-is-counting-1
print(0b1101)
print(8 + 4 + 0 + 1)
```

Both lines print `13`. By default, Python displays the result
in decimal even when we’ve written the input in binary.

### Your turn

The next cell starts with `0b1111`. Only one bit has changed
from `0b1101`. How much does that add to the value?

What would come next if we kept counting? You could try
`0b10000`, then choose a pattern of your own and use the column
values to predict what Python will print.

```python exec
id: everything-is-counting-2
print(0b1111)
```

## From a number to its bits

Suppose we know the number is 13. How could we recover those
four bits? Every column except the ones column is worth an even
number. Since 13 is odd, its last bit has to be 1.

That gives us a recipe of the kind we explored in
[Recipes are algorithms](tutorial:recipes-are-algorithms).
For a positive whole number, we can work one bit at a time.

1. Divide by 2. Record the remainder, either 0 or 1.
2. Use the whole part of the result for the next division.
3. Repeat until the whole part is 0.
4. Read the remainders in reverse order. We found the rightmost
   bit first.

For 13, `13 // 2` gives 6 and `13 % 2` gives 1. The cell below
shows each division and its remainder. Which bit would you
expect to find next, now that we’re working with 6?

```python exec
id: everything-is-bits-1
number = 13
print(number // 2, "remainder", number % 2)
number = number // 2
print(number // 2, "remainder", number % 2)
number = number // 2
print(number // 2, "remainder", number % 2)
number = number // 2
print(number // 2, "remainder", number % 2)
```

The remainders come out as 1, 0, 1, 1. Reading them back gives
`1101`. We’ve done the job of `digit_at` in base 2, starting
at place 0. If our starting number were zero, we could write
`0` straight away.

For a longer number we’d need more divisions. In Unit 3 we’ll
see how a loop can repeat those steps for us. For now Python
has a built-in function we can use. `format(13, "b")` returns
the binary digits of 13 as text.

```python exec
id: everything-is-bits-2
print(format(13, "b"))
print(format(100, "b"))
```

### Your turn

What would 25 look like in binary? You could work through the
divisions on paper, then replace `100` with `25` in the cell
above to check. To go back the other way, put `0b` in front
of your digits inside `print(...)`.

## How many bits is enough?

How can we tell a display which bars to light? We can give each
of its seven *segments*{.term} a bit of its own. Here’s the
[display from the last lesson](tutorial:numbers-a-computer-can-hold#powers-and-how-many-times)
with the bits in order from left to right.

| Segment | g | f | e | d | c | b | a |
|---|---|---|---|---|---|---|---|
| Position | middle | upper left | lower left | bottom | lower right | upper right | top |
| Value | 64 | 32 | 16 | 8 | 4 | 2 | 1 |

The digit 1 lights only b and c, giving `0000110`. The digit 8
lights all seven, giving `1111111`. The cell below prints the
number stored for each pattern. What would the display draw
for the third one?

```python exec
id: everything-is-bytes-1
print(0b0000110)
print(0b1111111)
print(0b1011011)
```

```question
id: everything-is-segments-guess
type: multiple-choice
answer: 3

Reading `1011011` from left to right gives us g, e, d, b and a.
Which digit do those five segments draw?

- 1
  - A 1 lights only the two segments on the right.
- 7
  - A 7 lights the top and the two on the right, with no middle.
- 2
  - The top, upper right, middle, lower left and bottom form a 2.
- 9
  - A 9 lights the upper left segment, f, and the lower right, c.
```

A *byte* is a group of eight bits. For each of the 128 ways to
set the seven segments we have two choices for the spare bit.
A display can use it to switch a decimal point on or off.

That gives us $2^8 = 256$ patterns. If we use them to count from
zero, the first is `00000000` (0) and the last is `11111111`
(255). We’ve used one of our patterns on zero.

Now let’s turn the question round. A Full HD screen has 2,073,600
*pixels*{.term}. How many bits would we need to give every pixel
a different number?

Each extra bit doubles the number of patterns. Python’s `math.log2`
tells us how many doublings would take us from 1 to 2,073,600.
The second line of output lets us check whether 21 bits would
give us enough patterns.

```python exec
id: everything-is-bytes-2
import math

print(math.log2(2073600))
print(2 ** 21)
```

The first result is about 20.98. With 20 bits we’d have
$2^{20} = 1{,}048{,}576$ patterns, well short of what we need.
With 21 we have 2,097,152, enough for every pixel.

When we use an integer in Python, we don’t have to choose its
size in advance. Python can use more memory as the number grows.
You could try `print(2 ** 100)` in the cell above.

## Adding in binary

What happens when two 1s meet in the same column? In binary
$1 + 1 = 10_2$. We write 0 in that column and carry a 1 to the
next column on the left. That’s the same exchange as swapping
two ones for one two.

Here’s $0110_2 + 0111_2$, or 6 + 7. The top row shows the
carries above the columns where we’ll use them.

| | 8 | 4 | 2 | 1 |
|---|---|---|---|---|
| carry | 1 | 1 | | |
| | 0 | 1 | 1 | 0 |
| + | 0 | 1 | 1 | 1 |
| = | 1 | 1 | 0 | 1 |

Reading from the right, the ones column gives 1. In the twos
column we have two 1s, so we write 0 and carry 1. That leaves
three 1s to add in the fours column.

Three in binary is `11`. We write 1 in the fours column and carry
1 into the eights. We end up with $1101_2$. The next cell shows
the sum in decimal and in binary.

```python exec
id: everything-is-adding-1
print(0b0110 + 0b0111)
print(format(0b0110 + 0b0111, "b"))
```

### Your turn

How many columns will the answer to $1011_2 + 0101_2$ need?
After working through the carries, you can adapt either line
from the previous cell to check your sum below.

```python exec
id: everything-is-adding-2
# Check 1011 + 0101 here
```

## Hexadecimal: binary, written short

A row of four bits has $2^4 = 16$ possible patterns. What if
each pattern had a single symbol of its own? We could write a
whole row of our picture with just one character.

That’s the idea behind *hexadecimal*, or *hex* for short. It’s
base 16. The first ten digits are 0 to 9, then A, B, C, D, E
and F stand for 10 through 15. Here are a few of the patterns
we’ll use.

| Hex | 0 | 1 | 6 | 7 | 9 | F |
|---|---|---|---|---|---|---|
| Bits | 0000 | 0001 | 0110 | 0111 | 1001 | 1111 |

We can write a byte with two hex digits. The display’s 8 with
the decimal point off is `01111111`. Splitting it into `0111`
and `1111` gives us `7F`.

Python uses `0x` to read a number in hex. To go the other way,
`format(n, "X")` gives us hex digits as text, using capital
letters. Which results below would you expect to describe the
same number?

```python exec
id: everything-is-hex-1
print(0xFF)
print(0x7F)
print(format(255, "X"))
print(format(0b1111111, "X"))
```

## Tools for your toolkit

The first two lines give `255` and `127`. The last two give
`FF` and `7F`. Let’s add three functions to the *toolkit*{.term}
we started with `digit_at` on
[Numbers a computer can hold](tutorial:numbers-a-computer-can-hold).

- `to_binary` returns the digits of a whole number in binary.
- `to_hex` will do the same in hex once we replace the `?`
  with the letter that tells `format` to use capital hex digits.
- `pixel_row` turns each 1 into a `#` and each 0 into a dot.

A row needs four pixels even when its first pixel is dark.
For example, `to_binary(6)` gives `"110"`. Calling `.zfill(4)`
adds a zero on the left to make `"0110"`. Two calls to
`.replace` then turn that text into `".##."`.

```python exec
id: everything-is-toolkit
toolkit: yes
def to_binary(n):
    """Give the whole number n (0 or more) in binary, as a string of 0s and 1s."""
    return format(n, "b")


def to_hex(n):
    """Give the whole number n (0 or more) in hexadecimal, as a string, with capital letters."""
    return format(n, "?")


def pixel_row(bits, width=4):
    """Give a row of pixels as text: # for each 1 bit, . for each 0 bit.

    bits is a whole number from 0 up to 2 ** width - 1. width is how
    many pixels wide the row is: 4 unless you say otherwise.
    """
    ones_and_zeros = to_binary(bits).zfill(width)
    return ones_and_zeros.replace("1", "#").replace("0", ".")
```

```python toolkit-reference
for: everything-is-toolkit
def to_binary(n):
    """Give the whole number n (0 or more) in binary, as a string of 0s and 1s."""
    return format(n, "b")


def to_hex(n):
    """Give the whole number n (0 or more) in hexadecimal, as a string, with capital letters."""
    return format(n, "X")


def pixel_row(bits, width=4):
    """Give a row of pixels as text: # for each 1 bit, . for each 0 bit.

    bits is a whole number from 0 up to 2 ** width - 1. width is how
    many pixels wide the row is: 4 unless you say otherwise.
    """
    ones_and_zeros = to_binary(bits).zfill(width)
    return ones_and_zeros.replace("1", "#").replace("0", ".")
```

Defining `to_hex` and calling it are two separate steps. We can
run the cell with the `?` still in place. What happens when the
comparison table actually calls the function?

```inputs
for: everything-is-toolkit
to_binary(13)
to_binary(0)
to_hex(255)
to_hex(127)
pixel_row(9)
pixel_row(6)
pixel_row(1, 8)    # a row 8 pixels wide
```

```solution
for: everything-is-toolkit
def to_binary(n):
    """Give the whole number n (0 or more) in binary, as a string of 0s and 1s."""
    return format(n, "b")


def to_hex(n):
    """Give the whole number n (0 or more) in hexadecimal, as a string, with capital letters."""
    return format(n, "X")


def pixel_row(bits, width=4):
    """Give a row of pixels as text: # for each 1 bit, . for each 0 bit.

    bits is a whole number from 0 up to 2 ** width - 1. width is how
    many pixels wide the row is: 4 unless you say otherwise.
    """
    ones_and_zeros = to_binary(bits).zfill(width)
    return ones_and_zeros.replace("1", "#").replace("0", ".")
```

### Your turn

1. Before editing the cell, compare the two columns. A
   `ValueError` in the `to_hex` rows tells us that `format`
   doesn’t recognise `"?"`.
2. Which letter did we use in the last section? Once you’ve
   replaced the `?`, run the toolkit cell and compare again.
3. How many sixteens fit into 100, and what’s left? You can
   check your hex digits with `print(to_hex(100))`.

## A digit drawn in pixels

Let’s go back to the 8. This time we’re using a *pixel font*,
where each digit is drawn on a grid four pixels wide and seven
tall. The top row, `.##.`, gives us `0110` in binary, or 6 in
hex. The next row, `#..#`, gives us `1001`, or 9.

Reading down the rows, we get `0x6996996`. Where would you
expect the other two 6s to appear in the picture?

<img src="eight-as-bits.svg" alt="The digit 8 drawn on a grid 4 pixels wide and 7 pixels tall. Beside each row are its bits and its hex digit: 0110 is 6, 1001 is 9, 1001 is 9, 0110 is 6, 1001 is 9, 1001 is 9, and 0110 is 6. Read from top to bottom, the hex digits make 0x6996996.">

To draw the picture, `digit_at(eight, 6, 16)` picks out the digit
in place 6 using base 16. We count places from the right starting
at 0, so place 6 gives us the first row and place 0 the last.
Each call to `pixel_row` draws one of those rows.

```python exec
id: everything-is-glyph-1
eight = 0x6996996
print(pixel_row(digit_at(eight, 6, 16)))
print(pixel_row(digit_at(eight, 5, 16)))
print(pixel_row(digit_at(eight, 4, 16)))
print(pixel_row(digit_at(eight, 3, 16)))
print(pixel_row(digit_at(eight, 2, 16)))
print(pixel_row(digit_at(eight, 1, 16)))
print(pixel_row(digit_at(eight, 0, 16)))
```

Here’s something I find strange and a little lovely. If we ask
Python to `print(0x6996996)`, it shows `110717334`. We can give
that same number to the program above and see an 8. The bits
haven’t changed. What makes them a picture is our agreement
about how to read them.

<aside class="dl-note" id="everything-is-note-font">

**Fonts made of dots.** A common kind of small text screen, found on
printers and many other machines, draws each letter in a cell 5 dots
wide and 8 dots tall. Our font is a model with 4 columns, chosen so
that each row is exactly one hex digit.

</aside>

### Your turn

What would `0x691248F` draw? The last row has an F, so all four
pixels will be lit. You can check your prediction by changing the
value of `eight` in the cell above.

For a design of your own, you could start with a four-by-seven
grid on paper, then turn each row into four bits and one hex
digit. Would someone else be able to draw it from your number?

## How #FF8800 makes orange

On a web page, six hex digits after a `#` can describe a colour.
We read them in pairs, first red, then green, then blue. Each
pair gives a value from `00` (0) to `FF` (255).

Here’s how `#FF8800` splits into three bytes.

| | Red | Green | Blue |
|---|---|---|---|
| Hex | FF | 88 | 00 |
| Value in decimal | 255 | 136 | 0 |

The red value is as high as it can go, green is a little over
halfway up the scale and blue is zero. That combination gives
us orange.

```question
id: everything-is-colour-guess
type: multiple-choice
answer: 3

What colour would we get if we swapped the red and blue
values to make `#0088FF`?

- a bright red
  - The first pair gives the red value. Here it’s `00`.
- a dark orange
  - Orange needs a lot of red, and `00` is none.
- a sky blue
  - No red, some green (`88`) and full blue (`FF`).
- a pale grey
  - A grey has all three pairs equal.
```

The next cell draws four colours side by side. The square
brackets group the colour codes into a *list*. A second list,
`[1, 1, 1, 1]`, gives the four bars equal heights. We’ll take
a closer look at lists in Unit 5.

```python exec
id: everything-is-colour-1
import matplotlib.pyplot as plt

colours = ["#FF8800", "#0088FF", "#FFFF00", "#888888"]
plt.figure(figsize=(6, 2))
plt.yticks([])
plt.bar(colours, [1, 1, 1, 1], color=colours)
```

In `#888888` all three values are equal. We can use equal
values to choose any of the 256 shades of grey, from `#000000`
(black) to `#FFFFFF` (white).

### Your turn

How could you make a darker version of `#FF8800`? One route
is to halve each of the three values, rounding down to a whole
number. To compare the two oranges, you can add your colour
to `colours` and a fifth `1` to the list of heights.

## Why 0.1 + 0.2 is not 0.3

So far we’ve used whole numbers. On paper, one tenth plus two
tenths is exactly three tenths. The first line below prints
Python’s sum. The second uses `==` to check whether the result
equals the value Python stores for `0.3`. What do you expect
to see?

```python exec
id: everything-is-float-1
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
```

Python prints `0.30000000000000004` and then `False`. Where
did that last 4 come from?

Python stores values like `0.1` as a type of number called a
*float*{.term}. To see how that works, imagine extending our
binary table to the right of the point. Each new column is
worth half as much as the one before it.

We can make $0.75$ with a half and a quarter, so in binary it’s
$0.11_2$. For one tenth we need a pattern that repeats forever.

$$0.1 = 0.000110011001100110011\ldots_2$$

We meet the same problem in decimal with $\frac{1}{3} = 0.333\ldots$.
A float has room for a limited number of binary digits, so
Python rounds to a nearby value. The next cell shows each
stored value to 20 decimal places.

```python exec
id: everything-is-float-2
print(format(0.1, ".20f"))
print(format(0.75, ".20f"))
```

The extra places for `0.75` are all zeros. For `0.1`, we can
see the small difference between one tenth and the value Python
stored. Rounding happens when Python stores `0.2` and `0.3` too,
and can happen again when it adds two floats.

The `==` operator compares the stored values exactly. What if we
only need the sum to agree with 0.3 to ten decimal places? What
if the amounts are prices we could count in whole cents?

```python exec
id: everything-is-float-3
print(round(0.1 + 0.2, 10) == 0.3)
print(10 + 20 == 30)
```

Both lines print `True`. The first rounds the sum before
comparing it. The second adds 10 cents and 20 cents as integers,
so the whole calculation is exact. There’s more about how
floats work in
[How a computer stores a number](tutorial:how-a-computer-stores-a-number).

<details class="dl-why"><summary>Why this way?</summary>

Why work through four divisions by hand if `format(13, "b")`
can give us the answer in one line? I wanted us to see why
the first remainder belongs on the right. Once we can explain
that, we can use `format` to try out different pictures without
doing all those divisions for every row.

When we get to loops in Unit 3, we’ll have another way to
explore the same idea. How would we write a function to do the
divisions and put the remainders in the right order?

</details>

## Four questions, looking back

| Question | On this page |
|---|---|
| What is named here? | A bit, a byte, the places in a number and each of our three new functions. |
| What is promised? | Each function’s *docstring*{.term} says what it should return. The comparison table lets us check examples. |
| What happens when? | We find bits from right to left by dividing, then draw the rows of the 8 from top to bottom. |
| What does this space let us do? | A byte gives us 256 patterns. Python can use more bits for larger integers, while a float has limited precision. |

## What we have now

| Term or move | What it means |
|---|---|
| bit | one 0 or 1 |
| binary, base 2 | Each place is worth twice the place to its right. |
| byte | eight bits, giving 256 patterns |
| hexadecimal, base 16 | digits 0–9 and A–F, with four bits per digit |
| `0b1101`, `0xFF` | a number written in binary, or in hex, in Python |
| `format(n, "b")`, `format(n, "X")` | a whole number as binary text, or as hex text |
| `#RRGGBB` | a colour written as three pairs of hex digits for red, green and blue |
| `to_binary(n)`, `to_hex(n)` | functions that return the digits as text |
| `pixel_row(bits, width=4)` | a function that draws a row of lit and dark pixels |
| `0.1 + 0.2` | a sum of two floats that have both been rounded to fit |

On the practice page you can design colours, read a new picture
and work out when a counter will run out of space. After that,
[When Python says no](tutorial:when-python-says-no) explores how
to read an error message and decide what to try next.

## Where to read more

The dewlab page [How programming languages came to be](tutorial:how-we-got-here)
meets binary and hexadecimal from another direction, with a small
converter to build.

Petzold, C. (2022). *Code: The Hidden Language of Computer Hardware and
Software* (2nd ed.). Microsoft Press. Starts from torches and switches
and builds a whole computer out of them, one bit at a time.

3Blue1Brown (2015). *How to count to 1000 on two hands.*
<https://www.youtube.com/watch?v=1SMmc9gQmHQ>. Each finger is one bit: up
or down. Grant Sanderson counts in binary on his fingers. Under three
minutes.

CrashCourse (2017). *Representing Numbers and Letters with Binary: Crash
Course Computer Science #4.*
<https://www.youtube.com/watch?v=1GSjbWt0c9M>. How the same ones and zeros
can stand for numbers and for letters. About eleven minutes.
