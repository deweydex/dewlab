---
title: "Variables, data types and text"
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  variables-giving-names-to-things:
    covers: [PDP-LO4, PDP-LO11]
  data-types-different-kinds-of-information:
    covers: [PDP-LO4]
  type-conversion:
    covers: [PDP-LO4]
  putting-it-together-a-small-program:
    covers: [PDP-LO7]
  putting-values-into-text:
    covers: [PDP-LO4]
---

# Variables, data types and text

Giving a value a name lets us refer to it again in later expressions.
In the next cell, `message` refers to a piece of text. What do you expect
the last line to display?

```python exec
id: a-name-for-a-message-1
message = "HELLO"
shout = message + "!!!"
print(shout)
```

```predict
What will the last line print?

- HELLO!!!
  - `message` holds HELLO, and `+` puts the three marks on the end.
- message!!!
  - This is what you would see if Python used the name itself, rather
    than what the name holds.
- An error
  - A name and a piece of text are different things. Can `+` join them?
```

The last line displays `HELLO!!!`. The name `message` gives Python access
to the value associated with that name. The `+` operator then joins the
two strings end to end.

In [Algorithms, pseudocode and your first Python](tutorial:first-steps),
we displayed calculations directly. Now we'll explore how naming values
allows us to build on earlier calculations. Along the way, we'll meet
different kinds of values and discover how Python represents and
manipulates text, down to its individual characters.

The "Choose a world" box under the title lets you choose the setting for
the tasks and the small program near the end. The explanations are the
same in both worlds.

## Variables: giving names to things

A *variable* is a name that refers to a value. In Python, the `=` sign
expresses an assignment: "associate this name with this value". In
mathematics, the same symbol expresses equality. The next *cell*{.term}
gives us an opportunity to investigate that difference.

```python exec
id: variables-giving-names-to-things-1
count = 5
count = count + 1
print(count)
```

```predict
type: number

What value will the final line display?
```

The result is 6. Unlike the equation $c = c + 1$ in maths, the assignment
`count = count + 1` describes an action in Python:

1. Python evaluates the right-hand side using the current value of `count` (5), giving 6.
2. The name `count` is associated with the new value, 6.

References to `count` now use the associated value. A later assignment
can associate the name with a different value.

Meaningful names help us understand a program long after we have written
it. A name like `price`, for example, tells a reader far more about the
value than `p`. Python also has some rules about which names are valid:

- A name can begin with a letter or an underscore (`_`).
- Later characters can include letters, digits and underscores.
- Capital letters matter: `Price` and `price` are two different variables.

Python programmers write names in *snake_case*: lowercase words joined by
underscores, like `first_name`.

### Your turn

<div class="dl-world" data-world="secret-messages">

What information might we keep about a secret word? In the cell below,
we can represent three pieces of information:

- A secret word of your own.
- The number of letters in that word.
- Whether you would let anybody see it (`True` or `False`).

The goal is to display each value alongside a descriptive label, such as
`letters: 5`.

```python exec
id: your-turn-1--secret-messages
# Your variables here

```

```solution
secret_word = "OTTER"
letters = 5
anyone_can_see = False
print("secret word:", secret_word)
print("letters:", letters)
print("anyone can see it:", anyone_can_see)
---
Your examples may contain different values. Descriptive names help a
reader understand the code, while the labels communicate the meaning
of the values to somebody viewing the output.
```

</div>

<div class="dl-world" data-world="pixel-art">

Suppose we want to describe a picture using three variables:

- Its width in pixels.
- Its height in pixels.
- Whether it is in colour (`True` or `False`).

Can we use those values in the cell below to display the total number of
pixels and whether the image is in colour? A label such as `in colour: True`
makes the output easier to understand.

```python exec
id: your-turn-1--pixel-art
# Your variables here

```

```solution
width = 64
height = 48
in_colour = True
print("pixels:", width * height)
print("in colour:", in_colour)
---
Your examples may contain different values. Descriptive names help a
reader understand the code, while the labels communicate the meaning
of the values to somebody viewing the output.
```

</div>

## Data types: different kinds of information

A *data type*, or type for short, describes a kind of value and the
operations available for that kind of value. Python has several built-in
types. We'll begin with four:

