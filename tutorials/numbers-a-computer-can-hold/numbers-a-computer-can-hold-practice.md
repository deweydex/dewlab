---
title: "Numbers a computer can hold — Practice"
practice_for: numbers-a-computer-can-hold
year: "2026-2027"
version: 2026.12.16.1
---

# Numbers a computer can hold — Practice

What does a result like `3.4` tell us when we’re counting folders?
How can a video player count the same fifteen minutes twice?
These problems ask you to match a calculation to the job it
needs to do.

For a **Predict** problem, it helps to have a result in mind
before running the *cell*{.term}. You can open **answer** under
each problem to compare methods.

The page can load your saved `digit_at` from the tutorial. If
you haven’t written it yet, there’s a reference version in the
toolkit.

## Warm-up

**1. Predict.** We’re putting 17 files into folders, with room
for five files in each. What will each line show? How many folders
will we need altogether?

```python exec
id: numbers-practice-predict-1
print(17 // 5)
print(17 % 5)
print(17 / 5)
```

<details class="dl-answer"><summary>answer</summary>

```text
3
2
3.4
```

Three full folders take 15 files. The two remaining files need
a fourth folder. That’s what `17 // 5` and `17 % 5` tell us
together.

The *rational number*{.term} 3.4 makes sense too. The files take
up three full folders and two fifths of the space in the fourth,
if we measure space in slots for files.

</details>

**2. Explain.** What is the smallest family of numbers, $\mathbb{N}$,
$\mathbb{Z}$, $\mathbb{Q}$ or $\mathbb{R}$, that each of these belongs to?

- (a) 12 *pixels*{.term} in a row
- (b) a temperature of −4 °C in Mullingar in January
- (c) a phone battery three quarters full, 0.75
- (d) $\pi$, the distance around a circle divided by its diameter

<details class="dl-answer"><summary>answer</summary>

(a) $\mathbb{N}$, a counting number.

(b) $\mathbb{Z}$, because it is a whole number below zero.

(c) $\mathbb{Q}$, because it is the fraction $\frac{3}{4}$.

(d) $\mathbb{R}$, because $\pi$ is not a fraction of two whole numbers.

The families overlap. For instance, 12 also belongs to
$\mathbb{Z}$, $\mathbb{Q}$ and $\mathbb{R}$.

</details>

**3. Predict.** Which part of the calculation will Python do
first in each line? What results will that give us?

```python exec
id: numbers-practice-predict-2
print(2 + 3 * 4)
print((2 + 3) * 4)
```

<details class="dl-answer"><summary>answer</summary>

`14`, then `20`.

In the first line Python multiplies 3 by 4, then adds 2.
In the second, the brackets group 2 and 3. Python adds them
and multiplies the result by 4.

</details>

**4. Make.** Suppose a phone sends a 50 KB photo in packets,
each carrying up to 6 KB (kilobytes) of the photo. How could
we show the number of full packets on one line and the number
of kilobytes in the last, smaller packet on the next?

```python exec
id: numbers-practice-make-1
# Your two lines here
```

<details class="dl-answer"><summary>answer</summary>

```python
print(50 // 6)
print(50 % 6)
```

Eight full packets carry 48 KB, leaving 2 KB for the last one.
Putting the quantities back together checks our result.

$$8 \times 6 + 2 = 50$$

We’ll use this check again in problem 15.

</details>

## Core

**5. Predict.** The last two lines both use `//`. What difference
will the decimal point in `10.0` make to the output?

```python exec
id: numbers-practice-predict-3
print(type(10 / 5))
print(10 // 4)
print(10.0 // 4)
```

<details class="dl-answer"><summary>answer</summary>

```text
<class 'float'>
2
2.0
```

`10 / 5` gives `2.0`, so `type` reports a *float*{.term}.

The next two calculations both round 2.5 down to 2. With two
*ints*{.term}, `10 // 4` gives the integer `2`. In `10.0 // 4`
one input is a float, so Python gives us a float as well, `2.0`.

</details>

**6. Fix.** A sensor recorded 12, 15 and 18 °C. Their average
should lie somewhere between 12 and 18, yet the cell gives
`33.0`. Which part of the calculation is being divided by 3?
How could we change it to find the average?

```python exec
id: numbers-practice-fix-1
print(12 + 15 + 18 / 3)
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

On paper we could write the average as $\frac{12 + 15 + 18}{3}$.
Which numbers sit above the line? What could we use in Python
to group them together?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
print((12 + 15 + 18) / 3)
```

In the original line Python worked out $18 \div 3 = 6$ first,
then $12 + 15 + 6 = 33$. The brackets let us add all three
temperatures first. Dividing the total, 45, by 3 gives `15.0`.

</details>

**7. Fix.** A video lasts 135 minutes. We’d like the player
to show `2 hours and 15 minutes`. Which part of the time does
the cell count twice? What change would give us the display
we want?

