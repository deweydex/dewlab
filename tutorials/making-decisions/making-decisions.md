---
title: "Making decisions with if, elif and else"
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  comparisons-true-or-false:
    covers: [PDP-LO6]
  if-statements-choosing-a-path:
    covers: [PDP-LO6]
  if-else-two-paths:
    covers: [PDP-LO6]
  elif-multiple-paths:
    covers: [PDP-LO6]
  boolean-operators-combining-conditions:
    covers: [PDP-LO6]
    touches: [MIT-2.4]
  classifying-numbers-a-mathematical-application:
    covers: [MIT-1.1]
---

# Making decisions with if, elif and else

How might a *program*{.term} decide whether to accept a password, display a
warning or move a character across the screen? Each decision begins with a
condition that can be evaluated. In Python, comparisons give us `True` or
`False`. What do you expect from the two comparisons in the next cell?

```python exec
id: which-comes-first-1
print("A" < "B")
print("Z" < "a")
```

```predict
What will the last line print?

- True
  - Every character has a number, and capitals come first.
- False
  - `Z` is the last letter of the alphabet, so nothing comes after it.
```

Both comparisons give `True`. Python compares individual characters by
their Unicode code points. `Z` is 90 and `a` is 97, so the uppercase English
letters come before the lowercase English letters.

We'll explore how comparisons allow a program to choose between different
actions. In the activities for your chosen world, we'll develop conditions
that determine the value of a variable.

## Comparisons: true or false?

Python has six *comparison operators* for comparing values. When we
compare two numbers or strings, the result is a Boolean: `True` or `False`.
The next cell shows the six operators in use.

```python exec
id: comparisons-true-or-false-1
print(5 > 3)        # greater than
print(5 < 3)        # less than
print(5 >= 5)       # greater than or equal to
print(5 <= 4)       # less than or equal to
print(5 == 5)       # equal to: two equals signs
print(5 != 3)       # not equal to
```

| Operator | Meaning |
|---|---|
| `>` | greater than |
| `<` | less than |
| `>=` | greater than or equal to |
| `<=` | less than or equal to |
| `==` | equal to |
| `!=` | not equal to |

The distinction between `=` and `==` is particularly useful. A single
equals sign assigns a value to a name; two equals signs compare values.
Both operations occur frequently, often within the same program.
[The equals sign: a closer look](tutorial:equals-three-ways) has an
experiment that shows the difference.

The next cell contains six comparisons. What result do you expect from
each one? There is space beside each line for a prediction in a
*comment*{.term}. Running the cell afterwards lets us compare our predictions
with Python's results.

```python exec
id: your-turn-1
print(10 > 10)        # I think:
print(10 >= 10)       # I think:
print("abc" == "abc") # I think:
print("abc" == "ABC") # I think:
print(1 == 1.0)       # I think:
print(0 == False)     # I think:
```

The last comparison reveals a connection between numbers and Booleans.
In Python, `False` compares equal to `0`, and `True` compares equal to `1`.
The term Boolean comes from George Boole, whose work in the nineteenth
century helped establish a mathematical way of representing logic.

## If statements: choosing a path

An *if statement* allows us to make part of a program conditional. Suppose
we want to carry an umbrella only on a rainy day. The next cell expresses
that decision in Python.

```python exec
id: if-statements-choosing-a-path-1
weather = "sun"

if weather == "rain":
    print("Take an umbrella.")

print("On to the next day.")
```

The line beginning with `if` has three parts: the keyword `if`, the
condition `weather == "rain"`, and a colon. The indented line beneath it
forms the *body* of the statement. Python runs that body only when the
condition evaluates to `True`. The final `print()` is outside the body,
so it runs in either kind of weather.

With `weather` set to `"sun"`, we expect only the final message. How does
the output change if we use `"rain"` in the cell above instead?
What if the final `print()` were also indented? Could we find a value of
`weather` that distinguishes the two versions of the program?

