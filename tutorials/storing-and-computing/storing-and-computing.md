---
title: "Variables, data types and text"
year: "2026-2027"
version: 2026.12.16.1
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

Giving a value a name allows us to use that value in several different
calculations, and to describe what those calculations mean. In the
example below, the name `message` refers to a piece of text. What do
you expect the final line to display?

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

The result is `HELLO!!!`. When Python evaluates the expression
`message + "!!!"`, the name gives access to the text associated with
`message`, and the addition operator joins that text to the three
exclamation marks.

In [Algorithms, pseudocode and your first Python](tutorial:first-steps),
we displayed the results of calculations directly. Now that we can
give those results names, we can begin to build larger calculations,
using information that we have obtained or calculated earlier. We'll
also explore the different kinds of information our programs might
need to represent, including text and its individual characters.

Which values might we want to keep track of? In **Secret messages**
we’ll work with letters and their positions in the alphabet. In
**Pixel art** we’ll work with pixels and their brightness. We can
switch between the two in **Choose a world**.

## Variables: giving names to things

We call a name that refers to a value a *variable*. Python uses the
`=` sign to associate a name with a value, which is quite different
from the relationship the same symbol describes in mathematics.
We can investigate that distinction with the next *cell*{.term}.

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

The result is 6. If we were to write $c = c + 1$ in mathematics, we
would be claiming that a number equals itself plus one, but in Python
the two sides of an assignment play different roles:

1. Python evaluates the right-hand expression using the current value
   of `count`, which is 5, and obtains 6.
2. The assignment associates the name `count` with that result.

Any subsequent expression using `count` will therefore use the value
6, until another assignment establishes a different association.

As our programs become larger, names also help us understand what a
calculation represents. A variable named `price`, for example, tells
us something about the purpose of its value, whereas the name `p`
leaves more of that interpretation to the reader. When choosing names,
we have a few conventions and rules to consider:

- A name can begin with a letter or an underscore (`_`).
- Later characters can include letters, digits and underscores.
- Capitalisation matters: `Price` and `price` are different names.

Among Python programmers, the convention for variable names is
*snake_case*, which uses lowercase words joined by underscores, as in
`first_name`.

### Your turn

<div class="dl-world" data-world="secret-messages">

Suppose we want a program to keep track of three pieces of information
about a secret word:

- The word itself.
- The number of letters in the word.
- Whether somebody else is allowed to see the word (`True` or `False`).

You could choose a word of your own and use the cell below to give
each piece of information a name. We would like the output to make
sense to someone reading the results, perhaps with labels such as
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

Suppose we want a program to describe three properties of a picture:

- Its width in pixels.
- Its height in pixels.
- Whether the picture is in colour (`True` or `False`).

With names for these values, we can use the dimensions to calculate the
total number of pixels, while keeping the information about colour
separate. Could the program display both the pixel count and the
colour information, with labels that explain the results?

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

We have already encountered several kinds of value: whole numbers,
numbers with decimal points and pieces of text. The operations that
Python can perform depend on which kind of value we are working with,
and we use the term *data type*, or simply *type*, to describe that
distinction. Here are four types that we will use frequently:

| Type | Kind of value | Examples |
|---|---|---|
| `int` | whole numbers | `42`, `-7`, `0` |
| `float` | approximate real numbers | `3.14`, `-0.5`, `2.0` |
| `str` | text, in quotes | `"hello"`, `'world'` |
| `bool` | true or false | `True`, `False` |

An *integer* (`int`) is a whole number, and the integers extend
indefinitely in both directions from zero: …, −3, −2, −1, 0, 1, 2,
3, … . In mathematics, we use the symbol **Z** for this family of
numbers, from the German *Zahlen*, meaning "numbers".

A *floating-point number* (`float`) represents a real number with
limited precision. One way to write a float in Python is to use a
decimal point, although the way the computer stores the number is
different from its appearance on the screen. As we will explore on
the practice page, many real numbers can only be approximated in
this representation.

A *string* (`str`) represents a sequence of characters, such as a
word, a sentence or a piece of text containing digits. Python
allows us to identify a string using either single or double
quotation marks.

