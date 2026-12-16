---
title: "Everything is ones and zeros — Practice"
practice_for: everything-is-ones-and-zeros
year: "2026-2027"
version: 2026.09.25.1
---

# Everything is ones and zeros — Practice

What changes when we read the same digits as a number, a picture
or a colour? You can start with a problem that interests you.
For the *binary*{.term} sums, a few columns on paper can help
you follow the carries.

The cell below is for any problem without a cell of its own.
You can copy a code example into it, or use it to test an idea
of your own. The **answer** under each problem opens separately.

Your *toolkit*{.term} includes `digit_at`, `to_binary`, `to_hex` and
`pixel_row`. The page can use a reference version for a missing
function. If `to_hex` gives a `ValueError` mentioning `?`, the
format letter in the previous lesson’s toolkit cell still needs
to be filled in.

```python exec
id: everything-is-practice-tools
print(to_binary(13), to_hex(255), pixel_row(9))
```

## Warm-up

**1. Predict.** Which number will Python display for each line?
You can check all three in the cell above.

```python
print(0b101)
print(0b1000)
print(0xA)
```

<details class="dl-answer"><summary>answer</summary>

`5`, `8` and `10`.

- `101` in binary uses the fours and ones columns, giving $4 + 1 = 5$.
- `1000` in binary has a single 1 in the eights column.
- `A` stands for ten in hex, so `0xA` gives `10`.

</details>

**2. Make.** On a *seven-segment display*{.term}, the digit 7
lights a, b and c. In our code, a is worth 1, b is worth 2 and
c is worth 4. What pattern of seven *bits*{.term} lights just
those segments?

You can check its value with `0b` and see its hex digits with
`to_hex`.

<details class="dl-answer"><summary>answer</summary>

Segments g, f, e and d are off, and c, b and a are on, so the pattern
is `0000111`.

```python
print(0b0000111)
print(to_hex(0b0000111))
```

Both lines print `7`. The pattern that draws a 7 also has
the value $4 + 2 + 1 = 7$. Is that a rule we could rely on
for other digits? The pattern for 1 gives us a test case.
Its bits are `0000110`, which gives the value 6.

</details>

**3. Explain.** How can we count to two in binary if there’s
no digit 2?

<details class="dl-answer"><summary>answer</summary>

The digits available in binary are 0 and 1. When we reach two,
we put a 1 in the twos column and a 0 in the ones column.
That gives $10_2$. In base 10 we make the same move when
we reach ten. We have digits 0 through 9, so we need two
columns to write 10.

</details>

**4. Another way.** In which base would $10 + 10 = 100$ be
true? How could we check that in Python?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. What does `10` mean when the second column from the right
   is worth two?
2. If we add two copies of that number, which column do we
   need for the result?

What would the second column have to be worth for $7 + 1 = 10$?

</details>

<details class="dl-answer"><summary>answer</summary>

It holds in binary. $10_2$ is 2, and $2 + 2 = 4$, which is $100_2$.

```python
print(0b10 + 0b10)
print(to_binary(0b10 + 0b10))
```

The first line prints `4` in decimal. The second prints `100`
in binary. The sum has the same value either way.

For the extra question in the hint, $7 + 1$ gives eight, so
we need base 8. The columns are worth 1, 8, 64 and so on.

</details>

## Core

**5. Make.** A keyboard can use MIDI to tell another instrument
which note to play. The notes are numbered from 0 to 127.
What’s the shortest binary pattern that represents 127? Would
it fit in a single *byte*{.term}?

<details class="dl-answer"><summary>answer</summary>

```python
print(to_binary(127))
```

The result is `1111111`. Seven bits give us $2^7 = 128$
patterns, exactly enough for all the note numbers from 0 to
127. That leaves one bit to spare in a byte.

</details>

<aside class="dl-note" id="everything-is-practice-note-midi">

