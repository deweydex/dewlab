---
title: "Recipes are algorithms — Practice"
practice_for: recipes-are-algorithms
year: "2026-2027"
version: 2026.09.25.1
---

# Recipes are algorithms — Practice

Could someone follow your plan without having to guess what you
meant? For the problems in *pseudocode*{.term}, you can compare
your steps with the ones under **answer**. A good test is to try
both plans on the same example.

For a **Predict** problem, the idea is to work out what a
*cell*{.term} will display before running it. If the result
differs from your prediction, which line accounts for the
difference?

## Warm-up

**1. Explain.** What decision does each instruction leave to
the reader? How could we make each one precise enough for a
robot to follow?

- (a) Add salt to taste.
- (b) Leave the tea to brew for a bit.
- (c) Turn left after a while.

<details class="dl-answer"><summary>answer</summary>

Here are three possible rewrites.

- (a) “Add a quarter of a teaspoon of salt.” We’ve chosen an
  amount because the robot has no way of knowing our taste.
- (b) “Wait three minutes, then remove the tea bag.” Now the
  robot can use a timer to decide when to act.
- (c) “Take the second turn on the left.” Counting turns gives
  the robot a way to recognise the junction, provided we agree
  on a starting point and what counts as a turn.

</details>

**2. Predict.** We’re estimating the length of a playlist.
What number will the cell display, and what does it measure?

```python exec
id: recipes-practice-predict-1
songs = 12
minutes = songs * 4
print(minutes)
```

<details class="dl-answer"><summary>answer</summary>

The cell displays `48`. The *name*{.term} `songs` points to 12.
We’re allowing four minutes per song, so the estimate is
12 × 4, or 48 minutes.

</details>

**3. Explain.** Where can you see *sequence*{.term},
*selection*{.term} or *repetition*{.term} in the instructions
below? An example may involve more than one idea.

- (a) Do 10 press-ups.
- (b) If it is raining, take an umbrella.
- (c) Warm up, then run, then stretch.
- (d) Keep stirring the porridge until it is thick.

<details class="dl-answer"><summary>answer</summary>

- (a) One press-up repeated ten times gives us repetition
  with a fixed count.
- (b) The rain decides whether we take the umbrella. That’s
  selection.
- (c) Warming up, running and stretching form a sequence.
- (d) Stirring is repeated too. This time a check decides when
  to stop. How could a machine tell whether the porridge was
  thick enough?

</details>

**4. Make.** A phone has eight photos to back up tonight.
Each takes about 3 MB (megabytes). How much space will the
backup need? Let’s use a *variable*{.term} called `photos` for
the number of photos and print the estimated total in MB.

```python exec
id: recipes-practice-make-1
# Your code here
```

<details class="dl-answer"><summary>answer</summary>

```python
photos = 8
print(photos * 3)
```

The cell displays `24`, so the estimate is 24 MB. What does
the 3 stand for? Giving it a name makes that visible. With
`photo_mb = 3` the calculation becomes `print(photos * photo_mb)`.

</details>

## Core

**5. Predict.** Which value of `score` will Python use to work
out the bonus? What will the last line display?

```python exec
id: recipes-practice-predict-2
score = 10
bonus = score * 2
score = 50
print(bonus)
```

<details class="dl-answer"><summary>answer</summary>

The bonus is `20`. When Python reaches `bonus = score * 2`,
`score` is 10. The next line changes `score` to 50. We’d need
to run the calculation again to update `bonus`.

Where could you move one line to get a bonus of 100?

</details>

**6. Predict.** How many lines will this cell show, and what are they?

```python exec
id: recipes-practice-predict-3
def chorus():
    print("Hey, hey, hey!")

print("Verse one")
chorus()
print("Verse two")
chorus()
chorus()
```

<details class="dl-answer"><summary>answer</summary>

We get five lines of output.

```text
Verse one
Hey, hey, hey!
Verse two
Hey, hey, hey!
Hey, hey, hey!
```

The `def` line defines the *function*{.term}. Each of the
three calls to `chorus()` prints the same line. The two
verses tell us where those calls happened.

</details>

**7. Fix.** This program should display two steps in starting
a phone. The first time we run it, Python stops at `start_up()`.
What does the last line of the error tell us? How could we get
both messages to appear without adding any code?

