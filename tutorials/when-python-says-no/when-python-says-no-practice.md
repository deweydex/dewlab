---
title: "When Python says no: reading error messages — Practice"
practice_for: when-python-says-no
year: "2026-2027"
version: 2026.12.29.1
---

# When Python says no: reading error messages — Practice

A GPS calculation works once and fails the next time. A game
runs without a single error message but gives us a reason to
check the result. How would you investigate each one?

Several cells contain deliberate mistakes. You can try a repair
before opening the answer, or use the worked example to trace
one value back through the code.

## Warm-up

**1. Predict.** Which name will Python look for on line 2?
Before running the cell, decide whether Python will print
`28` or report an error.

```python exec
id: when-python-practice-typo
pixel_count = 28
print(pixel_cuont)
```

<details class="dl-answer"><summary>answer</summary>

```text
NameError: name 'pixel_cuont' is not defined. Did you mean: 'pixel_count'?
```

The `o` and `u` have changed places. Python can find
`pixel_count`, but the call asks for `pixel_cuont`. The
`NameError` gives us the exact spelling to check, even if
there’s no suggestion.

</details>

<aside class="dl-note" id="when-python-practice-note-did-you-mean">

**Did you mean…?** Python can suggest a name with a similar
spelling. If we’d written `pixel_cost` and a price had already
been stored under that name, Python could print the price
without warning us.

</aside>

**2. Explain.** A *traceback*{.term} can be many lines long. Why do we start
reading it at the last line?

<details class="dl-answer"><summary>answer</summary>

In the first problem, `NameError` tells us to look for a name
and `pixel_cuont` tells us which one. The line above shows
where Python tried to use the name. For a longer chain of calls
we can keep reading upwards to see how we got there.

</details>

**3. Fix.** A display lights every segment before showing
`0000`. Both steps belong inside `startup_steps`. What change
would let the function print both instructions?

```python exec
id: when-python-practice-startup
def startup_steps():
print("Light every segment for one second.")
    print("Show 0000.")


startup_steps()
```

<details class="dl-answer"><summary>answer</summary>

Python expected the function body to start after line 1.

```text
IndentationError: expected an indented block after function definition on line 1
```

The two steps sit at the same level inside the function. Four
spaces before each `print` put the instructions in line.

```python
def startup_steps():
    print("Light every segment for one second.")
    print("Show 0000.")


startup_steps()
```

Why light every *segment*{.term} first? A zero leaves the
middle bar dark. A broken middle bar could go unnoticed if
the only test were to show `0000`.

</details>

**4. Another way.** The scoreboard should read
`Goals this season: 14`. This attempt gives a `TypeError`.

```python
goals = 14
print("Goals this season: " + goals)
```

Can you get the same spacing in two different ways? In one
version, keep `+`. In the other, leave `goals` as a number
and pass both values to `print`.

```python exec
id: when-python-practice-goals
goals = 14
print("Goals this season: " + goals)
```

<details class="dl-answer"><summary>answer</summary>

```python
goals = 14
print("Goals this season: " + str(goals))
print("Goals this season:", goals)
```

The first line joins two strings, including the space after
the colon. The call to `str(goals)` gives us the *string*{.term}
`"14"`. The second line lets `print` add the space between the
label and the number. Both show `Goals this season: 14`.

</details>

## Core

**5. Predict.** The DART display has three messages ready.
How many will appear before Python stops?

```python exec
id: when-python-practice-dart
print("Leaving Bray now")
print("Next stop: Shankill")
print("Arriving at Dún Laoghaire)
```

<details class="dl-answer"><summary>answer</summary>

No. Nothing prints at all.

```text
  File "<cell when-python-practice-dart>", line 3
    print("Arriving at Dún Laoghaire)
          ^
SyntaxError: unterminated string literal (detected at line 3)
```

The final message has no closing quotation mark. Python
checks the grammar of all three lines before running the first
one. Once you close the string, all three messages print.

</details>

**6. Explain.** A GPS logger estimates average speed from
distance in metres and time in seconds. Both readings cover
300 metres. Why can we calculate a speed for only one of them?

After running the cell, use the *comments*{.term} at the end
to identify where the division failed and where the second
reading entered the program. What evidence do we have that the
formula can work?

```python exec
id: when-python-practice-speed
def speed(metres, seconds):
    return metres / seconds


def report(metres, seconds):
    print("Speed:", speed(metres, seconds), "metres per second")


report(300, 60)
report(300, 0)

# The line that failed:
# The line that is responsible:
```

<details class="dl-answer"><summary>answer</summary>

The first report prints `Speed: 5.0 metres per second`.
The second gives a traceback.

```text
Traceback (most recent call last):
  File "<cell when-python-practice-speed>", line 10, in <module>
    report(300, 0)
    ~~~~~~^^^^^^^^
  File "<cell when-python-practice-speed>", line 6, in report
    print("Speed:", speed(metres, seconds), "metres per second")
                    ~~~~~^^^^^^^^^^^^^^^^^
  File "<cell when-python-practice-speed>", line 2, in speed
    return metres / seconds
           ~~~~~~~^~~~~~~~~
ZeroDivisionError: division by zero
```