**Two makers, one cable.** MIDI was first shown to the public in
January 1983, at a music trade show in the United States called NAMM.
Two keyboards from two different companies, a Sequential Circuits
Prophet-600 and a Roland Jupiter-6, played together over one cable. In
2013, Dave Smith of Sequential and Ikutaro Kakehashi of Roland were
given a Technical Grammy award for MIDI.

</aside>

**6. Predict.** Which hex digits will appear in the output?
Where does Python need to start a new column?

```python
print(to_hex(10), to_hex(15), to_hex(16), to_hex(255), to_hex(256))
```

<details class="dl-answer"><summary>answer</summary>

`A F 10 FF 100`.

- 10 and 15 are single hex digits, A and F.
- 16 is one sixteen and no ones, so in hex we write `10`.
- 255 fills both columns with the largest hex digit, giving `FF`.
- One more takes us to $16^2$, the first number that needs
  three hex digits. In hex that’s `100`.

</details>

**7. Make.** One green used for the Irish flag is `#169B62`.
What are its red, green and blue values on a scale from 0 to
255? You might work out one pair of digits by hand and use
Python to check all three.

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. The three pairs are `16`, `9B` and `62`. Which one gives
   the green value?
2. In `9B`, the 9 counts sixteens and the B counts ones.
   B stands for 11.
3. In Python, `0x` tells us to read the pair as hex.

Which value would you expect to be highest for the orange
`#FF883E` on the same flag?

</details>

<details class="dl-answer"><summary>answer</summary>

By hand, `9B` is $9 \times 16 + 11 = 144 + 11 = 155$.

```python
print(0x16, 0x9B, 0x62)
```

The output `22 155 98` gives red 22, green 155 and blue 98.
The green value is the largest of the three. For the orange
in the hint, the red value is largest at 255.

</details>

**8. Fix.** The cell below should give us `#FF8800` for red 255,
green 136 and blue 0. Where does its output start to differ
from the code we wanted? How could we fix it for any of the
three values?

```python exec
id: everything-is-practice-fix-colour
red = 255
green = 136
blue = 0
colour = "#" + to_hex(red) + to_hex(green) + to_hex(blue)
print(colour)
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. How many hex digits follow the `#` in the output?
2. What does `print(to_hex(0))` give on its own?
3. `to_hex` promises *hexadecimal*{.term} digits. What else
   do we need to make each value occupy exactly two places?

Would the same problem come up with a blue value of 10?

</details>

<details class="dl-answer"><summary>answer</summary>

The cell prints `#FF880`. The red and green pairs are complete,
but `to_hex(0)` gives `"0"`. We need `"00"` in a six-digit
colour code.

Python’s `format` can supply that extra zero. In `"02X"`,
the `X` asks for uppercase hex, the `2` sets a minimum width
of two digits and the `0` fills any empty place on the left.

```python
red = 255
green = 136
blue = 0
colour = "#" + format(red, "02X") + format(green, "02X") + format(blue, "02X")
print(colour)
```

The result is `#FF8800`. All values from 0 to 15 need a leading
zero. For example, 10 becomes `0A`.

</details>

**9. Predict.** In $1011_2 + 0110_2$, how far will the first
carry travel? You can check your columns against the output
of this line.

```python
print(to_binary(0b1011 + 0b0110))
```

<details class="dl-answer"><summary>answer</summary>

`10001`.

| | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|
| carry | 1 | 1 | 1 | | |
| | | 1 | 0 | 1 | 1 |
| + | | 0 | 1 | 1 | 0 |
| = | 1 | 0 | 0 | 0 | 1 |

The ones column gives 1. In the twos column, $1 + 1 = 10_2$,
so we write 0 and carry 1. Both the fours and eights columns
already have a 1, so that extra 1 sets off another carry in
each. The final carry starts the sixteens column.

In decimal the same calculation is $11 + 6 = 17 = 16 + 1$.

</details>