| Type | Kind of value | Examples |
|---|---|---|
| `int` | whole numbers | `42`, `-7`, `0` |
| `float` | numbers with a decimal point | `3.14`, `-0.5`, `2.0` |
| `str` | text, in quotes | `"hello"`, `'world'` |
| `bool` | true or false | `True`, `False` |

An *integer* (`int`) is a whole number. Integers continue in both directions
from zero: …, −3, −2, −1, 0, 1, 2, 3, … Python's integers match the
integers in maths, which mathematicians call **Z**, from the German word
*Zahlen*, meaning "numbers".

A *floating-point number* (`float`) represents a real number with limited
precision. A decimal point is one way to write a float in Python. Although
floats let us work with a wide range of real numbers (**R** in maths), many
of those numbers have to be approximated. The practice page for this tutorial shows
why.

A *string* (`str`) is a piece of text, written between quotes. Single
quotes and double quotes both work.

A *Boolean* (`bool`) is a value that is either `True` or `False`. Booleans
are named after George Boole, who created an algebra of logic in the
1840s.

The `type()` *function*{.term} tells us what type a value is.

```python exec
id: data-types-different-kinds-of-information-1
print(type(42))
print(type(3.14))
print(type("hello"))
print(type(True))
```

The quotation marks in `"42"` tell Python to interpret the two digits as
text rather than a number. What do you expect the second line of this
cell to display?

```python exec
id: where-i-might-get-stuck-1
print(40 + 2)
print("40" + "2")
```

```predict
What will the second line print?

- 42
  - This treats "40" and "2" as the numbers they look like.
- 402
  - `+` with two pieces of text joins them, whatever the characters are.
- An error
  - You cannot add text, can you?
```

The second line displays `402`. The meaning of `+` depends on the types
of the values on either side. Between two numbers, the operator performs
addition; between strings, `+` *concatenates* the text, joining the pieces
end to end.

The next cell has space beside each expression for a prediction in a
*comment*{.term}. What output do you expect from each line? Once you've
recorded your predictions, running the cell lets you compare them with
Python's results.

```python exec
id: your-turn-2
print(type(7))              # I think:
print(type(7.0))            # I think:
print(type("7"))            # I think:
print(type(7 + 0.5))        # I think:
print("3" * 4)              # I think:
print(3 * 4)                # I think:
```

## Text you can take apart

A string is an ordered sequence of characters. Python can calculate its
length, create a version with different capitalisation or repeat the
sequence.

```python exec
id: text-you-can-take-apart-1
message = "meet at noon"
print(len(message))       # how many characters, spaces included
print(message.upper())    # the same text in capitals
print("ha" * 3)           # a string repeated
```

How does the output of each line change when we use a different message
in the cell above?

Python associates characters with numbers from the Unicode standard.
The function `ord()` gives us the number (or code point) of a character;
`chr()` takes a code point and returns its character. The next cell shows
how we can move between the two representations.

```python exec
id: text-you-can-take-apart-2
print(ord("A"))
print(ord("B"))
print(chr(67))
```

The code point for `"A"` is 65, for `"B"` is 66, and so on up to `"Z"`
at 90. The uppercase English letters have consecutive code points. What
number does Python associate with lowercase `"a"`? How does that compare
with the code point for `"A"`?

<div class="dl-world" data-world="secret-messages">

So, to move a letter along the alphabet, we can add to its number. Later on
this page, a small program does this.

</div>

<div class="dl-world" data-world="pixel-art">

Numbers can represent characters, and they can represent a pixel's
brightness. In our eight-bit grayscale convention, 0 represents black
and 255 represents white. We can perform arithmetic on either kind of
number. Later on this page, a small program explores the effect of
adding to a pixel's brightness.

</div>

## Type conversion

Sometimes we need to represent a value using a different type. The functions
`int()`, `float()`, `str()` and `bool()` let us do that when the conversion
is possible. The next cell shows several examples.

```python exec
id: type-conversion-1
text_value = "42"
number_value = int(text_value)   # text to a whole number
print(number_value + 8)          # now arithmetic works: 50

number_as_text = str(100)        # a number to text
print("The answer is " + number_as_text)
```