```python exec
id: numbers-practice-fix-2
minutes = 135
print(minutes / 60, "hours and", minutes % 60, "minutes")
```

<details class="dl-answer"><summary>answer</summary>

It shows `2.25 hours and 15 minutes`. The 2.25 hours already includes
the 15 minutes (a quarter of an hour), so the time is counted twice.

```python
minutes = 135
print(minutes // 60, "hours and", minutes % 60, "minutes")
```

`//` gives us the two full hours and `%` gives us the
15 minutes left over. We can also read these two values as
*base 60*{.term} digits using `digit_at(135, 1, 60)` and
`digit_at(135, 0, 60)`.

</details>

**8. Another way.** Can we take 5 away from 3? Think of one
situation where we’d have to stop because we only have three,
and another where −2 would tell us something useful. Which
number family would fit each situation?

<details class="dl-answer"><summary>answer</summary>

With three free seats on a bus we can’t seat a group of five.
We’re counting seats in $\mathbb{N}$. If we changed the
question to “How many seats are we short?”, we could answer
it with 2.

A temperature of 3 °C can fall by five degrees. In that case
−2 °C is a possible reading, and the integers $\mathbb{Z}$
give us room for it.

</details>

**9. Make.** A phone app sends two copies of a message in
round 1, four in round 2 and twice as many again in each
new round. Ireland’s 2022 census counted 5,149,139 people.

In which round would the app first send at least that many
copies **in a single round**? How could `math.log2` help us
decide?

```python exec
id: numbers-practice-make-2
import math

# Your line here
```

<details class="dl-answer"><summary>answer</summary>

```python
import math

print(math.log2(5149139))
```

`math.log2(5149139)` gives about 22.3. We can check the two
rounds on either side.

- Round 22 sends $2^{22} = 4{,}194{,}304$ copies.
- Round 23 sends $2^{23} = 8{,}388{,}608$ copies.

Round 23 is the first to clear the target. Could we conclude
that everyone in Ireland had received the message? What would
we need to know about who got each copy?

</details>

<aside class="dl-note" id="numbers-practice-note-census">

**Five million again.** The 2022 census counted more than five million
people. The last census to count that many in the same area was in
1851. After 1851 the number fell for more than a hundred years. It was
lowest in 1961, at 2,818,341.

</aside>

**10. Explain.** Suppose we add €0.10 to €0.20 and compare
the total with €0.30. What do you expect Python to show?
How would you explain the result?

```python exec
id: numbers-practice-explain-1
print(0.1 + 0.2 == 0.3)
```

<details class="dl-answer"><summary>answer</summary>

It shows `False`.

The floats for `0.1`, `0.2` and `0.3` are all approximations.
The sum appears as `0.30000000000000004`. The two sides of
`==` differ by a tiny amount, so the equality check fails.

For this example, `round(0.1 + 0.2, 2) == 0.3` gives `True`.
We can also count in cents from the start. In `10 + 20 == 30`
all three numbers are exact integers. The next tutorial looks
at why Python can’t store one tenth exactly as a float.

</details>

**11. Make.** A microwave timer has 754 seconds left. How
could `digit_at` give us the minutes and seconds, then the
four individual digits on the display in order from left to right?

```python exec
id: numbers-practice-make-3
# Your lines here
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. The seconds are the digit in place 0, in base 60.
2. The minutes are the digit in place 1, in base 60.
3. Each of those is a number from 0 to 59. Its tens digit is place 1,
   and its ones digit is place 0, in base 10.

Why can we leave out the third argument in the base-10 calls?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
minutes = digit_at(754, 1, 60)
seconds = digit_at(754, 0, 60)
print(minutes, seconds)
print(digit_at(minutes, 1), digit_at(minutes, 0), digit_at(seconds, 1), digit_at(seconds, 0))
```

The output is `12 34`, then `1 2 3 4`, so the timer reads 12:34.
That accounts for all $12 \times 60 + 34 = 754$ seconds. The
last four calls use the *default value*{.term} of 10 for `base`.

</details>

**12. Make.** On a piano, one A has a frequency of 110 Hz
and a higher A has a frequency of 1,760 Hz. A hertz (Hz) is
one vibration per second. Each octave up doubles the frequency.

How many octaves apart are the two notes? Which number could
you give `math.log2` to find out?

```python exec
id: numbers-practice-make-4
import math

# Your line here
```

<details class="dl-answer"><summary>answer</summary>

```python
import math

print(math.log2(1760 / 110))
```

The higher A vibrates $1760 \div 110 = 16$ times as fast.
The result is `4.0` because $2^4 = 16$. We can follow the four
octaves by doubling the frequency each time, from 110 to 220,
440, 880 and finally 1,760 Hz.

</details>

## Stretch

**13. Another way.** How could we work out $\log_2 1024$
on paper? You might start at 1 and double. What if we started
at 1,024 and went the other way?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

The first halving takes us from 1,024 to 512. How many more
would take us to 1? It might help to mark each halving with
an arrow and count the arrows.

