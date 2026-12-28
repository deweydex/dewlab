---
title: "Debugging: from a report to the line that caused it"
year: "2026-2027"
version: 2026.12.28.1
covers:
  a-star-goes-missing:
    covers: [CMPS-LO8]
  keeping-a-log:
    covers: [CMPS-LO8, CMPS-LO12]
  four-more-reports:
    covers: [CMPS-LO8]
  checking-halfway:
    covers: [CMPS-LO8, CMPS-LO12]
  the-smallest-example-that-still-goes-wrong:
    covers: [CMPS-LO8]
  fixing-the-symptom-or-the-cause:
    covers: [CMPS-LO10]
  what-you-did-has-names:
    covers: [CMPS-LO12]
---

# Debugging: from a report to the line that caused it

A star vanishes from a list. A rocket misses the moment to drop its
first stage. Both programs run to the end without an error message.

We’ll use the missing star to try a way of **debugging**. We’ll make
a guess about the cause, choose a test that could prove us wrong and
use the result to decide what to change. Then you can pick a report
to investigate.

If Python stops with a message, [Reading an error message](tutorial:reading-an-error-message)
can help you find where the program stopped.

## A star goes missing

**Report.** The list should show five stars, numbered 1 to 5.
Sirius belongs at the top but is missing.

```python exec
id: a-star-goes-missing-1
stars = ["Sirius", "Canopus", "Rigil Kentaurus", "Arcturus", "Vega"]

for number in range(1, len(stars)):
    print(number, stars[number])
```

```predict
type: choice

Which line will the program print first?

- 1 Sirius
  - The first label is 1. Which position does Python use for Sirius?
- 1 Canopus
  - The loop counts from 1, and the list counts from 0.
- 0 Sirius
  - `range` starts at 0 when we leave out the starting number. Here we supplied one.
```

The first line reads `1 Canopus`. The label looks right, but the
name belongs on the second line. One possibility is that the loop
skips the first position in the list.

If the loop visits position 0, we’ll need another explanation.
The next cell shows the positions in order. It uses `stars` from
the first cell.

```python exec
id: a-star-goes-missing-2
for number in range(1, len(stars)):
    print("number is", number)
```

We get 1, 2, 3 and 4. Python uses 0 for the first position, or
*index*, so `stars[0]` never gets a turn. The same number has been
doing two jobs.

We can start the index at 0 and add 1 only when we print the label.
A useful check is to look at both ends of the new list. We want
`1 Sirius` at the top and `5 Vega` at the bottom.

```python exec
id: a-star-goes-missing-3
for index in range(len(stars)):
    print(index + 1, stars[index])
```

A short record of the investigation is a *log*. Here’s one we
could keep alongside the code.

- **Guess.** The loop skips the first position.
- **Test.** Print each index and look for 0.
- **What happened.** The indices ran from 1 to 4. Starting at 0 and
  adding 1 to the label gave us all five stars in order.

## Keeping a log

**Report.** The high-score table puts 9 ahead of 30.

The four scores are stored as text, just as `input()` would return
them. Before changing the program, how could we check whether the
quotation marks make a difference?

You can use the three comment lines in the cell for your log. Python
ignores everything after `#` on those lines.

```python exec
id: keeping-a-log-1
# Guess:
# Test:
# What happened:

typed = ["9", "30", "12", "7"]

best = max(typed)
print("Best score:", best)
```

Once you have a test, try a repair. **Compare with a solution**
lets you check the value of `best`. A match tells us about these
four scores. Which other scores would put your explanation to the test?

```hint
Compare `print(max(["9", "30"]))` with `print(max([9, 30]))`.
Which comparison does the high-score table use?
```

```inputs
best
```

```solution
typed = ["9", "30", "12", "7"]

scores = [int(score) for score in typed]
best = max(scores)
print("Best score:", best)
---
`max` compares strings one character at a time from the left.
The first difference decides the order. The digit `9` comes after
`3`, so `"9"` comes after `"30"`. We can use `int` to turn each
score into a whole number before comparing the scores.

- **Guess.** Comparing the scores as text changes which score wins.
- **Test.** Compare `max(["9", "30"])` with `max([9, 30])`.
- **What happened.** The first comparison gave `"9"` and the second
  gave `30`. Converting the scores before calling `max` also gave
  `30` for the full list.
```

## Four more reports