Type conversion is particularly useful when a *program*{.term} asks for
information from its user. The `input()` function returns the response as
a string, even if the response consists entirely of digits.

When the next cell runs, `input()` displays a question and waits for a
response. Typing an answer into the box and pressing Enter allows the
rest of the program to continue.

```python exec
id: type-conversion-2
user_name = input("What is your name? ")
print("Hello, " + user_name)

user_age = input("How old are you? ")
print(type(user_age))          # it is a string, even if you typed digits
user_age = int(user_age)       # now it is a whole number
print("Next year you will be", user_age + 1)
```

What happens if you type `ten` for your age? Python stops with an error,
because `int()` cannot read `ten` as a number.

## Putting it together: a small program

Our next program brings variables, types and arithmetic together. We will
calculate a new value from a starting value and use `%` to keep the result
within a particular range.

<div class="dl-world" data-world="secret-messages">

The program moves a letter along the alphabet, and goes back round to A
after Z. This is the main step in one of the oldest secret codes. Julius
Caesar is said to have written to his generals with every letter moved three
places along: A became D, B became E. We call this transformation a
*Caesar shift*.

</div>

<div class="dl-world" data-world="pixel-art">

Our pixel's brightness is represented by a whole number from 0 to 255,
giving 256 possible values. What happens when we add to the maximum?
For this experiment, we will use `%` to wrap the result around to 0 after
255, just as a 24-hour clock returns to 0 after 23.

</div>

Here is the plan, as *pseudocode*{.term}:

<div class="dl-world" data-world="secret-messages">

```
STORE the letter, and how far to move it
TURN the letter into a number, counting A as 0
ADD the shift, and go back round after Z with % 26
TURN the number back into a letter
DISPLAY it
```

</div>

<div class="dl-world" data-world="pixel-art">

```
STORE the brightness of a pixel, and how much to add
ADD the amount to the brightness
GO BACK ROUND after 255 with % 256
DISPLAY the new brightness
```

</div>

We can express the same calculation in Python.

<div class="dl-world" data-world="secret-messages">

What will X become?

```python exec
id: now-the-implementation-1--secret-messages
letter = "X"
shift = 3
position = ord(letter) - ord("A")      # A is 0, B is 1, ... X is 23
moved = (position + shift) % 26        # go back round after Z
new_letter = chr(moved + ord("A"))
print(new_letter)
```

```predict
What will X become?

- A
  - X moves on to Y, Z, and then round to A.
- [
  - This is what `chr()` gives for the number after Z, without going back
    round.
- U
  - That is three places back, not three places on.
```

X moves on to Y, then Z, then round to A. The `% 26` is the remainder
from [Algorithms, pseudocode and your first Python](tutorial:first-steps), the
one that sends a clock back to 0 after 23. There are 26 letters, so position
26 is position 0 again. Can you delete `% 26` from the cell? What does X
become then?

<details class="dl-answer"><summary>What each line does</summary>

- `position = ord(letter) - ord("A")` turns the letter into its place in
  the alphabet. `ord("X")` is 88 and `ord("A")` is 65, so X is at position
  23.
- `moved = (position + shift) % 26` adds the shift, which makes 26, and
  keeps the remainder after dividing by 26, which is 0.
- `new_letter = chr(moved + ord("A"))` turns position 0 back into a
  character: `chr(65)`, which is A.

</details>

</div>

<div class="dl-world" data-world="pixel-art">

What will the new brightness be?

```python exec
id: now-the-implementation-1--pixel-art
brightness = 250                         # 0 is black, 255 is the brightest
step = 10
new_brightness = (brightness + step) % 256   # go back round after 255
print(new_brightness)
```

```predict
What will the new brightness be?

- 4
  - 250 plus 10 is 260, which is past 255. Going back round to 0 leaves 4.
- 260
  - This is the sum, without going back round. No pixel has a brightness of
    260.
- 240
  - That is 10 less, not 10 more.
```

250 plus 10 is 260. The `% 256` is the remainder from [Algorithms,
pseudocode and your first Python](tutorial:first-steps), the one that sends
a clock back to 0 after 23. There are 256 brightness steps, so step 256 is
step 0 again, and 260 is step 4. Can you delete `% 256` from the cell? What
does the brightness become then?

