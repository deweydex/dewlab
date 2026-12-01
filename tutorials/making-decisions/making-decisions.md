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

Until now, the programs we have written have largely followed a
sequence of operations, from the first line to the last. How could a
program decide whether to accept a password, display a warning or move
a character across the screen? Each of these actions might depend on
a condition, which in Python we can often express as a comparison
whose result is either `True` or `False`.

What do you expect from the two comparisons in the next cell?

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

Both comparisons give `True`. In
[Variables, data types and text](tutorial:storing-and-computing),
we saw that characters have numerical representations, and Python
uses those Unicode code points when comparing individual characters.
Since the code point for Z is 90 and the code point for a is 97,
the uppercase letter comes first.

We will explore how to use the results of comparisons to determine
which operations a program performs and, in the problems for our
chosen world, which values become associated with a name.

## Comparisons: true or false?

Python provides six *comparison operators*, each expressing a
different relationship between two values. When we compare ordinary
numbers or strings in the ways shown below, the result is a Boolean,
rather than another number or string.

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

The difference between `=` and `==` is especially important because
we will frequently want to compare two values in one part of a
program, then assign a value to a name in another.
[The equals sign: a closer look](tutorial:equals-three-ways)
explores the relationship between those operations and the meaning
of equality in mathematics.

Before we begin using comparisons to make decisions, we have an
opportunity to investigate a few cases in which the operands differ
in their types or representations. The *comments*{.term} beside
each line provide space for our predictions.

```python exec
id: your-turn-1
print(10 > 10)        # I think:
print(10 >= 10)       # I think:
print("abc" == "abc") # I think:
print("abc" == "ABC") # I think:
print(1 == 1.0)       # I think:
print(0 == False)     # I think:
```

The last comparison reveals an interesting relationship between
Booleans and numbers: in Python, `False` compares equal to 0 and
`True` compares equal to 1. Booleans take their name from George
Boole, whose nineteenth-century work helped establish a mathematical
way of representing logical relationships.

## If statements: choosing a path

Suppose we want a *program*{.term} to tell us whether we need an
umbrella before leaving home. We might always want the program
to display a final message, but only mention the umbrella on a
rainy day. An *if statement* allows us to describe an operation
that takes place only when a particular condition is true.

```python exec
id: if-statements-choosing-a-path-1
weather = "sun"

if weather == "rain":
    print("Take an umbrella.")

print("On to the next day.")
```

The line beginning with `if` consists of the keyword, the condition
`weather == "rain"`, and a colon. The indentation of the next line
identifies the *body* of the statement, which Python executes only
when the comparison gives `True`. Because the final `print()`
lies outside that body, we expect the final message in either kind
of weather.

How would the output change if the value associated with `weather`
were `"rain"` rather than `"sun"`? We can also investigate the role
of indentation by indenting the final `print()` and looking for a
value of `weather` that distinguishes the two versions.

In Python, indentation is part of the structure of the program,
not simply a way of making the code look tidy. We will use four
spaces for each level of indentation, and the editor can insert
those spaces when we press Tab.

## If-else: two paths

In the umbrella example, we had one conditional operation and
a message to display afterwards. Sometimes, however, we need to
choose between two different operations, depending on whether a
condition is true or false. An *if-else* statement expresses that
choice.

Suppose a score of at least 50 counts as a pass and a lower score
counts as a fail. Which of the two branches in the following
program will a score of exactly 50 follow?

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

The result is `pass`, because the comparison `>=` includes
equality. The `else` branch does not need another comparison:
by the time Python reaches that branch, the first condition
must be false. Our two branches therefore account for every
possible score in the example.

### Your turn

<div class="dl-world" data-world="secret-messages">

Imagine a puzzle in which the writer shifts the letters at
positions 0, 3, 6 and every third position thereafter, while
preserving the rest of the message. Before developing the cipher
itself, we need a way to decide whether any given position should
be shifted.

In the next cell, `index` is already associated with a value,
and we would like the final line to display one of two results:

- `"shift"` for positions divisible by three.
- `"keep"` for all other positions.

We can develop the decision between those lines, using the
starting index of 6 as our first example. Which further positions
would help us establish that the rule works? We might also
consider how the condition would change if the puzzle began
shifting letters at position 1 rather than position 0.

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

A checkerboard stripe consists of alternating dark and light
columns, so we could describe the shade of a column using a
property of its position: whether its index is even or odd.

In the cell below, we have a column number `x` and a line that
displays `shade`. Between those lines, our goal is to associate
`shade` with `"dark"` for even columns and `"light"` for odd ones.
The initial value of 6 should therefore give `dark`. Which
column would offer a useful second test, and how might we adapt
the condition if each stripe were two pixels wide?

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