What if we started at a million? How many halvings would it take
to get **below** 1? How does that compare with `math.log2(1000000)`?

</details>

<details class="dl-answer"><summary>answer</summary>

The sequence is 1,024, 512, 256, 128, 64, 32, 16, 8, 4, 2, 1.
There are eleven numbers and ten steps between them. Reading
the sequence backwards gives ten doublings, so $\log_2 1024 = 10$.

Starting from a million, the nineteenth halving leaves us
just above 1 and the twentieth takes us below it. That fits
with `math.log2(1000000)`, about 19.93.

</details>

**14. Fix.** The *function*{.term} below returns 0 for 2026,
even though the tens digit is 2. At what point do we lose
the digit we wanted? How would you change the calculation
so it works for 57 as well?

```python exec
id: numbers-practice-fix-3
def tens_digit(number):
    """Give the tens digit of a whole number."""
    return number % 10 // 10
```

```inputs
tens_digit(2026)
tens_digit(57)
```

```solution
def tens_digit(number):
    """Give the tens digit of a whole number."""
    return number // 10 % 10
---
`2026 % 10` leaves 6. Now the tens digit is gone. Dividing
any digit from 0 to 9 by 10 using `//` gives 0, which explains
why the original function always returned the same answer.

Changing the order lets us keep the digit we want. `2026 // 10`
gives 202, then `202 % 10` picks out 2.

There’s another way to keep the tens digit. `number % 100`
gives us the last two digits, 26. Then `26 // 10` leaves 2.
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

What does `57 % 10` keep? What does `57 // 10` keep? Which
one leaves you with the digit you need for the next step?

</details>

**15. Predict.** For `7 // 2` and `7 % 2` we got 3 and 1.
If we start with −7, which of those results will change?

```python exec
id: numbers-practice-predict-4
print(-7 // 2)
print(-7 % 2)
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Where would you mark $-7 \div 2 = -3.5$ on a number line?
2. Which integer is immediately below it?
3. If you multiply that integer by 2, how much would you need
   to add to get back to −7?

</details>

<details class="dl-answer"><summary>answer</summary>

`-4`, then `1`.

On a number line, −3.5 falls between −4 and −3. Floor division
rounds **down**, towards the smaller number. That gives −4.
Dropping the decimal part would take us towards zero, to −3.

The remainder makes the check from problem 4 work.

$$(-4) \times 2 + 1 = -7$$

What if the division came out exactly? We can check that case
with `-8 // 2` and `-8 % 2`.

</details>

**16. Make.** We’re shrinking a photo from 1,920 pixels wide to
1,280. Let’s measure a position from the left edge, in pixels.
The left edge is at 0 and the right edge is at the full width.

How could `scale(position, from_width, to_width)` return the
same fraction of the way across the new image? A position can
fall between whole pixels. We’ll keep that fraction for now.

A *docstring*{.term} can describe what the function promises.
Which two examples would you use to test it with `assert`?

```python exec
id: numbers-practice-make-5
def scale(position, from_width, to_width):
    """Your promise here."""
    ...
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Where would a mark halfway across the original image end up?
2. How could we express the fraction of the width that lies to
   the left of any mark?
3. Once we have that fraction, what *expression*{.term} would
   give the new position in pixels?

What happens to a mark one pixel from the left edge if we
shrink a three-pixel image to two pixels?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
def scale(position, from_width, to_width):
    """Return where column position moves to, when an image
    from_width pixels wide is scaled to to_width pixels wide."""
    return position / from_width * to_width

assert scale(960, 1920, 1280) == 640
assert scale(100, 400, 200) == 50
```

Dividing the position by the old width gives a fraction.
Multiplying by the new width turns it back into a distance.
For example, 960 is halfway across 1,920, so it moves to
640, halfway across 1,280.

For the smaller example, `scale(1, 3, 2)` gives about 0.67.
That’s a position between 0 and 1. Choosing which column to
light on a screen would be a separate decision.

</details>

**17. Explain.** How would you introduce logarithms to someone
for the first time? You could start with the question about
lights, or with a rule such as
$\log_2(a \times b) = \log_2 a + \log_2 b$ for positive $a$ and $b$.

What might each starting point help someone notice? How would
you bring the other idea into the conversation?

<details class="dl-answer"><summary>answer</summary>

I’d start with a display that has three lights and add another
two. The original lights give 8 patterns and the new pair
give 4. We can combine each of the 8 patterns with each of
the 4, giving $8 \times 4 = 32$.

Now we have two ways to count the lights. We could ask how many
lights give 32 patterns, or count the lights in each group and
add. The two lines below try those approaches.

```python
import math

print(math.log2(8 * 4))
print(math.log2(8) + math.log2(4))
```

Both lines give `5.0`. That’s one example of the rule. Starting
with the rule might help someone spot a shortcut for working
with large products. The lights give us a way to explain why
a multiplication on one side becomes an addition on the other.

</details>