Python uses indentation to know which lines belong inside the if
statement, so in Python indentation is required. We use four spaces for
each level. The editor adds them for you when you press Tab.

## If-else: two paths

Sometimes both outcomes of a comparison call for an action. An *if-else*
statement gives us two alternative paths through a program. In the next
example, a score of 50 or more is a `"pass"`; a lower score is a `"fail"`.
Which path will a score of exactly 50 follow?

```python exec
id: if-else-two-paths-1
score = 50

if score >= 50:
    result = "pass"
else:
    result = "fail"

print(result)
```

```predict
Which result will the score of 50 produce?

- pass
  - `>=` is true when the two sides are equal, too.
- fail
  - 50 is not more than 50.
```

The result is `pass`: the comparison `>=` includes equality, so a score of
50 meets the condition. The `else` branch covers all remaining scores.
Every score follows exactly one of these two paths.

### Your turn

<div class="dl-world" data-world="secret-messages">

A puzzle-setter hides a message by shifting every third letter, the ones
at positions 0, 3, 6 and so on, and leaving the rest. Could we express that rule as a decision in Python?

In the cell below, `index` is already given. Our goal is to assign `action`
between the first and last lines:

- `"shift"` for positions 0, 3, 6 and every third position after that.
- `"keep"` for all other positions.

The starting value of 6 gives us an initial test: the expected output is
`shift`. What other positions would be useful to test? Would the same
rule work if the puzzle-setter started shifting at position 1 instead?

```python exec
id: your-turn-2-every-third--secret-messages
index = 6

print(action)
```

```inputs
action
```

```hint
A position is one of those when its remainder after dividing by 3 is 0.
Which operator gives the remainder?
```

```solution
index = 6
if index % 3 == 0:
    action = "shift"
else:
    action = "keep"
print(action)
---
`index % 3 == 0` is true for 0, 3, 6 and every third position after them.
Try `index = 7` too.
```

</div>

<div class="dl-world" data-world="pixel-art">

A checkerboard stripe alternates between dark and light columns. How can
we describe that pattern using a condition?

The cell below already contains the column number `x` and a line to display
`shade`. Between them, we need a decision that associates `shade` with
`"dark"` for even columns and `"light"` for odd columns. With `x = 6`,
the expected output is `dark`. Which column would give us a useful second test?
Could we adapt our rule to produce stripes that are two pixels wide?

```python exec
id: your-turn-2--pixel-art
x = 6

print(shade)
```

```inputs
shade
```

```hint
A number is even when its remainder after dividing by 2 is 0. Which
operator gives the remainder?
```

```solution
x = 6
if x % 2 == 0:
    shade = "dark"
else:
    shade = "light"
print(shade)
---
`x % 2 == 0` is the test for "even" that programs use again and again. Try `x = 7` too.
```

</div>

## Elif: multiple paths

Sometimes there are more than two cases. The keyword `elif`, short for
"else if", introduces another condition and its corresponding branch.
Our next example classifies a temperature into one of four categories,
from hot to cold.

```python exec
id: elif-multiple-paths-1
temperature = 20

if temperature >= 25:
    description = "hot"
elif temperature >= 15:
    description = "warm"
elif temperature >= 5:
    description = "cool"
else:
    description = "cold"

print(description)
```

Python evaluates the conditions from top to bottom. Once a condition is
true, its body runs and the remaining branches are skipped.

Consider the order of the comparisons in the cell above. If
`temperature >= 5` came first, which description would a temperature of
20 receive? Which comparisons would Python actually reach?

<details class="dl-answer"><summary>What happens</summary>

The description would be `"cool"`, because 20 meets that first condition.
For these overlapping comparisons with `>=`, checking the highest threshold
first allows each temperature range to have its own branch.

</details>

The cell above is also an opportunity to practise testing. What happens at
the boundaries of each range (5, 15 and 25), just below them and just above
them? Comparing those results with our intended descriptions can reveal
mistakes that ordinary values might miss.