An `if` and `else` give us two alternative branches, but a
decision may involve several possibilities that depend on
different comparisons. The keyword `elif`, short for "else if",
allows us to introduce another condition that Python evaluates
only if the preceding conditions have been false.

The next program uses this structure to classify a temperature
into one of four categories, from hot to cold.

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

Python considers the conditions in the order in which they appear,
executing the body associated with the first true condition and
skipping the remaining branches. That order is particularly
important here, because several of the comparisons might be
true for the same temperature. What would happen if we put
`temperature >= 5` first?

<details class="dl-answer"><summary>What happens</summary>

A temperature of 20 would receive the description `"cool"`,
since 20 satisfies the first condition and Python would never
reach the comparison for warm temperatures. By considering the
highest threshold first, we can distinguish the temperature
ranges even though the comparisons themselves overlap.

</details>

This example also gives us a reason to choose our test values
carefully. If we only tested temperatures well within each range,
we might miss a problem with the conditions at their boundaries.
Could we find a set of temperatures that would distinguish the
original program from a version in which every `>=` had been
replaced with `>`?

### Your turn

<div class="dl-world" data-world="secret-messages">

When we transform a message, the operations we want to perform
on letters may differ from those we want to perform on spaces,
digits or punctuation. Python offers methods such as
`character.isupper()` and `character.islower()` for investigating
the case of a string, which can help us classify an individual
character.

Our goal in the following cell is to associate `kind` with one
of four values:

- `"capital"` for an uppercase letter.
- `"small"` for a lowercase letter.
- `"space"` for a space.
- `"other"` for anything else.

We would expect the supplied character, `"e"`, to give the result
`small`. As we develop the comparisons, what other characters
would help us investigate the remaining branches?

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

Imagine moving a cursor horizontally across a picture that is
64 pixels wide, with its columns numbered from 0 to 63. We can
describe the cursor's location relative to the image by considering
three possible ranges for its horizontal coordinate:

| Position of `x` | Value of `where` |
|---|---|
| Below 0 | `"left"` |
| 0 to 63 | `"on the picture"` |
| 64 or more | `"right"` |

Our next problem is to express those ranges with an
`if`/`elif`/`else` chain. The supplied coordinate of 70 should
give `right`, but we will also want to investigate the positions
at which the description changes.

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

The decisions we have made so far have generally involved one
comparison at a time. Some decisions, however, depend on several
pieces of information, and *Boolean operators* allow us to express
relationships between their results. In Python, we can use
`and`, `or` and `not` to construct such conditions.

Imagine a programme open to people aged 18 through 65. To be
eligible, a person must meet both the lower and the upper age
requirements, so we can combine the comparisons using `and`.

```python exec
id: boolean-operators-combining-conditions-1
age = 30
print(age >= 18 and age <= 65)
```

A different relationship applies when we want to know whether a
day falls on the weekend: either Saturday or Sunday would satisfy
the condition. For that decision, we can use `or`, which gives
`True` if at least one of two Boolean operands is true.

```python exec
id: boolean-operators-combining-conditions-2
day = "Sat"
print(day == "Sat" or day == "Sun")
```

Returning to our umbrella example, suppose we already know
whether the weather is rainy and want to leave the umbrella
at home when the answer is no. The operator `not` reverses
the Boolean value of the condition.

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

We can explore the meanings of these operators by choosing
different values for `age`, `day` and `raining`. An interesting
experiment would be to replace `and` with `or` in the age
example and find an age that the two versions classify differently.

Just as arithmetic operators have rules of precedence, so do
Boolean operators: Python groups `not` before `and`, and
`and` before `or`. We can use parentheses to express a
different grouping or simply to make the intended relationship
more apparent to a reader.

### Your turn

<div class="dl-world" data-world="secret-messages">

Suppose we have messages written in unknown languages and would
like to compare the proportions of different letters. As a first
step towards investigating the prevalence of vowels, we need
a condition that identifies whether a single character is a
vowel.

For this investigation, the input will be one of the uppercase
English letters A to Z. Our goal is for `is_vowel` to be
`True` for A, E, I, O and U, and `False` for all the other
letters. How might we combine the comparisons needed to express
that rule, and which letters could we use to test the result?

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

A drawing program needs to establish whether a point lies within
a picture before trying to colour the corresponding pixel.
For a picture that is 64 pixels wide and 48 pixels tall, we need
to consider the ranges of both coordinates, remembering that
each begins at zero.