You might start with a picture that changes unexpectedly, a fossil
that escapes a comparison, a launch clock or a star that appears
in the code but never on screen.

### A dimmed copy

**Report.** Dimming a rocket for the night level of a game also
dims the original rocket in the day level.

The list represents one row of pixels in the rocket image, or
*sprite*. Brightness runs from 0 (black) to 255 (white).

```python exec
id: a-dimmed-copy-1
# Guess:
# Test:
# What happened:

rocket = [0, 120, 255, 120, 0]

dimmed = rocket
for i in range(len(dimmed)):
    dimmed[i] = dimmed[i] // 2

print("rocket:", rocket)
print("dimmed:", dimmed)
```

```predict
type: choice

Which values will appear after `rocket:`?

- [0, 120, 255, 120, 0]
  - The loop writes to `dimmed`. Could both names refer to the same list?
- [0, 60, 127, 60, 0]
  - `dimmed = rocket` does not make a new list.
```

```hint
Just after `dimmed = rocket`, try `print(dimmed is rocket)`.
`is` tells us whether two names refer to the very same object.
Would comparing the values with `==` answer the same question?
```

```inputs
rocket
dimmed
```

```solution
rocket = [0, 120, 255, 120, 0]

dimmed = rocket[:]
for i in range(len(dimmed)):
    dimmed[i] = dimmed[i] // 2

print("rocket:", rocket)
print("dimmed:", dimmed)
---
`dimmed = rocket` gives one list two names. Changing a pixel through
either name changes the same list. With `dimmed = rocket[:]` we get
a new list. Just before the loop the two lists have equal values,
but `dimmed is rocket` gives `False`.

After the loop the original centre pixel stays at 255. The copy has
127 because `// 2` rounds the quotient down. For a grid of rows,
we’ll need to think about which lists we copy, as in
[Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids).
```

### The heaviest fossil

**Report.** A museum display gives 2.1 tonnes as the greatest mass
in a collection that includes a fossil weighing 8.4 tonnes.

These masses are invented. If we put the heaviest fossil first,
should the answer change? You can try both orders in the same cell.

```python exec
id: the-heaviest-fossil-1
# Guess:
# Test:
# What happened:

def heaviest(masses):
    best = masses[0]
    for mass in masses:
        if mass > best:
            best = mass
        return best

print(heaviest([2.1, 8.4, 6.5, 1.2]))
```

```hint
Try `print(mass)` just inside the loop, before the `if`. Which
masses does the function actually compare before returning?
```

```inputs
heaviest([2.1, 8.4, 6.5, 1.2])
heaviest([8.4, 2.1])    # the heaviest comes first
heaviest([5.0])         # only one fossil
```

```solution
def heaviest(masses):
    best = masses[0]
    for mass in masses:
        if mass > best:
            best = mass
    return best

print(heaviest([2.1, 8.4, 6.5, 1.2]))
---
The original `return best` ends the function on the first pass
through the loop. Moving that line back one level lets the loop
compare every mass before the function returns.

Putting 8.4 first hides the fault. The same two masses in the
opposite order expose it. Both versions assume the list contains
at least one fossil.
```

### Stage separation

**Report.** In a launch simulation, the first stage should separate
2.5 minutes after launch. The clock advances by a tenth of a minute
at a time. After 50 updates the rocket still has both stages.

```python exec
id: stage-separation-1
# Guess:
# Test:
# What happened:

time = 0.0          # minutes since launch
separated = False

for step in range(50):
    time = time + 0.1
    if time == 2.5:
        separated = True
        print("First stage away at", time, "minutes")

print("Separated:", separated)
```

```predict
type: choice

Will the program print a line beginning with "First stage away"?

- Yes, once
  - On paper 25 tenths make 2.5. How close does the clock get?
- No
  - Look at the stored time just after the 25th addition.
```

```hint
Try `print(step + 1, time)` immediately after the addition, inside
the loop. Compare updates 24, 25 and 26 with the time in the test.
```

```inputs
separated
```

```solution
time = 0.0          # minutes since launch
separated = False

for step in range(50):
    time = time + 0.1
    if round(time, 1) == 2.5:
        separated = True
        print("First stage away at", time, "minutes")

print("Separated:", separated)
---
After 25 additions the clock reads `2.500000000000001`. Python’s
binary floating-point numbers can represent 2.5 exactly. They can
only approximate 0.1, and each addition can introduce rounding.
Here the clock goes straight past the value required by `==`.