Suppose another programmer replaces each `>=` with `>`. Which of your
tests would reveal the difference between the two programs?

### Your turn

<div class="dl-world" data-world="secret-messages">

When a cipher processes a message, it may need to distinguish letters from
spaces, punctuation and digits. Python gives us two useful string methods:
`character.isupper()` and `character.islower()` test for uppercase and
lowercase respectively.

Could we classify a single character using four possible values for `kind`?

- `"capital"` for an uppercase letter.
- `"small"` for a lowercase letter.
- `"space"` for a space.
- `"other"` for anything else.

The decision belongs between the assignment and the `print()` in the next
cell. The initial character `"e"` should give `small`. What examples would
help us check all four categories?

```python exec
id: your-turn-3--secret-messages
character = "e"

print(kind)
```

```inputs
kind
```

```hint
There are four paths: `if`, two `elif`s, and `else`. Which case can the
`else` catch?
```

```solution
character = "e"
if character.isupper():
    kind = "capital"
elif character.islower():
    kind = "small"
elif character == " ":
    kind = "space"
else:
    kind = "other"
print(kind)
---
A question mark, a digit and a full stop all land in `else`. Those are the
characters a Caesar shift leaves alone.
```

</div>

<div class="dl-world" data-world="pixel-art">

Imagine moving a cursor across a picture that is 64 pixels wide. Its
columns are numbered 0 to 63, so a position can fall into three regions:

| Position of `x` | Value of `where` |
|---|---|
| Below 0 | `"left"` |
| 0 to 63 | `"on the picture"` |
| 64 or more | `"right"` |

How could we express these regions with `if`, `elif` and `else`? The next
cell has the starting position and the output line ready. For `x = 70`,
we expect `right`.

```python exec
id: your-turn-3--pixel-art
x = 70

print(where)
```

```inputs
where
```

```hint
The three paths correspond to `if`, `elif` and `else`. The values `-1`,
`0`, `63` and `64` allow us to investigate the boundaries.
```

```solution
x = 70
if x < 0:
    where = "left"
elif x < 64:
    where = "on the picture"
else:
    where = "right"
print(where)
---
Python evaluates the `elif` condition only after `x < 0` evaluates to
`False`. At that point we already know that `x` is at least 0.
```

</div>

## Boolean operators: combining conditions

Sometimes one comparison is not enough. A *Boolean operator* combines
`True` and `False` values, or reverses one. Python has three: `and`,
`or` and `not`.

When combining Boolean conditions, `and` gives `True` only if *both*
conditions are true. Suppose a programme is open to people aged 18 to 65
inclusive. Eligibility requires both age comparisons to be true:

```python exec
id: boolean-operators-combining-conditions-1
age = 30
print(age >= 18 and age <= 65)
```

`or` is `True` when *at least one* side is `True`. A weekend day is a
Saturday or a Sunday:

```python exec
id: boolean-operators-combining-conditions-2
day = "Sat"
print(day == "Sat" or day == "Sun")
```

`not` turns `True` into `False`, and `False` into `True`:

```python exec
id: boolean-operators-combining-conditions-3
raining = False
if not raining:
    print("leave the umbrella at home")
```

| Operator | True when… |
|---|---|
| `a and b` | `a` and `b` are both true |
| `a or b` | at least one of `a` and `b` is true |
| `not a` | `a` is false |

We can experiment with the three cells above. Would changing `age` to 70,
`day` to `"Mon"`, or `raining` to `True` change the output in each case?
What would happen if we replaced `and` with `or` in the age example?
Can you find a case that exposes the difference?

When one line uses more than one of these, Python does them in a fixed
order: `not` first, then `and`, then `or`. Parentheses let us express a different grouping or make the intended
grouping easier for a reader to recognise.

### Your turn

<div class="dl-world" data-world="secret-messages">