A *Boolean* (`bool`) can have just two values, `True` and `False`,
and will allow our programs to represent the outcomes of decisions
and comparisons. The name comes from George Boole, who developed
an algebra of logic in the nineteenth century.

We can investigate the type of any of these values using the
`type()` *function*{.term}.

```python exec
id: data-types-different-kinds-of-information-1
print(type(42))
print(type(3.14))
print(type("hello"))
print(type(True))
```

Notice that quotation marks can change the kind of value we are
working with, even when the characters between them look like
a number. How would that affect the meaning of the addition sign
in the following two expressions?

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

The second line displays `402`. With numeric operands, `+`
performs addition, but between strings the same operator joins
their contents end to end, an operation we call *concatenation*.
The operator alone does not determine the calculation: the types
of the values on either side matter as well.

The comments in the next cell offer a place to record what we
expect each expression to produce. Comparing those predictions
with Python's results may help us discover what happens when
different types of value appear in the same expression.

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

Although we often work with a string as a complete piece of text,
we can also think of its contents as a sequence of individual
characters. This gives us several ways of exploring or transforming
a string, from finding its length to producing a version in
uppercase or repeating a piece of text.

```python exec
id: text-you-can-take-apart-1
message = "meet at noon"
print(len(message))       # how many characters, spaces included
print(message.upper())    # the same text in capitals
print("ha" * 3)           # a string repeated
```

Could we choose another message and predict how the three lines
of output would change?

Computers need a way to represent the individual characters of
our strings. Python uses the Unicode standard, which associates
characters with numbers called *code points*, and gives us two
functions that allow us to move between these representations:
`ord()` returns the code point of a character, while `chr()`
returns the character associated with a code point.

```python exec
id: text-you-can-take-apart-2
print(ord("A"))
print(ord("B"))
print(chr(67))
```

The code points for the uppercase English letters are consecutive,
from 65 for A, through 66 for B and 67 for C, up to 90 for Z.
Can you use the cell to investigate how the lowercase letters
are represented, and whether their code points follow a similar
pattern?

<div class="dl-world" data-world="secret-messages">

Because those uppercase letters correspond to consecutive numbers,
a calculation involving their code points could allow us to move
from one letter to another. We will use that relationship when
we develop a secret-message program later on this page.

</div>

<div class="dl-world" data-world="pixel-art">

Characters are just one kind of information that we can represent
using numbers. In a grayscale image, for example, we might use
the integers from 0 to 255 to describe brightness, with 0 for
black and 255 for white. Later on this page, we will investigate
the changes that arithmetic operations can make to such a
representation.

</div>

## Type conversion

Sometimes a calculation needs information in a different
representation from the one we have received. If a string contains
digits, for instance, we might want to interpret those digits as
a number, whereas displaying a calculated number alongside some
text might involve the reverse operation. Functions such as
`int()`, `float()`, `str()` and `bool()` allow us to make
conversions when appropriate.

```python exec
id: type-conversion-1
text_value = "42"
number_value = int(text_value)   # text to a whole number
print(number_value + 8)          # now arithmetic works: 50

number_as_text = str(100)        # a number to text
print("The answer is " + number_as_text)
```

These conversions become particularly useful when a
*program*{.term} asks for information from a person, because
Python's `input()` function returns their response as a string,
regardless of whether they type a word or a sequence of digits.

When we run the next cell, `input()` will display a question
and wait for a response. After we type an answer in the box
and press Enter, the program continues, using the value we
provided in the subsequent calculations.

```python exec
id: type-conversion-2
user_name = input("What is your name? ")
print("Hello, " + user_name)

user_age = input("How old are you? ")
print(type(user_age))          # it is a string, even if you typed digits
user_age = int(user_age)       # now it is a whole number
print("Next year you will be", user_age + 1)
```

What happens when somebody types `ten` for their age, rather
than `10`? The conversion raises an error because the characters
of the word do not form an integer representation that
`int()` recognises. Later, we will explore ways of designing
programs that anticipate such possibilities.

## Putting it together: a small program

We can now bring together several of the ideas we have been
exploring: using names to keep track of values, moving between
representations and performing arithmetic. Our next program
will investigate what happens when a calculation takes us
outside a particular range.