```python exec
id: recipes-practice-fix-1
start_up()

def start_up():
    print("Check the battery.")
    print("Show the lock screen.")
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. A `NameError` means Python couldn’t find a name it needed.
   Which name does the message mention?
2. Which line gives that name to the function?
3. When Python reaches the call, has it run that line yet?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
def start_up():
    print("Check the battery.")
    print("Show the lock screen.")

start_up()
```

Python starts at the top of the cell. The definition needs to
run before the call so that Python knows what `start_up` means.

After the corrected cell has run, what happens if you move the
call back to the top and run it again?

This time the call can use the definition from the previous
run. The cells on this page share a Python session. What you’ve
already run can affect the result, even if the code on the
screen looks exactly as it did the first time.

</details>

**8. Fix.** The function should display two steps for checking
a backup. Both steps are there, but Python can’t tell which
lines belong to the function. What would you change about the
layout?

```python exec
id: recipes-practice-fix-2
def save_backup():
print("Copy every new photo.")
print("Check that the copies open.")

save_backup()
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. What does the last line of the error say Python expected?
2. Compare the `print` lines with the ones in `make_tea` on
   the tutorial page. Where does each line start?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
def save_backup():
    print("Copy every new photo.")
    print("Check that the copies open.")

save_backup()
```

Python reports an `IndentationError`. The spaces at the start
of each `print` line tell Python that both lines belong to the
function. The final `save_backup()` begins at the left edge.
It calls the function once both steps have been defined.

</details>

**9. Make.** Imagine a game with a pedestrian crossing, one
car and a set of lights. A character can cross when the signal
is green and the car has stopped.

How could we describe the character’s turn in pseudocode, using
`REPEAT` or `WAIT until` for the wait and `IF` for a decision?
As in the tutorial, each line in the cell can start with `#`.

```python exec
id: recipes-practice-make-2
# Your plan here, one comment line at a time
```

<details class="dl-answer"><summary>answer</summary>

Here’s a first attempt. Would it work if the signal changed
while the character was waiting for the car?

```text
PRESS the button
REPEAT until the green man shows:
    WAIT one second
LOOK right, then left, then right again
IF a car is still moving towards the crossing:
    WAIT until it stops
CROSS the road
```

This plan assumes the signal will turn green and stay green
while the character waits. Those are assumptions about the
game’s *environment*{.term}.

What if the car stops just after the signal turns red? The
plan goes straight to `CROSS`. To handle that case, we could
check both conditions together each time through the loop.
Where would you put that check?

</details>

**10. Explain.** Suppose a card machine allows three attempts
to enter a PIN. What purpose does the limit serve? Where else
might we want to limit the number of attempts?

<details class="dl-answer"><summary>answer</summary>

A limit restricts the number of guesses. It also gives
the *algorithm*{.term} a way to finish even if the person
has forgotten the PIN.

A phone trying to connect to Wi-Fi faces a similar decision.
After several attempts it could stop and show a message.
What information would help the person decide what to do next?

</details>

<aside class="dl-note" id="recipes-practice-note-pin">

**Why four digits?** John Shepherd-Barron led the team behind
an early cash machine in Enfield, London, in 1967. He recalled
suggesting a six-digit code. His wife Caroline said she’d prefer
four digits. What would you take into account when deciding on
a length?

</aside>

**11. Make.** Imagine a robot pen at the top of a capital L,
facing down the page. What instructions would let it draw
the letter? Let’s put at least three `print` lines inside a
function called `draw_letter_l()` and call it to see the
instructions.

```python exec
id: recipes-practice-make-3
# Your function here
```

<details class="dl-answer"><summary>answer</summary>

```python
def draw_letter_l():
    print("Put the pen down at the top.")
    print("Draw a line 4 cm down.")
    print("Turn left.")
    print("Draw a line 2 cm long.")
    print("Lift the pen.")

draw_letter_l()
```

The turn is a quarter turn to the pen’s left. Since the pen
was facing down the page, it now moves towards the right edge
of the paper. Does tracing your instructions produce the letter
you expected?

</details>

**12. Another way.** The pen starts on the paper. To draw a
dashed line, we’ve written the following instruction twenty
times.

> Draw 1 cm, lift the pen, move another 1 cm and put the pen
> down again.

How could we write a shorter plan in pseudocode? Which part
would need to change if we wanted fifty dashes?

<details class="dl-answer"><summary>answer</summary>

```text
REPEAT 20 times:
    DRAW 1 cm
    LIFT the pen and MOVE 1 cm
    PUT the pen down
```