<details class="dl-answer"><summary>What each line does</summary>

- `brightness = 250` and `step = 10` store the pixel's brightness, and how
  much to add to it.
- `new_brightness = (brightness + step) % 256` adds the step, which makes
  260, and keeps the remainder after dividing by 256, which is 4.
- `print(new_brightness)` shows the result.

</details>

</div>

### Your turn

<div class="dl-world" data-world="secret-messages">

Moving a letter three places along the alphabet produced D. Which letter
was the starting point?
The cell below gives us a way to investigate the reverse of a Caesar shift.

1. What change to `shift` would make the program move backwards from D?
2. With that change still in place, what happens when `letter` is `"A"`?

Which letter, moved three places forwards, becomes A?

```python exec
id: your-turn-4--secret-messages
letter = "D"
shift = 3
position = ord(letter) - ord("A")
moved = (position + shift) % 26
new_letter = chr(moved + ord("A"))
print(new_letter)
```

```inputs
new_letter
```

```hint
Which `shift` would move a letter three places the other way? When the
position goes below 0, does `% 26` still bring it back into 0 to 25?
```

```solution
letter = "D"
shift = -3
position = ord(letter) - ord("A")
moved = (position + shift) % 26
new_letter = chr(moved + ord("A"))
print(new_letter)
---
D came from A. Decoding is the same program with the shift the other way.
For `"A"`, `-3` takes the position below 0, and `% 26` brings it back round
to X.
```

</div>

<div class="dl-world" data-world="pixel-art">

Adding 60 to a pixel's brightness with wraparound produced 20. What was
the original brightness? The cell below lets us investigate the reverse operation.

1. What change to `step` would undo the increase in brightness?
2. With that change still in place, what happens when `brightness` is `0`?

Which brightness, increased by 60 with wraparound, becomes 0?

```python exec
id: your-turn-4--pixel-art
brightness = 20
step = 60
new_brightness = (brightness + step) % 256
print(new_brightness)
```

```inputs
new_brightness
```

```hint
Which `step` would make a pixel 60 steps darker? When the brightness goes
below 0, does `% 256` still bring it back into 0 to 255?
```

```solution
brightness = 20
step = -60
new_brightness = (brightness + step) % 256
print(new_brightness)
---
The pixel was at 216 before. Making it darker is the same program with the
step the other way. For `20`, `-60` takes the brightness below 0, and
`% 256` brings it back round to 216. With `brightness = 0`, the same step
gives 196.
```

</div>

## Putting values into text

When we build a message from several values, an *f-string* lets us write
the surrounding text and the values together. The letter `f` before the
opening quote identifies an f-string. Inside the string, curly brackets
mark an expression that Python evaluates and formats as text.

<div class="dl-world" data-world="secret-messages">

```python exec
id: putting-values-into-text-1--secret-messages
letter = "X"
new_letter = "A"
shift = 3
print(f"{letter} moved {shift} places is {new_letter}")
```

</div>

<div class="dl-world" data-world="pixel-art">

```python exec
id: putting-values-into-text-1--pixel-art
brightness = 250
new_brightness = 4
step = 10
print(f"{brightness} made {step} steps brighter is {new_brightness}")
```

</div>

What part of the output would change if we assigned a different value to
one of the variables in the cell above?

Some results have more decimal places than anybody wants to read. A poster
100 cm wide and 70 cm tall has a shape we can find by dividing:

```python exec
id: putting-values-into-text-2
ratio = 100 / 70
print(f"The poster is {ratio} times as wide as it is tall")
print(f"The poster is {ratio:.2f} times as wide as it is tall")
```

`:.2f` after the name, inside the curly brackets, means "show this number
with 2 decimal places". What difference would `1` or `4` make in place of `2`? Experimenting with
the cell above changes the displayed precision, while `ratio` keeps its
original floating-point value.

### Your turn

<div class="dl-world" data-world="secret-messages">

A message has 47 letters, and 12 of them are E. The cell holds these as
`letters` and `e_count`. What percentage of the letters are E?
Could an f-string display the percentage to one decimal place, like
`E is 25.5% of the letters`?