<div class="dl-world" data-world="secret-messages">

Imagine arranging the letters of the English alphabet in a circle,
so that we can move forwards from Z to A. Julius Caesar is said
to have sent messages in which every letter was moved three
places along the alphabet, turning A into D and B into E. This
transformation, which we call a *Caesar shift*, can be expressed
as a calculation on the numbers associated with the letters.

</div>

<div class="dl-world" data-world="pixel-art">

Our grayscale representation has 256 possible brightness
values, from 0 through 255. Adding ten to a brightness of 250
would produce a value outside that range, so for this experiment
we will return to zero when we pass 255, just as a 24-hour clock
returns to zero at midnight.

</div>

Before thinking about Python syntax, we can express the
operations we need as *pseudocode*{.term}.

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

The relationship between our plan and its implementation is
particularly important here, because the calculation involves
several different pieces of information that we want to
distinguish.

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

Moving forward three places takes X through Y and Z, then
around to A. The remainder operator, which we met in
[Algorithms, pseudocode and your first Python](tutorial:first-steps),
allows us to express that cycle: by numbering the letters from
0 to 25, we can treat position 26 as the beginning of another
cycle. What would the program display for X if we omitted
`% 26`?

<details class="dl-answer"><summary>What each line does</summary>

- `position = ord(letter) - ord("A")` converts the code point into
  a position in the alphabet. Subtracting 65 from the code point
  for X (88) gives position 23.
- `moved = (position + shift) % 26` adds three to that position
  and finds the remainder after division by 26. The sum is 26,
  so the remainder is zero.
- `new_letter = chr(moved + ord("A"))` converts the position back
  into the corresponding character, A, whose code point is 65.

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
  - The sum is 260. Our scale only goes up to 255. What does `% 256`
    do to the sum?
- 240
  - That is 10 less, not 10 more.