Suppose we have several messages written in unknown languages. Letter
frequencies might help us compare them. As a first step towards measuring
the proportion of vowels in a message, we need a way to recognise one
vowel at a time.

For this experiment, our alphabet is the uppercase English letters A to Z.
Can we assign `is_vowel` in the next cell so that it is `True` for A, E, I,
O or U and `False` for the other letters? A useful first test is `"O"`,
which should give `True`. Which other letters would help establish whether
our rule works?

```python exec
id: your-turn-4--secret-messages
character = "O"

print(is_vowel)
```

```inputs
is_vowel
```

```hint
Five comparisons, joined by `or`. A comparison already gives `True` or
`False`, so you can give its result a name without an `if`.
```

```solution
title: with what you've met so far
character = "O"
is_vowel = (character == "A" or character == "E" or character == "I"
            or character == "O" or character == "U")
print(is_vowel)
---
Brackets let a long condition run onto a second line.
```

```solution
title: a shorter way you'll meet later
character = "O"
is_vowel = character in "AEIOU"
print(is_vowel)
---
`in` asks whether one piece of text appears inside another.
[Lists and looping over them](tutorial:lists-and-sequences) uses it on lists too.
```

</div>

<div class="dl-world" data-world="pixel-art">

A drawing program needs to know whether a point belongs to the image
before it tries to colour that pixel. For a picture 64 pixels wide and 48
pixels tall, both coordinates begin at zero.

In the cell below, our goal is to calculate a Boolean called `on_picture`.
Which conditions on `x` and `y` need to hold at the same time? The supplied
point should give `False`. We could use the four corners of the image,
and points just outside those corners, to investigate whether our rule
works at the edges.

```python exec
id: your-turn-4--pixel-art
x = 10
y = 50

print(on_picture)
```

```inputs
on_picture
```

```hint
Four things must all be true: `x` is 0 or more, `x` is less than 64, and
the same two for `y` and 48. Which operator needs everything to be true?
```

```solution
title: with what you've met so far
x = 10
y = 50
on_picture = x >= 0 and x < 64 and y >= 0 and y < 48
print(on_picture)
---
`y` is 50, outside the permitted range of 0 through 47, so `on_picture`
is `False`.
```

```solution
title: a shorter way you'll meet later
x = 10
y = 50
on_picture = 0 <= x < 64 and 0 <= y < 48
print(on_picture)
---
Python lets comparisons chain, the way they do in maths: `0 <= x < 64`
means both at once.
```

</div>

## Classifying numbers: a mathematical application

Mathematics gives us another classification problem. Here we'll explore
four families of numbers that fit inside one another.

| Family | Symbol | Numbers in this family | Examples |
|---|---|---|---|
| natural numbers | N | whole numbers from 0 upwards | 0, 1, 7 |
| integers | Z | whole numbers, positive, negative or zero | -3, 0, 7 |
| rational numbers | Q | numbers we can write as one integer divided by another | 1/2, -3.5, 7 |
| real numbers | R | every number on the number line | π, 1/2, 7 |

The families form nested sets: every natural number is an integer,
every integer is rational and every rational number is real. We can
picture them as a set of Russian dolls, one inside the next.

(Some books start the natural numbers at 1. On this page, and in the
code below, 0 counts as a natural number.)

The following program classifies ordinary finite Python integers and floats.
Both types represent rational and real numbers in these examples: even a
floating-point approximation to an irrational number such as π is rational
when represented as a finite binary fraction. What classifications do you
expect for -3.5?

```python exec
id: classifying-numbers-a-mathematical-application-1
# Which number families does a value belong to?
value = -3.5

is_real = True                           # everything we can store is real (approximately)
is_rational = True                       # for our purposes, all Python numbers are rational
is_integer = (value == int(value))       # is it a whole number?
is_natural = is_integer and (value >= 0) # is it a non-negative whole number?

print("Value: " + str(value))
print("Natural (N): " + str(is_natural))
print("Integer (Z): " + str(is_integer))
print("Rational (Q): " + str(is_rational))
print("Real (R): " + str(is_real))
```