The first call used line 2 to divide 300 by 60. The same
division fails when line 10 supplies zero seconds. Line 6
passes the zero along to `speed`.

We can test the formula with a new reading of 300 metres in
30 seconds. We’d expect `10.0` metres per second. For the
original reading we’d need to check the times before we could
report a speed.

</details>

**7. Fix.** What was the average daily rainfall over these
three days? Once you’ve repaired the cell, decide whether the
dry day belongs in the count.

```python exec
id: when-python-practice-rain
monday_mm = 4.2
tuesday_mm = 0.0
wednesday_mm = 7.5
average_mm = (monday_mm + tuesday_mm + wendesday_mm) / 3
print("Average rainfall:", round(average_mm, 1), "mm")
```

<details class="dl-answer"><summary>answer</summary>

```text
NameError: name 'wendesday_mm' is not defined. Did you mean: 'wednesday_mm'?
```

On line 4, `wendesday_mm` has two letters swapped. Change it to
`wednesday_mm`, and the cell prints `Average rainfall: 3.9 mm`. The sum
is $4.2 + 0.0 + 7.5 = 11.7$ mm. Tuesday contributes no rain
but still counts as a day, so we divide by three. Dividing by
two would give the average for the wet days alone.

</details>

**8. Make.** Can the same score produce three different errors?
Keep `score = 250` and invent one line each for a `NameError`,
a `TypeError` and a `ZeroDivisionError`. To test one line at a
time, put a `#` in front of the other two.

```python exec
id: when-python-practice-make-errors
score = 250
# your three lines here
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Which change of spelling would introduce a new name?
2. Which operation on two numbers would fail if one became text?
3. Can you make a divisor equal to zero without typing `0`?

For another challenge, can you introduce a `SyntaxError` by
removing a single character?

</details>

<details class="dl-answer"><summary>answer</summary>

With the assignment in place, each of these lines can be
tested separately.

```python
score = 250
print(scor)                 # NameError: scor was never named
print("Score: " + score)    # TypeError: joining a string and an int
print(score / (score - 250))  # ZeroDivisionError: score - 250 is 0
```

The divisor `score - 250` is zero for this particular score.
For a divisor that stays zero whatever whole number we use,
we could try `score - score`. Removing a closing bracket from
any active line gives a `SyntaxError`.

</details>

**9. Predict.** A game reads the number of lives from a
settings file as text. A bonus is meant to double the number
of lives. What will Python print?

After the run, compare the display with the bonus we intended.
What would change if we started with `"12"`?

For a puzzle, try a few starting values from `"1"` to `"9"`.
How many times as large as the starting number is the number
on screen? Does the same pattern hold for two digits?

```python exec
id: when-python-practice-lives
lives = "3"
print(lives * 2)
```

<details class="dl-answer"><summary>answer</summary>

Python prints `33`. The game should award a total of six lives.

As in [Four questions for any puzzle](tutorial:four-questions),
multiplying a string by 2 repeats the text. We get two copies
of `"3"` side by side. With `"12"` we’d see `1212`, although
twice 12 is 24. Both runs follow Python’s rules, so we get no
error message.

Converting first with `int(lives) * 2` gives us the intended
total.

The original version has a pattern of its own. In 33, the
first 3 is worth 30 and the second is worth 3. So the
display shows **11 times** the starting number. The same
reasoning works for every digit from 1 to 9.

Repeating two digits shifts the first copy two places to the
left. Now $1212 = 1200 + 12$, or **101 times** 12. What
multiplier would you expect for three digits?

</details>

**10. Explain.** Here’s a message from a C compiler.

```text
scores.c:12:9: error: 'totl' undeclared (first use in this function)
```

Which file, which line, and what went wrong? Which Python error is the
closest to this one?

<details class="dl-answer"><summary>answer</summary>

The *compiler*{.term} reached line 12, column 9 in `scores.c`.
At that point there’s no declaration telling the compiler what
`totl` stands for. We could look for a similar name, such as
`total`, in the declarations above.

Python’s `NameError` gives a similar clue. The C compiler spots
the problem before the program runs. Python looks up a name
like `totl` when the line runs.

</details>

## Stretch

**11. Fix.** A form sends a brightness reading as text. We
want the display to show `FF`, the hexadecimal form of 255.
Can you keep the text on line 1 and change only the call on
line 2?

We’ll use `to_hex` from
[Everything is ones and zeros](tutorial:everything-is-ones-and-zeros).
If your saved function still has `"?"` in the `format` call,
even a whole number will give an error. You can choose
**Reference** beside **My code** above the first code cell
to try the finished function, then switch back.

```python exec
id: when-python-practice-hex
brightness = "255"
print(to_hex(brightness))
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