```

Adding ten to 250 gives 260, but the remainder after division by
256 is 4. We met the same idea in
[Algorithms, pseudocode and your first Python](tutorial:first-steps)
when we explored the repeating hours of a clock. Here, instead
of a cycle of 24 values, we have a cycle of 256. What would the
program display if we removed `% 256` from the expression?

With our rule, adding ten to a very light pixel makes it almost black.
If we were trying to brighten a photograph, what might we want to
happen at 255 instead?

<details class="dl-answer"><summary>What each line does</summary>

- `brightness = 250` and `step = 10` give names to the starting
  brightness and the amount we want to add.
- `new_brightness = (brightness + step) % 256` adds the amount and
  keeps the remainder after dividing the sum by 256, giving 4.
- `print(new_brightness)` displays the result of the transformation.

</details>

</div>

### Your turn

<div class="dl-world" data-world="secret-messages">

Suppose we know that moving a letter three places forwards
produced D, and we would like to recover the original letter.
Could we adapt the program so that the same calculation allows
us to move backwards through the alphabet?

1. What value of `shift` would undo the original movement?
2. With the new shift, which letter would we obtain if we
   began at A?

The second question gives us a way to investigate whether
wrapping around the alphabet also works in the opposite direction.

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

Suppose adding 60 to a brightness with wraparound produced 20.
If we wanted to recover the original brightness, could the same
program describe the reverse movement through our range?

1. What value of `step` would undo the original increase?
2. With the new step, what result would we obtain from a
   starting brightness of zero?

The second question helps us investigate what happens when the
calculation takes us below the beginning of the range.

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

So far, we have displayed results on their own or joined strings
together. When a message contains several calculated values, an
*f-string* allows us to write the surrounding text and the
expressions that belong within that text in a single place.

The letter `f` before the opening quotation mark identifies an
f-string, and the curly brackets enclose expressions that Python
evaluates and formats for display.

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

How would the output change if we assigned a different value
to one of the variables in that example?

Sometimes the numerical result of a calculation contains more
digits than we need to communicate. Suppose we want to describe
the proportions of a poster measuring 100 centimetres wide
and 70 centimetres tall. We can calculate the ratio of those
dimensions, then compare two ways of displaying the result.

```python exec
id: putting-values-into-text-2
ratio = 100 / 70
print(f"The poster is {ratio} times as wide as it is tall")
print(f"The poster is {ratio:.2f} times as wide as it is tall")
```

The format specification `:.2f`, written after the name within
the curly brackets, asks Python to display the number with
two decimal places. Changing the specification to one or four
decimal places changes the text we see, without modifying the
value associated with `ratio`.

### Your turn

<div class="dl-world" data-world="secret-messages">

In a message containing 47 letters, twelve of the letters are E.
We would like to express that information as a percentage, with
an f-string that displays the result to one decimal place,
such as `E is 25.5% of the letters`.

Calculations like this can give us a clue when examining a
secret message. Since E is particularly common in English text,
we might investigate whether the most frequent letter in a
Caesar-shifted message corresponds to E, though a short message
may have quite different letter frequencies.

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

We have the dimensions of a photograph in pixels and would
like to report both the number of pixels and its size in
megapixels, where one megapixel means a million pixels. Could
we express those calculations in an f-string, in the same
format as `800 × 600 is 480000 pixels, 0.48 megapixels`?

The cell below contains dimensions of 640 by 480 pixels, so
the numbers in our output will differ from that example.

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

In the first part of this page, we saw that Python interprets
`"40" + "2"` as concatenation, whereas `"40" + 2` raises an
error. A person reading the second expression might infer
what the writer intended. Why might a programming language
require us to make the conversion explicit?

<div class="dl-world" data-world="secret-messages">

We have developed a calculation for moving an individual
letter through the alphabet, so could we now transform a
whole word such as CAT? Looking at the code below, which
operations would we need to repeat for each letter, and how
might we express that repetition if the message contained a
hundred letters?

```python challenge
# Move each letter of CAT three places along the alphabet.
word = "CAT"
shift = 3
print(chr((ord(word[0]) - ord("A") + shift) % 26 + ord("A")))
```

The expression `word[0]` retrieves the first character, using
the convention of numbering positions from zero that we will
explore in [Lists and looping over them](tutorial:lists-and-sequences).
In [Repeating steps with loops](tutorial:repeating-yourself),
we will develop ways of applying a calculation like this one
to a whole collection of values.

</div>

<div class="dl-world" data-world="pixel-art">

We have developed a calculation for transforming a single
pixel's brightness, so could we apply that calculation to a
row containing the values 200, 90 and 250? Which operations
would remain the same for each pixel, and how could we express
the transformation if the row contained a thousand pixels?

```python challenge
# Make each pixel of the row 60 steps brighter, going back round after 255.
row = [200, 90, 250]
step = 60
print((row[0] + step) % 256)
```

The expression `row[0]` retrieves the first pixel, using the
convention of numbering positions from zero that we will
explore in [Lists and looping over them](tutorial:lists-and-sequences).
In [Repeating steps with loops](tutorial:repeating-yourself),
we will develop ways of applying a calculation like this one
to a whole collection of values.

</div>

## Where to read more

Computerphile (2014). *Floating Point Numbers.*
<https://www.youtube.com/watch?v=PZRI1IfStY0>. This video explores
why floating-point representations approximate certain numbers,
and the consequences for our calculations.

Python Software Foundation. *The Python Tutorial — An Informal Introduction
to Python.* <https://docs.python.org/3/tutorial/introduction.html>.
The official reference describes the rules Python follows when
working with numbers and text.

<div class="dl-world" data-world="secret-messages">

Singh, S. (1999). *The Code Book.* Fourth Estate. The book explores the
history of secret codes, from Caesar's shift to the machines used during
the Second World War, and the ways people have approached the problem of
decoding messages.

</div>

<div class="dl-world" data-world="pixel-art">

Technology Connections. *The Weird World in RGB.*
<https://www.youtube.com/watch?v=uYbdx4I7STg>. A twenty-minute video
exploring how screens produce colours by combining red, green and
blue light, and how we can describe those colours using numbers.

</div>

CrashCourse (2017). *Representing Numbers and Letters with Binary: Crash
Course Computer Science #4.*
<https://www.youtube.com/watch?v=1GSjbWt0c9M>. An eleven-minute introduction
to the ways computers represent numbers and characters using binary.