### Your turn

Could we design a version that reports the smallest family a number
belongs to, rather than printing four separate results?

1. The cell above lets us investigate `7`, `-3`, `0.5`, `0` and `3.14159`.
   Which family is the most specific for each value?
2. In the cell below, we can plan the decision process as *pseudocode*{.term},
   using comments to describe the steps in ordinary language.
3. The plan can become a program using `if`, `elif` and `else`, with a
   single summary such as "7 is a natural number (and therefore also an
   integer, rational, and real)."

How does the order of our conditions affect the classification? Which
examples would distinguish a correct classifier from one that always
reports the largest family?

**Pseudocode first, then the code:**

```python exec
id: your-turn-6
# Pseudocode:
#
#
#

# Your number classifier
value = 7
```

## Looking back

The order of the conditions determined which category the program
selected for 20. Under what circumstances could we rearrange the
conditions without changing the selected category? Could you invent
an example?

<details class="dl-answer"><summary>one good answer</summary>

For these comparisons, the order makes no difference when at most one
condition can be true. The conditions `day == "Sat"`, `day == "Sun"` and
`day == "Mon"` describe three distinct possibilities. A different example,
`temperature >= 5` and `temperature >= 15`, describes overlapping ranges:
a temperature of 20 satisfies both. In that case the order determines
which branch Python selects.

</details>

<div class="dl-world" data-world="secret-messages">

Can we design a Caesar shift that moves uppercase English letters three
places along the alphabet while preserving all other characters?
The inputs `"Q"`, `"Z"`, `" "` and `"?"` let us explore several different
paths through the program.

```python challenge
# Move a capital letter three places along. Leave anything else alone.
character = "Q"
shift = 3
position = ord(character) - ord("A")
moved = (position + shift) % 26
print(chr(moved + ord("A")))
```

</div>

<div class="dl-world" data-world="pixel-art">

Could we add 64 to a pixel's brightness while keeping the result at or
below 255? The values `100`, `200` and `250` offer three cases to explore.
A related problem is subtracting 100 while keeping the result at or
above zero. How would the program behave for `30`, `100` and `250`?

```python challenge
# Make a pixel 64 brighter. Never go above 255.
brightness = 200
brighter = brightness + 64
print(brighter)

# Then make a pixel 100 darker. Never go below 0.
darker = brightness - 100
print(darker)
```

</div>

Sequence, one line after another, and *selection*, choosing a path, are
two of the three building blocks of every program. The third, repetition,
is in [Repeating steps with loops](tutorial:repeating-yourself). First,
[Reading an error message](tutorial:reading-an-error-message) shows what to
do when Python stops with an error.

## Where to read more

Khan Academy. *If Statements.*
<https://www.khanacademy.org/computing/intro-to-python-fundamentals/x5279a44ae0ab15d6:designing-algorithms-with-conditionals/x5279a44ae0ab15d6:boolean-conditions/v/if-statements>.
This video explains the same idea, a program choosing between paths,
with its own examples.

Khan Academy. *Evaluating Compound Boolean Expressions.*
<https://www.khanacademy.org/computing/intro-to-python-fundamentals/x5279a44ae0ab15d6:designing-algorithms-with-conditionals/x5279a44ae0ab15d6:compound-boolean-conditions/v/evaluating-compound-boolean-expressions>.
This video follows `and`, `or` and `not` step by step, with examples
of how compound conditions are evaluated.

Stand-up Maths (2016). *Leap Years: we can do better.*
<https://www.youtube.com/watch?v=qkt_wmRKYNQ>. The Gregorian calendar distinguishes years divisible by 4, 100 and 400.
An `if`/`elif`/`else` chain can express the rule. Matt Parker explores its
origins and possible alternatives in this twelve-minute video.