**10. Predict.** The 8 in the lesson was `0x6996996`. Below,
one hex digit has changed. Which row of the picture will be
different, and what digit will the new picture show? You can
check by running this code in the first cell on the page.

```python
glyph = 0x6999996
print(pixel_row(digit_at(glyph, 6, 16)))
print(pixel_row(digit_at(glyph, 5, 16)))
print(pixel_row(digit_at(glyph, 4, 16)))
print(pixel_row(digit_at(glyph, 3, 16)))
print(pixel_row(digit_at(glyph, 2, 16)))
print(pixel_row(digit_at(glyph, 1, 16)))
print(pixel_row(digit_at(glyph, 0, 16)))
```

<details class="dl-answer"><summary>answer</summary>

It draws a 0.

```text
.##.
#..#
#..#
#..#
#..#
#..#
.##.
```

The top and bottom rows are still `.##.` because 6 gives
`0110`. Changing the middle row from 6 to 9 replaces its
two lit pixels with `#..#`. That joins up the sides and leaves
the centre clear.

</details>

**11. Explain.** What if we made the grid five pixels wide
and kept it seven rows tall? Could one hex digit still describe
every possible row? How much space would we need if each row
had to start on a fresh hex digit?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. How many bits does a row of five pixels need?
2. How many bits can we store in one hex digit?
3. What’s the value of the row with all five pixels lit?

</details>

<details class="dl-answer"><summary>answer</summary>

A row of five pixels needs five bits. With all five lit, we
get `11111` in binary, or 31, which is `1F` in hex. A single
hex digit can only take us up to 15.

Giving each row two hex digits lets us store any pattern.
Seven rows use 14 hex digits, with three unused bits per row.
That’s the trade-off for keeping each row easy to pick out.
How many bits would the picture itself need if we put the
rows straight after each other without those gaps?

</details>

**12. Another way.** Dividing by 2 finds the rightmost bit
first. Could we start at the left instead?

For 200, we can subtract the largest *power*{.term} of 2 that
fits, then do the same with what’s left. What binary digits
do you get? `print(to_binary(200))` gives you a check.

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. The columns we need are worth 128, 64, 32, 16, 8, 4, 2 and 1.
2. The largest one that fits in 200 is 128. How much is left?
3. In each remaining column we write 1 if we can subtract its
   value, or 0 if we can’t.

Why does each power fit at most once when we work from left
to right?

</details>

<details class="dl-answer"><summary>answer</summary>

$200 - 128 = 72$, then $72 - 64 = 8$, then $8 - 8 = 0$. So we used 128,
64 and 8.

| 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |

That gives us `11001000`. If two copies of a power had fitted,
the power in the column to its left would have fitted too.
We would already have used it.

How would the digits change if we started with 100?

</details>

**13. Fix.** A rain gauge records 0.1 mm in the morning and
0.2 mm in the afternoon. The total should come to 0.30 mm
when rounded to two decimal places. The cell reports `False`.
How could you change the last line to check the rounded total?

```python exec
id: everything-is-practice-fix-rain
morning = 0.1
afternoon = 0.2
total_rain = morning + afternoon
print("Is it 0.3 mm?", total_rain == 0.3)
```

<details class="dl-answer"><summary>answer</summary>

```python
morning = 0.1
afternoon = 0.2
total_rain = morning + afternoon
print("Is it 0.3 mm?", round(total_rain, 2) == 0.3)
```

The result is `Is it 0.3 mm? True`. The sum of the two floats
is `0.30000000000000004`. Rounding to two decimal places before
comparing gives us the same value Python stores for `0.3`.
We chose two places because that’s what the question asks for.

</details>

## Stretch

**14. Another way.** One app costs €1.10 and another costs
€2.20. What does `print(1.10 + 2.20)` show?

How could we add the two prices exactly, then display the total
in euro and cents? The operators `//` and `%` from
[Numbers a computer can hold](tutorial:numbers-a-computer-can-hold)
can help separate the two parts.

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. What would each price be in cents?
2. How many whole euro are in the total?
3. Which operator gives you the cents left over?