Both plans give us twenty dashes. To get fifty, we could
write thirty more copies of the original instruction. In the
shorter plan we only need to change 20 to 50.

Where does the pen finish in relation to the last dash?

</details>

**13. Explain.** Where might a dishwasher use sequence,
selection and repetition during a wash?

<details class="dl-answer"><summary>answer</summary>

- **Sequence.** The machine fills with water before it starts
  spraying the dishes.
- **Selection.** If the door is open, it waits. Otherwise it
  can start the wash.
- **Repetition.** A programme might run the rinse twice.

What could we change in the plan if we wanted a third rinse?

</details>

## Stretch

**14. Another way.** Think of a scoreboard. What will it
display after these three lines run?

```python exec
id: recipes-practice-another-1
goals = 2
goals = goals + 1
print(goals)
```

What would `goals = goals + 1` mean if we read it as an
equation? Is there a number $g$ for which $g = g + 1$?

<details class="dl-answer"><summary>answer</summary>

The scoreboard displays `3`.

As an equation about one number, $g = g + 1$ has no solution.
In Python the line describes a change. Python first works out
`goals + 1` using the current score of 2. Then it assigns the
result, 3, to `goals`.

We can describe that change with an equation too if we use
different names for the two scores.

$$\text{new score} = \text{old score} + 1$$

Which value does `goals` refer to just before the assignment,
and which does it refer to afterwards?

</details>

**15. Make.** A colour image uses three bytes of storage for
each pixel, one each for red, green and blue. We’re counting
just the pixel data.

Could we write `memory_for(width, height)` to print the number
of pixels and the number of bytes? A 4 by 3 image gives us a
small example to check by hand. How much space would we need
for a full screen of 1,920 by 1,080 pixels?

```python exec
id: recipes-practice-make-4
# Your function here
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. The function `make_tea_for(cups)` had one parameter. Here we
   have two, so we can start with `def memory_for(width, height):`.
2. How many pixels are in one row? How many rows are there?
3. Once we have the pixel count, how could we use it to find
   the total number of bytes?
4. Each `print` line belongs inside the function. The calls to
   `memory_for(4, 3)` and `memory_for(1920, 1080)` go after it,
   at the left edge.

For another version, suppose we can fit two pixels in each
byte. How many whole bytes would we need for a 3 by 3 image?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
def memory_for(width, height):
    print("Pixels:", width * height)
    print("Bytes:", width * height * 3)

memory_for(4, 3)
memory_for(1920, 1080)
```

The two calls produce four lines.

```text
Pixels: 12
Bytes: 36
Pixels: 2073600
Bytes: 6220800
```

The full screen needs just over six million bytes for the
pixels alone.

In the extra example in the hint we can fit two pixels in each
byte. Nine pixels fill four bytes and half of a fifth, so we
need five whole bytes. The next page looks at how Python
handles division when the result falls between two integers.

</details>

**16. Make.** Let’s return to square 97 in Snakes and Ladders.
How would you write a plan in pseudocode for a two-player game?
We can use `REPEAT` for turns and `IF` to check for snakes,
ladders and a win.

How would your plan handle a roll of six from 97? What about
a roll of four?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Where are the pieces before the first turn? Whose turn is it?
2. What happens between rolling the die and handing it to the
   other player?
3. If a move takes a player up a ladder to 100, when would you
   check for a win?
4. Which rule have you chosen for a roll that would take a
   player past 100?

</details>

<details class="dl-answer"><summary>answer</summary>

Here’s a starting point. We use 0 for a piece just off the
board and `player` to keep track of whose turn it is. One
decision about the finish is still missing.

```text
SET red TO 0
SET blue TO 0
SET player TO red
REPEAT until a player is on square 100:
    ROLL the die
    MOVE player forward by the number rolled
    IF player is at the bottom of a ladder:
        MOVE player to the top of the ladder
    IF player is on the head of a snake:
        MOVE player to the tail of the snake
    IF player is on square 100:
        SAY player wins
    OTHERWISE:
        SET player TO the other player
```

From 97, a roll of six would send the piece to 103. The
plan checks only for 100. If reaching or passing 100 counts
as a win, we could stop the piece at 100 whenever the roll
would take it further.

With an exact-roll rule the piece would stay on 97. With a
bounce-back rule it would also finish on 97. A roll of four
separates those two rules. One leaves the piece on 97 and the
other takes it to 99. Which line of your plan decides that?

</details>