The reference function uses `X` to write whole numbers in
hexadecimal. The word `str` in the message tells us what the
function received. Would converting the text to a *float*{.term}
give us a whole-number type?

</details>

<details class="dl-answer"><summary>answer</summary>

The reference function gives us this message.

```text
ValueError: Unknown format code 'X' for object of type 'str'
```

The format code `X` doesn’t work on a string. We can convert
the text just for this call with `print(to_hex(int(brightness)))`.
If we need the number again later, we could convert the text
when we first store the reading instead.

```python
brightness = int("255")
print(to_hex(brightness))
```

Both versions print `FF`. Fifteen sixteens and fifteen ones
give us 255.

For a different `ValueError`, try `to_hex(int("twelve"))`.
Here `int` can’t read the word as digits. Python stops before
it can call `to_hex`.

</details>

**12. Another way.** A paint program shares 50 seconds equally
among the rows still to paint. The program stops on line 7.
Could the error be a sign that the picture is complete?

To find out where the zero comes from, you could print `left`
after line 4 and `rows_needed` just before the division. How
would the results change with 65 blue pixels instead of 75?

```python exec
id: when-python-practice-paint
pixels = 120
painted_red = 45
painted_blue = 75
left = pixels - painted_red - painted_blue
pixels_per_row = 10
rows_needed = left / pixels_per_row
seconds_per_row = 50 / rows_needed
```

<details class="dl-answer"><summary>answer</summary>

Here’s the part of the calculation up to the final division.
You can leave the division in the cell and still see both
values before the error.

```python
pixels = 120
painted_red = 45
painted_blue = 75
left = pixels - painted_red - painted_blue
print("left:", left)
pixels_per_row = 10
rows_needed = left / pixels_per_row
print("rows_needed:", rows_needed)
```

The two lines print `left: 0` and `rows_needed: 0.0`. All 120
*pixels*{.term} are painted. Both zeros are correct. The last
line assumes there’s at least one row to paint. When the image
is complete, the program should skip the division.

With 65 blue pixels, 10 pixels remain. A single row gets all
50 seconds. The final assignment stores `50.0` without
printing the value. To see the time, you can add
`print(seconds_per_row)` at the end.

</details>

**13. Predict.** Our *toolkit*{.term} function `digit_at` from
[Numbers a computer can hold](tutorial:numbers-a-computer-can-hold)
can return a digit from any place in a number. Given just
`2026`, will the reference function pick a place for us?

After running the cell, compare the inputs we supplied with
the ones the function expects.

```python exec
id: when-python-practice-missing-place
print(digit_at(2026))
```

<details class="dl-answer"><summary>answer</summary>

```text
TypeError: digit_at() missing 1 required positional argument: 'place'
```

An *argument* is a value supplied in a call. Here Python
has a value for `number` but none for `place`. The call fails
before the calculation starts.

We can ask for the ones with `digit_at(2026, 0)` and get `6`,
or for the tens with `digit_at(2026, 1)` and get `2`. We can
leave out the base because its *default value*{.term} is 10.
There’s no default for `place`.

</details>

**14. Make.** Can you design a puzzle where Python reports
the last line first? Choose three different kinds of mistake.
You could sketch the code on paper or reuse the cell in
problem 8 after keeping a copy of your work.

Predict the order of the three messages. If you run the puzzle,
repair one mistake at a time to check your prediction.

<details class="dl-hint"><summary>stuck? here are some steps</summary>

A missing bracket can stop the whole cell before any line
runs. For the other two mistakes, choose lines that fail only
when Python reaches them. Would swapping those lines change
the order of the messages?

</details>

<details class="dl-answer"><summary>answer</summary>

Here’s one possible puzzle.

```python
pixels = 12
width = 0
print("Rows:", pixels // width)
print("Pixels:", pixls
```

1. A `SyntaxError` on line 4 stops the cell before the division.
   Closing the bracket lets the cell start.
2. Line 3 now gives a `ZeroDivisionError`. With a width of 4,
   the first call prints `Rows: 3`.
3. Python reaches `pixls` on line 4 and raises a `NameError`.
   Changing the spelling to `pixels` gives us `Pixels: 12` too.

With the two original `print` lines swapped, the bracket still
needs attention first. This time the misspelt name comes up
before the division.

</details>

**15. Explain.** Which problem would you choose for a first
encounter with error messages? You might start with a short
example in the first week, wait until there’s a longer program
to investigate, or work with errors as they arise.

What would your choice help someone notice? What might they
miss?

<details class="dl-answer"><summary>answer</summary>

I’d start with the DART display. Three lines are enough to
test whether a mistake at the end can stop the first message
from appearing.

On its own, the display could leave the impression that an
error always prevents *all* output. I’d follow up with the
GPS logger. The first speed appears before the second reading
causes trouble. Together the examples give us a way to tell
when Python found each problem.

</details>