Code-breakers count letters like this. In English, E is the most common
letter, so the most common letter in a Caesar-shifted message is probably a
moved E.

```python exec
id: putting-values-into-text-3--secret-messages
letters = 47
e_count = 12

```

```hint
Which two numbers do you divide to find a share? What do you multiply by to
turn the share into a percentage?
```

```solution
letters = 47
e_count = 12
share = e_count / letters * 100
print(f"E is {share:.1f}% of the letters")
---
About a quarter of these letters are E, which is more than in most English
text, where E is about one letter in eight.
```

</div>

<div class="dl-world" data-world="pixel-art">

A photo is 640 pixels wide and 480 tall. The cell holds these as `width` and
`height`. Can you print one line, with an f-string, like
`800 × 600 is 480000 pixels, 0.48 megapixels`? A megapixel is a million
pixels.

```python exec
id: putting-values-into-text-3--pixel-art
width = 640
height = 480

```

```hint
How many pixels does the photo have? What divisor would express that
count in millions?
```

```solution
width = 640
height = 480
pixels = width * height
megapixels = pixels / 1000000
print(f"{width} × {height} is {pixels} pixels, {megapixels:.2f} megapixels")
---
Inside the curly brackets you can also write a small calculation instead of
a name: `{pixels / 1000000:.2f}` divides first, then shows 2 decimal places.
```

</div>

## Looking back

Python joins `"40" + "2"` into `402`, but `"40" + 2` raises an error.
Why might Python require an explicit conversion to text before joining
a number and a string, when a person reading the line could infer the
intended result?

<div class="dl-world" data-world="secret-messages">

Could our Caesar shift transform a whole word, such as `CAT`? Think
about the operations we would need to repeat for each character. How
might the same approach scale to a message of a hundred letters?

```python challenge
# Move each letter of CAT three places along the alphabet.
word = "CAT"
shift = 3
print(chr((ord(word[0]) - ord("A") + shift) % 26 + ord("A")))
```

`word[0]` is the first letter of the word, and
[Lists and looping over them](tutorial:lists-and-sequences) explores why the first position has index 0 rather than 1.
[Repeating steps with loops](tutorial:repeating-yourself) introduces a way
to carry out the repeated calculation.

</div>

<div class="dl-world" data-world="pixel-art">

Could our brightness calculation transform a whole row of pixels with
values `200`, `90` and `250`, increasing each by 60 with wraparound?
Which operations would repeat? How could we apply the same calculation
to a thousand pixels?

```python challenge
# Make each pixel of the row 60 steps brighter, going back round after 255.
row = [200, 90, 250]
step = 60
print((row[0] + step) % 256)
```

`row[0]` is the first pixel of the row, and
[Lists and looping over them](tutorial:lists-and-sequences) explores why the first position has index 0 rather than 1.
[Repeating steps with loops](tutorial:repeating-yourself) introduces a way
to carry out the repeated calculation.

</div>

## Where to read more

Computerphile (2014). *Floating Point Numbers.*
<https://www.youtube.com/watch?v=PZRI1IfStY0>. This video explains why `float`
cannot represent every number exactly, and why that matters.

Python Software Foundation. *The Python Tutorial — An Informal Introduction
to Python.* <https://docs.python.org/3/tutorial/introduction.html>. This is the
official reference for `int`, `float`, `str` and `bool`, with the exact
rules Python follows for each.

<div class="dl-world" data-world="secret-messages">

Singh, S. (1999). *The Code Book.* Fourth Estate. This book tells the history of secret
codes, from Caesar's shift to the machines of the Second World War, and how
each one was broken.

</div>

<div class="dl-world" data-world="pixel-art">

Technology Connections. *The Weird World in RGB.*
<https://www.youtube.com/watch?v=uYbdx4I7STg>. This video shows how a screen
mixes red, green and blue light into every colour. A pixel's colour is three
numbers, one for each of the three. About twenty minutes.

</div>

CrashCourse (2017). *Representing Numbers and Letters with Binary: Crash
Course Computer Science #4.*
<https://www.youtube.com/watch?v=1GSjbWt0c9M>. Every value on this page, a
number or a piece of text, is stored as ones and zeros. This video shows
how. About eleven minutes.