What would Python display for `0.1 + 0.1 + 0.1`? What if
we added another two lots of `0.1`?

</details>

<details class="dl-answer"><summary>answer</summary>

The first sum prints `3.3000000000000003`. We can keep the
calculation exact by working in cents.

```python
first_cents = 110
second_cents = 220
total_cents = first_cents + second_cents
print(total_cents // 100, "euro and", total_cents % 100, "cent")
```

This prints `3 euro and 30 cent`. We’ve added two integers.
`// 100` gives the whole euro and `% 100` the remaining cents.

In the extra example, three lots of `0.1` give
`0.30000000000000004`, yet five give `0.5`. A half fits
exactly in binary. In this calculation the rounding happens
to bring us back to that exact value.

</details>

**15. Make.** A phone’s step counter starts at zero and needs
to record up to 100,000 steps. What’s the smallest number of
bits that would do the job? You could estimate it with
`math.log2` and check using powers of 2.

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. How many different readings are there from 0 to 100,000,
   including both ends?
2. After `import math`, `print(math.log2(100000))` will help
   you pick two neighbouring powers of 2 to test.
3. Which power gives enough patterns for all the readings?

How would the answer change if the highest reading were
65,536?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
import math

print(math.log2(100000))
print(2 ** 16, 2 ** 17)
```

The first line gives about 16.61. The second prints
`65536 131072`. There are 100,001 readings to store, including
zero, so we need 17 bits.

With 16 bits we have 65,536 patterns. Numbered from zero, they
end at 65,535. That means even a counter with a maximum reading
of 65,536 still needs 17 bits.

</details>

**16. Explain.** Imagine a video has 2,147,483,647 views.
One more view would take the count to $2^{31}$.

Suppose our counter uses a *signed* 32-bit integer. It can
represent negative and positive numbers as well as zero. In
this system half the patterns are used for negative numbers.
Why might that next view cause a problem? What would happen
if we used a Python integer for the count?

<details class="dl-answer"><summary>answer</summary>

There are $2^{32}$ patterns altogether, leaving $2^{31}$ for
zero and the positive numbers. The largest count is therefore
$2^{31} - 1 = 2{,}147{,}483{,}647$. One more view takes us
outside that range.

An *unsigned* counter uses all its patterns for zero and the
positive numbers. With the same 32 bits it could reach
$2^{32} - 1$.

Python’s integers can grow as needed, within the available
memory. You could check both boundaries with `print(2 ** 31)`
and `print(2 ** 32)`.

</details>

**17. Make.** How would you make a darker version of `#FF8800`
by halving each of its red, green and blue values? Let’s round
down with `//` and keep two hex digits per value. You can draw
the two colours side by side to compare them.

<details class="dl-hint"><summary>stuck? here are some steps</summary>
1. The starting values are 255, 136 and 0.
2. What kind of number does `255 // 2` give? What about `255 / 2`?
3. The format `"02X"` from problem 8 gives us two digits for
   each value.
4. For two bars of equal height, `plt.bar` needs two colour
   codes and two heights.

What if we moved each value halfway towards 255 instead?

</details>

<details class="dl-answer"><summary>answer</summary>

Here’s one way to put the two colours on the same chart.

```python
import matplotlib.pyplot as plt

red = 255 // 2
green = 136 // 2
blue = 0 // 2
darker = "#" + format(red, "02X") + format(green, "02X") + format(blue, "02X")
print(darker)

colours = ["#FF8800", darker]
plt.figure(figsize=(4, 2))
plt.yticks([])
plt.bar(colours, [1, 1], color=colours)
```

The new code is `#7F4400`. The red value drops to 127, green
to 68 and blue stays at 0. Using `255 / 2` would give us
`127.5`, a float. The `X` format expects an integer.

</details>