Our simulation works in tenths of a minute, so we compare the time
rounded to one decimal place with 2.5. The message still prints
`2.500000000000001` because `round` leaves `time` unchanged.

Another option for this fixed timetable is `if step == 24`. The loop
counts from 0. How many times would the message appear if we used
`time >= 2.5` instead, with no other changes?
```

### A star that was added

**Report.** The same loop sometimes prints four stars and sometimes
stops with a `NameError`. Neither run prints Deneb.

Let’s compare two starting conditions. This first cell
creates the original list. Let’s run it before trying the new list.

```python exec
id: a-star-that-was-added-1
bright = ["Sirius", "Canopus", "Arcturus", "Vega"]
```

Now run the next cell. The new list includes Deneb.

```python exec
id: a-star-that-was-added-2
# Guess:
# Test:
# What happened:

bright_stars = ["Sirius", "Canopus", "Arcturus", "Vega", "Deneb"]

for star in bright:
    print(star)
```

For the second test, reload the page and run **only** the cell
containing Deneb. Reloading keeps your saved code but starts a fresh
Python session. Which name does Python ask about?

```hint
Compare the name immediately before `=` with the name after `in`.
Which one did the first cell supply?
```

```inputs
bright_stars
```

```solution
bright_stars = ["Sirius", "Canopus", "Arcturus", "Vega", "Deneb"]

for star in bright_stars:
    print(star)
---
The first cell defined `bright`, so the original loop printed the
four entries in that older list. In a fresh session the second cell
defines only `bright_stars`. Looking up `bright` raises a `NameError`.

Changing the loop to use `bright_stars` prints all five names in
either session. Both versions create the same five-item list, so
comparing `bright_stars` alone misses the bug. Check the printed
names too.
```

The ⋯ menu beside Run offers **Run this cell and all above**.
That option restarts Python and runs the earlier cells too. Here
the earlier cell brings `bright` back, hiding the missing name.

## Checking halfway

**Report.** A table puts the travel time for sunlight to reach Earth
at about half a second. We’d expect about eight minutes.

The program reads a name and a distance in millions of kilometres,
converts the distance to kilometres, calculates the travel time in
seconds and finally converts seconds to minutes.

We can check the result halfway through. What distance in kilometres
should we have after the first two stages for `Earth 149.6`?

```python exec
id: checking-halfway-1
# Guess:
# Test:
# What happened:

def read_distance(line):
    name, millions = line.split()
    return name, float(millions)

def to_km(millions):
    return millions * 1000

def light_seconds(km):
    return km / 299792          # light travels 299,792 km each second

def to_minutes(seconds):
    return seconds / 60

name, millions = read_distance("Earth 149.6")
print(name, to_minutes(light_seconds(to_km(millions))))
```

The program prints about 0.0083 minutes. To see the distance
the program actually uses, you can add `print(to_km(millions))`
just before the final `print` and run the cell again.

The next cell tests the conversion on its own. We supply the number
directly, bypassing `read_distance`.

```python exec
id: checking-halfway-2
print(to_km(149.6))
```

We wanted 149,600,000 km. Even with the correct input, `to_km`
gives only 149,600 km. We’ve found a fault in the conversion.
We can also check what the first stage supplied.

```python exec
id: checking-halfway-3
print(read_distance("Earth 149.6"))
```

The pair `('Earth', 149.6)` agrees with the original line.
The next cell gives us a place to repair `to_km`. Once the distance
is right, check the travel time too. We haven’t tested the last two
stages yet.

```python exec
id: checking-halfway-4
def to_km(millions):
    return millions * 1000

print(name, to_minutes(light_seconds(to_km(millions))))
```

```inputs
to_km(149.6)
to_minutes(light_seconds(to_km(227.9)))    # Mars
```

```solution
def to_km(millions):
    return millions * 1000000