Our goal is for `on_picture` to indicate whether the supplied
point lies within the image. Which comparisons need to be true
at the same time? The four corners and the positions immediately
outside them provide useful examples for investigating the
boundaries of our condition.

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

In our earlier temperature example, we encountered categories
whose underlying comparisons overlapped. Mathematics offers
an interesting variation on that problem, because a number can
belong to several families at once, with each family contained
within another.

| Family | Symbol | Numbers in this family | Examples |
|---|---|---|---|
| natural numbers | N | whole numbers from 0 upwards | 0, 1, 7 |
| integers | Z | whole numbers, positive, negative or zero | -3, 0, 7 |
| rational numbers | Q | numbers expressible as a ratio of integers, with a nonzero denominator | 1/2, -3.5, 7 |
| real numbers | R | every number on the number line | π, 1/2, 7 |

We might picture these families as a set of Russian dolls,
since every natural number is an integer, every integer
is rational and every rational number is real. There are
different conventions about whether zero belongs to the natural
numbers; in our examples we will include zero.

Our next program investigates membership of these families
for ordinary Python integers and finite floats. Although the
real numbers include irrational numbers such as π, a finite
binary floating-point approximation to π is itself rational.
The classification therefore concerns the value Python actually
represents, rather than the mathematical number that we might
be approximating.

What classifications would you expect for -3.5?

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

Rather than displaying a separate Boolean for each family,
could we develop a program that identifies the smallest family
to which the number belongs and explains the relationship
with the larger families?

We might begin by investigating values such as 7, -3, 0.5,
0 and 3.14159 using the previous cell. Once we have an idea
of the decisions that the program needs to make, the next cell
offers space to describe a plan in *pseudocode*{.term} and
translate that plan into Python. We would like a result such
as "7 is a natural number (and therefore also an integer,
rational, and real)."

As we develop the program, we can consider how the order of
the comparisons affects which family we report. Which examples
would help us distinguish our intended classifier from one
that always chooses the largest family?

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

The temperature and number-family examples both involve conditions
that can be true at the same time. In such cases, the order
of the comparisons can affect the decision a program makes.
Can you imagine a different kind of problem in which changing
that order would have no effect on the selected category?

<details class="dl-answer"><summary>one good answer</summary>

When the conditions describe mutually exclusive possibilities,
as in `day == "Sat"`, `day == "Sun"` and `day == "Mon"`,
only one condition can be true for any given day. Changing
their order therefore leaves the selected category unchanged.
By contrast, a temperature of 20 satisfies both
`temperature >= 5` and `temperature >= 15`, so Python's choice
of branch depends on which condition appears first.

</details>

<div class="dl-world" data-world="secret-messages">

We could now return to the Caesar shift from the variables
tutorial and develop a version that moves uppercase English
letters three places through the alphabet while preserving
every other character. The inputs Q, Z, a space and a question
mark give us examples of the different circumstances our
program needs to handle.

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

We previously explored a brightness transformation that wrapped
around when the calculated value exceeded 255. What if we wanted
to add 64 to a brightness while keeping the result at or below
255, so that the brightest pixels remain bright? A related
problem is subtracting 100 while ensuring that the result never
falls below zero.

The values 100, 200 and 250 provide examples for the first
transformation, and 30, 100 and 250 for the second.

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

We have now explored two of the basic ways in which we can
organise operations in a program: sequence, where operations
follow one another, and *selection*, where a decision determines
which operations take place. We will meet the third, repetition,
in [Repeating steps with loops](tutorial:repeating-yourself).
Before that, [Reading an error message](tutorial:reading-an-error-message)
will help us investigate the situations in which our programs
do not behave as we intended.

## Where to read more

Khan Academy. *If Statements.*
<https://www.khanacademy.org/computing/intro-to-python-fundamentals/x5279a44ae0ab15d6:designing-algorithms-with-conditionals/x5279a44ae0ab15d6:boolean-conditions/v/if-statements>.
A video exploring conditional statements through further examples.

Khan Academy. *Evaluating Compound Boolean Expressions.*
<https://www.khanacademy.org/computing/intro-to-python-fundamentals/x5279a44ae0ab15d6:designing-algorithms-with-conditionals/x5279a44ae0ab15d6:compound-boolean-conditions/v/evaluating-compound-boolean-expressions>.
A closer look at how combinations of `and`, `or` and `not`
are evaluated.

Stand-up Maths (2016). *Leap Years: we can do better.*
<https://www.youtube.com/watch?v=qkt_wmRKYNQ>. Matt Parker's
twelve-minute video explores the Gregorian calendar's rule
for leap years and considers possible alternatives. The rule
involves several related conditions, making an interesting
example of an `if`/`elif`/`else` chain.