print(name, to_minutes(light_seconds(to_km(millions))))
---
Multiplying by 1,000,000 gives 149,600,000 km. Dividing by the
speed of light used here gives about 499 seconds, or 8.3 minutes.
For the Mars example, 227.9 million km gives about 12.7 minutes.
These are estimates for the distances we supplied.
```

Checking halfway is a way of narrowing the search called *bisection*.
Suppose one stage introduces an error and the error stays visible
from then on. If we know what the middle result should be, a wrong
value points us to the first half and a correct one to the second.
Four such checks can narrow 16 stages down to one.

## The smallest example that still goes wrong

**Report.** The most common word in a spacecraft’s log appears to
have no letters.

The invented log is one string. Python joins the three pieces inside
the brackets. There are two spaces after each full stop, including
the last one. `repr` shows the quotes around a string, so we can
see an empty string as `''`.

```python exec
id: the-smallest-example-that-still-goes-wrong-1
log = ("day one.  the ship left the moon.  the crew slept.  "
       "day two.  the engine made a noise.  the captain fixed it.  "
       "day three.  the crew saw mars.  the ship turned.  ")

def count_words(text):
    counts = {}
    for word in text.split(" "):
        counts[word] = counts.get(word, 0) + 1
    return counts

def most_common(counts):
    best_word = None
    best_count = 0
    for word in counts:
        if counts[word] > best_count:
            best_word = word
            best_count = counts[word]
    return best_word

print(repr(most_common(count_words(log))))
```

There are two jobs here. One function counts words and the other
chooses a winner. We can check the counts before deciding whether
the winner makes sense.

How short can we make the text and still get an entry for `''`
between two words? Keep a letter on each side of the gap. The
empty string needn’t win for us to see the problem.

```python exec
id: the-smallest-example-that-still-goes-wrong-2
# Guess:
# Test:
# What happened:

print(count_words("day one.  the ship left the moon."))
```

```hint
Try removing words from either end. Look for an empty key in
the dictionary after each change. Which spaces can we remove
without losing the empty key?
```

```hint
after: 8 runs
title: A gap between two letters
1. Keep the two spaces after `one.` and a word on either side.
2. Try `"a  b"` with two spaces, then `"a b"` with one.
3. Compare `print("a  b".split(" "))` with `print("a  b".split())`.
   Which list would you want to count?
```

```python exec
id: the-smallest-example-that-still-goes-wrong-3
def count_words(text):
    counts = {}
    for word in text.split(" "):
        counts[word] = counts.get(word, 0) + 1
    return counts

print(repr(most_common(count_words(log))))
```

Can you change `count_words` so an empty log gives an empty dictionary
and the original log counts only words?

```inputs
count_words("a  b")     # two spaces between a and b
most_common(count_words(log))
count_words("")       # no text at all
```

```solution
def count_words(text):
    counts = {}
    for word in text.split():
        counts[word] = counts.get(word, 0) + 1
    return counts

print(repr(most_common(count_words(log))))
---
`split(" ")` treats each space as a separate dividing point.
Two adjacent spaces leave an empty string between them. Each of the
nine pairs of spaces leaves an empty string in the gap. There’s
one more after the very last space. Ten beats the seven occurrences of `the`.

With no argument, `split()` groups consecutive spaces, tabs or
line breaks and skips empty strings. Now `the` wins. Punctuation
still belongs to the word beside it.
```

A *minimal reproduction* is a small example stripped of everything
we can remove while keeping the behaviour we want to explain.
`"a  b"` shows the gap between words. An empty input also produces
an empty key in the original function, but for a different reason.
Which example would help you explain the report?

## Fixing the symptom or the cause

**Report.** Each turn of a dungeon game should pick one of five rooms
with equal chances. Some games stop with an `IndexError`. Others
finish all five turns.

```python exec
id: fixing-the-symptom-or-the-cause-1
import random

rooms = ["hall", "armoury", "library", "crypt", "treasury"]

def random_room():
    index = random.randint(0, len(rooms))
    return rooms[index]

for turn in range(5):
    print(random_room())
```

A successful run could be a matter of luck. As in
[Random numbers: pseudo-random numbers and seeds](tutorial:leaving-it-to-chance),
we can use a seed to repeat a sequence. Even if the first cell
stopped, Python has already defined `random_room`.

Can you find a seed that brings the error back on the same turn?

```python exec
id: fixing-the-symptom-or-the-cause-2
# Guess:
# Test:
# What happened:

random.seed(1)
for turn in range(5):
    print(random_room())
```

```hint
Change the 1 to 2, then 3, and so on. Run the cell after each change. When
it crashes, run it again with the same seed. Does it crash again?
```

<details class="dl-answer"><summary>one seed that crashes</summary>

With the original function, seed 4 picks the armoury, library and
hall, then fails on turn four. Seeds 5 and 7 also expose the bug.

</details>

The *symptom* is the game stopping. The *cause* is a mismatch
between the possible draws and the indices of the list.
`random.randint(0, len(rooms))` includes both ends. Six numbers
can come up, from 0 to 5, but only 0 to 4 are valid indices.

Suppose we send a draw of 5 to room 0 instead. The game can now
finish. Will every room still have the same chance?

```python exec
id: fixing-the-symptom-or-the-cause-3
def random_room():
    index = random.randint(0, len(rooms))
    if index == len(rooms):
        index = 0
    return rooms[index]

counts = {}
for turn in range(6000):
    room = random_room()
    counts[room] = counts.get(room, 0) + 1
print(counts)
```

```predict
type: choice

Roughly how many of the 6,000 draws will send us to the hall?

- About 1,200, the same as each other room
  - Dividing 6,000 by five assumes every room is equally likely. Which draws lead to the hall?
- About 2,000
  - The hall gets its own turns and the turns that would have crashed.
```

Both 0 and 5 lead to the hall. Its chance is 2 in 6, twice the
chance of each other room. Over 6,000 turns we’d expect about
2,000 visits to the hall and 1,000 to each other room. A fair draw
would give about 1,200 visits per room.

The next cell brings back the original fault. Before running the
6,000 turns, how could you give each room exactly one possible
draw?

```python exec
id: fixing-the-symptom-or-the-cause-4
def random_room():
    index = random.randint(0, len(rooms))
    return rooms[index]

counts = {}
for turn in range(6000):
    room = random_room()
    counts[room] = counts.get(room, 0) + 1
print(counts)
```

```inputs
len(counts)          # how many different rooms came up
counts["hall"] > 1500
```

```solution
def random_room():
    index = random.randint(0, len(rooms) - 1)
    return rooms[index]

counts = {}
for turn in range(6000):
    room = random_room()
    counts[room] = counts.get(room, 0) + 1
print(counts)
---
`random.randint(0, len(rooms) - 1)` gives five equally likely
indices, 0 to 4. Each leads to a different room. Another option
is to return `random.choice(rooms)` directly.

The comparison checks whether all five rooms appeared and whether
the hall came up more than 1,500 times. The expected answers are
`5` and `False`. The counts vary. The reason to trust the repair
is the one-to-one match between draws and rooms.
```

If you go back to the seed cell now, Python uses the most recent
definition of `random_room`. To reproduce the original failure,
run the first dungeon cell again before trying seed 4.

The course uses *pragmatic problem-solving* for a workaround such
as redirecting 5 to the hall, and *semantic analysis* for examining
what the code means. Here we traced every possible draw to a room.

## What you did has names

These examples give us a way to describe the work behind a repair.

- **Initiative.** Try a different order for the fossils even when
  the first test passes.
- **A methodical approach.** Keep a log so the next test can build
  on the last result.
- **Logical reasoning.** Supplying the distance directly shows that
  the conversion can fail even when the input is correct.
- **Persistence.** Check the chances of visiting each room after the
  game stops crashing.
- **Lateral thinking.** Set aside the question of which word wins
  and look at the gap between two letters.

## Looking back

Which of your tests would you keep to catch the same fault if it
came back?

You can open the challenge in the Notebook. The program finds the largest
diameter in a list of four rocky planets. Can you change one character
so the program finishes but gives the wrong answer?

You could write a report giving the expected and actual results
without revealing your change. Then swap puzzles with someone or
design a second list that would hide the bug.

```python challenge
# A program that works. Change one character to plant a bug,
# then write the report somebody would send you.
widths = [4879, 12104, 12756, 6792]    # the rocky planets, in km (NASA)

widest = widths[0]
for width in widths:
    if width > widest:
        widest = width

print("The widest rocky planet is", widest, "km across.")
```

## Where to read more

[Finding bugs in bigger programs](tutorial:when-it-goes-wrong) has more
bugs of these kinds, and tracebacks through several functions.

Evans, J. (2022). *The Pocket Guide to Debugging*. Wizard Zines. A short,
drawn guide to the habits on this page, including keeping notes and
making the smallest example.

Zeller, A. (2009). *Why Programs Fail: A Guide to Systematic Debugging*
(2nd ed.). Morgan Kaufmann. It covers bisection and the smallest example
in full.

McConnell, S. (2004). *Code Complete* (2nd ed.). Microsoft Press. Chapter
23 is about debugging, and about finding the cause, not only the symptom.
