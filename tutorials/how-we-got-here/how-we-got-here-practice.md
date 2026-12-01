---
title: "How programming languages came to be — Practice"
practice_for: how-we-got-here
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# How programming languages came to be — Practice

We have explored several representations of numbers, messages
and pictures, alongside the development of programming languages.

The problems below give us a way to investigate the relationship
between a representation and the information it represents.
We can also consider the choices people make when expressing
a computation.

## Tools

The following cell defines two functions for converting
between non-negative integers and strings of *binary*{.term}
digits. We can use them to investigate the place-value
calculations in the next few problems.

```python exec
id: tools-1
def to_binary(number):
    if number == 0:
        return "0"
    text = ""
    while number > 0:
        text = str(number % 2) + text
        number = number // 2
    return text

def from_binary(text):
    total = 0
    for digit in text:
        total = total * 2 + int(digit)
    return total

print(to_binary(72), from_binary("01001000"), hex(72))
```

## 1. Binary to base 10

The strings 1101, 10000, 11111 and 10101010 represent
binary integers. What values do they represent in
*base 10*{.term}?

We might calculate a few by hand and use
`from_binary()` to compare the results.

<details class="dl-answer"><summary>answer</summary>

The corresponding values are 13, 16, 31 and 170.

A sequence of five 1s represents one less than
$2^5$, so 11111 gives 31. With eight bits we
can represent 256 unsigned integer values:
zero through 255.

</details>

## 2. Base 10 to binary

We can now work in the other direction.
What binary representations would we give the
integers 6, 12, 100 and 255?

<details class="dl-answer"><summary>answer</summary>

The representations are 110, 1100, 1100100 and
11111111.

The first two illustrate a relationship: multiplying
a positive integer by two appends a zero to its
binary representation. Could we use that relationship
to predict the representations of 24 and 48?

</details>

## 3. Base 10 to hex

What *hexadecimal*{.term} representations correspond
to 15, 16, 255, 256 and 4095? Python's `hex()`
gives us another way to check the conversions.

<details class="dl-answer"><summary>answer</summary>

The results are F, 10, FF, 100 and FFF.

Moving from F to 10 in hexadecimal is like moving
from 9 to 10 in decimal. Two hex digits can represent
eight bits, while three can represent twelve.

</details>

## 4. Hex to binary, straight

Consider the hexadecimal strings FF, A0 and 7E.
Could we find their binary representations without
converting the whole number to decimal first?
We want four bits for every hex digit.

<details class="dl-answer"><summary>answer</summary>

The results are `11111111`, `10100000` and
`01111110`.

Each group of four bits corresponds directly to
one hex digit. For example, 7 corresponds to
0111 and E corresponds to 1110. Joining those
groups gives the fixed-width representation
of 7E.

</details>

## 5. Two bytes

<div class="dl-world" data-world="secret-messages">

Suppose we receive two bytes,
`01001000 01001001`, that represent ASCII
characters. What message do they contain?

<details class="dl-answer"><summary>answer</summary>

The numbers are 72 and 73. In ASCII, those
values correspond to H and I.

</details>

</div>

<div class="dl-world" data-world="pixel-art">

A picture contains two rows of eight pixels
represented by 00011000 and 00100100.
What would the rows look like if we displayed
a lit pixel as # and a dark pixel as .?

<details class="dl-answer"><summary>answer</summary>

The rows are `...##...` and `..#..#..`.
Here we have interpreted the bits as individual
pixels rather than treating the entire byte as
a character code.

</details>

</div>

## 6. Hex in use

<div class="dl-world" data-world="secret-messages">

Our next message consists of the hex bytes
48 45 4C 50. Each represents one ASCII
character. What word do they form?

<details class="dl-answer"><summary>answer</summary>

The numbers 72, 69, 76 and 80 correspond
to H, E, L and P: HELP.

</details>

</div>

<div class="dl-world" data-world="pixel-art">

A web page describes a colour using
`#FF7F50`. Each pair of hex digits gives
one of its red, green and blue components.

What are the corresponding decimal values?

<details class="dl-answer"><summary>answer</summary>

The components are 255, 127 and 80.
The named web colour with those values is
coral.

</details>

</div>

## 7. Reading hex without int

We have a function for reading binary
representations. Our next task is to develop
`read_hex(text)` to read a non-empty string
of uppercase hexadecimal digits without using
`int(text, 16)`.

The string `digits` gives us a representation
of the sixteen possible digits. The method
`digits.index(character)` finds a character's
position in that string.

```python exec
id: reading-hex-without-int-1
def read_hex(text):
    digits = "0123456789ABCDEF"
    return 0
```

```inputs
guess: yes
read_hex("2A")
read_hex("FF")
read_hex("100")
```

```hint
after: 3 runs
The algorithm for `from_binary()` offers a useful starting point. Each
hexadecimal digit requires multiplying the total so far by 16 and
adding the value of the digit.
```

```solution
def read_hex(text):
    digits = "0123456789ABCDEF"
    total = 0
    for character in text:
        total = total * 16 + digits.index(character)
    return total
---
`total * 16 + digit` is how to read a number in any base: move everything
up one place, then add the new digit. Change the 16 and the digits, and
the same function reads base 7.
```

We could use Python's built-in conversion as
an independent check. What changes would make
our function work in a different base?

## 8. Why binary

Computers can represent decimal numbers, text
and pictures using bits. Why might their
physical design use two distinguishable states
rather than ten?

<details class="dl-answer"><summary>answer</summary>

Digital circuits can associate two ranges of
voltage with 0 and 1. Distinguishing two states
reliably is generally simpler than distinguishing
many closely spaced states.

Transistors help us construct such circuits,
although their physical behaviour is more
complicated than a pair of abstract values.

Binary is one choice of representation. We
can still use decimal notation to describe
the values and ask the computer to display them.

</details>

## 9. Why hex

Suppose we are examining a long sequence of
bytes. What would hexadecimal offer us that
writing the individual bits would not?

<details class="dl-answer"><summary>answer</summary>

Two hex digits can represent a byte. That
provides a shorter notation while retaining
the direct correspondence between individual
hex digits and groups of four bits.

Writing FF instead of 11111111 changes the
representation we read, rather than the
underlying value or bits.

</details>

## 10. Lovelace

Ada Lovelace described a computation for a machine
that had not been completed. What did her
description allow people to investigate even
without the machine?

<details class="dl-answer"><summary>answer</summary>

Lovelace's 1843 notes on the Analytical Engine
included a method of calculating a *sequence*{.term}
of Bernoulli numbers.

We can follow the relationships between the
operations and values in that method independently
of the engine's construction. In our own work,
pseudocode offers a similar way to discuss an
algorithm before implementing it.

</details>

## 11. In order

Consider *machine code*{.term}, *assembly language*{.term}
and high-level languages. How did these approaches
develop, and what work did each make easier?

<details class="dl-answer"><summary>answer</summary>

In the 1940s, early electronic computers used
encoded instructions and other machine-specific
ways of organising computation.

Assembly language, developed in the 1940s and
1950s, let people express operations through
symbolic names and use an *assembler*{.term}
to produce the encoded instructions.

*High-level languages*{.term} developed through
the same period and afterwards. They offered
abstractions that allowed programmers to describe
calculations without expressing each individual
machine operation.

These developments overlap, and all three
approaches remain useful today.

</details>

## 12. Compiled or interpreted

Imagine developing a program by investigating
one expression at a time. Later, we want to
distribute the finished program.

What advantages might different implementations
of a language offer in those two situations?

<details class="dl-answer"><summary>answer</summary>

An interactive environment gives us a convenient
way to try individual expressions and investigate
a *bug*{.term}.

A *compiler*{.term} translates code into another
representation, perhaps optimising it or
producing an executable that can be distributed.

Compilation and interpretation can occur together.
CPython, for instance, compiles Python source to
bytecode, then executes that bytecode. Performance
and convenience depend on the implementation and
the purpose of the *program*{.term}.

</details>

## 13. The overnight batch

A bank processes a day's payments in a large
overnight batch. Which of the languages we
encountered in the tutorial might have been
designed with this kind of computation in mind?

<details class="dl-answer"><summary>answer</summary>

COBOL is a plausible choice because the language was designed for
business data processing and has a long history of use in banking.

That tells us about its historical purpose, not
which language a particular bank uses today.
The choice may also reflect the bank's existing
systems, maintenance arrangements and the cost
of replacing reliable software.

</details>

## 14. Which paradigm

The following fragments express computations
in different ways:

- (a) `total = 0`, then a *loop*{.term} adding each price
- (b) `sum(price for price in prices)`
- (c) `basket.add(4.50)`, then `basket.total()`
- (d) `apply_to_all(double, prices)`

Which *paradigms*{.term} do they illustrate?
What features of the fragments suggest those
descriptions?

<details class="dl-answer"><summary>answer</summary>

The first illustrates a procedural approach,
using a *variable*{.term} whose value changes
on each iteration.

The second illustrates a *declarative*{.term}
approach: the expression describes the sum
we want. The third is *object-oriented*{.term},
using methods associated with a basket object.

The fourth illustrates a *functional*{.term}
technique, supplying one function as an
argument to another.

A program can combine these techniques.

</details>

## 15. Back to a loop

We have a comprehension,
`doubled = [number * 2 for number in numbers]`.
How could we express the same calculation in
a *procedural*{.term} style?

<details class="dl-answer"><summary>answer</summary>

```python
doubled = []
for number in numbers:
    doubled.append(number * 2)
```

Both versions create a collection containing
the doubled values. The loop gives us explicit
places to examine the intermediate states.
The comprehension expresses the relationship
between each input and the resulting element.

</details>

## 16. Is one of them right

Suppose we are developing a program to manipulate
a collection of pictures. How might the different
approaches we have met help us organise its
computations?

<details class="dl-answer"><summary>one way to answer</summary>

We might use an object to associate a picture
with information about its dimensions. A pure
function might calculate a transformation of its
pixels, and another function might combine several
transformations. A loop might process a collection
of pictures one at a time.

We could compare designs by considering the
relationships they express, the ways we can
test them and what somebody would need to
understand before changing them.

</details>

## 17. Bytes in a file

<div class="dl-world" data-world="secret-messages">

A file begins with the hex bytes 50 4B.
What ASCII characters do those bytes represent?
Could they tell us anything about the file?

<details class="dl-answer"><summary>answer</summary>

The values are 80 and 75, corresponding to P
and K. Many ZIP records begin with these bytes,
named after Phil Katz.

We might therefore investigate whether the
file is a ZIP archive or a ZIP-based format.
Those two bytes alone are insufficient to
establish its format; we would need to examine
more of its structure.

</details>

</div>

<div class="dl-world" data-world="pixel-art">

A game stores a sprite using three bytes,
one per row of eight pixels: 3C 42 81.
What picture do these bytes describe when
1 represents # and 0 represents .?

<details class="dl-answer"><summary>answer</summary>

The rows are `..####..`, `.#....#.` and
`#......#`. We can obtain each row by
converting its two hex digits to groups
of four bits.

</details>

</div>

## 18. The other way

<div class="dl-world" data-world="secret-messages">

We want `to_hex_message(text)` to turn a string
of ASCII characters into a list of character
codes written as exactly two uppercase hex
digits each.

Python's `hex(number)[2:]` removes the 0x
prefix, and `.upper()` gives us uppercase
letters.

```python exec
id: the-other-way-1--secret-messages
def to_hex_message(text):
    return []
```

```inputs
guess: yes
to_hex_message("HI")
to_hex_message("CODE")
to_hex_message("")
```

```hint
after: 3 runs
For an ASCII character, `ord(character)` gives its code. We can combine
`hex()` with `.zfill(2)` to produce two hexadecimal digits for each
code, then collect the strings in a list.
```

```solution
def to_hex_message(text):
    groups = []
    for character in text:
        groups.append(hex(ord(character))[2:].upper().zfill(2))
    return groups
---
`ord()` gives a Unicode code point, which agrees with ASCII for ASCII
characters. `.zfill(2)` preserves the two-digit width even for a code
of 0 or 10. For text outside ASCII, an encoding such as UTF-8 would
be a different contract.
```

How could we test that the result has the
correct width for every ASCII character,
including codes whose values are less
than 16?

</div>

<div class="dl-world" data-world="pixel-art">

Our function `row_to_hex(row)` should encode
exactly eight pixels, represented by # and .,
as a two-digit uppercase hex string.

We can use `hex(number)[2:]` and `.upper()`
to obtain the hexadecimal digits.

```python exec
id: the-other-way-1--pixel-art
def row_to_hex(row):
    return ""
```

```inputs
guess: yes
row_to_hex("##..##..")
row_to_hex("#..#....")
row_to_hex("........")
```

```hint
after: 3 runs
The row corresponds to a string of binary digits, with 1 for `#` and
0 for `.`. The function `from_binary()` gives the integer value, which
`hex()` can represent in hexadecimal.
```

```solution
def from_binary(text):
    total = 0
    for digit in text:
        total = total * 2 + int(digit)
    return total

def row_to_hex(row):
    bits = ""
    for pixel in row:
        if pixel == "#":
            bits = bits + "1"
        else:
            bits = bits + "0"
    text = hex(from_binary(bits))[2:].upper()
    return "0" * (2 - len(text)) + text
---
The row `"##..##.."` is represented by `CC`, and a dark row by `00`.
Without padding, the latter would be a single digit, `0`. A program
reading successive two-digit fields would then lose track of the row
boundaries.
```

An all-dark row is a useful test of the
width. We could also generate every possible
eight-pixel row and check that decoding the
result recovers the original pattern.

</div>

## 19. From earlier: a key that is missing

The following dictionary contains one count.
We want to create a count for another letter.

```python exec
id: from-earlier-a-key-that-is-missing-1
counts = {"A": 1}
print(counts.get("B") + 1)
```

```predict
What do you expect when the cell runs?

- Print 1
  - A missing count is 0, and 0 + 1 is 1.
- Stop with a KeyError
  - B is not a key.
- Stop with a TypeError
  - `.get()` gives None, and None + 1 is not allowed.
```

<details class="dl-answer"><summary>why</summary>

The call to `.get()` returns `None` because
we did not provide a default. The addition
then raises a `TypeError`.

If an absent entry represents a count of zero,
we can use `.get("B", 0)`. The exception
appeared in a different operation from the
choice that caused it.

</details>

## 20. From earlier: a test that asks the wrong thing

Our next *test*{.term} compares a method's
return value with an expected sorted list.

```python exec
id: from-earlier-a-test-that-asks-the-wrong-thing-1
assert [3, 1, 2].sort() == [1, 2, 3]
print("passed")
```

```predict
What do you expect when the cell runs?

- Print passed
  - The list sorted is [1, 2, 3].
- Stop with an AssertionError
  - `.sort()` gives back None.
```

<details class="dl-answer"><summary>why</summary>

The assertion fails. The method changes the
list in place and returns `None`.

We could instead use `sorted()` to produce
a sorted list as a result. If we intended
to test the behaviour of `.sort()`, we
would need to examine the contents of the
list after calling the method.

</details>

## 21. From earlier: how many

The final example uses a dictionary to
accumulate frequencies. What does its final
lookup tell us about the string?

```python exec
id: from-earlier-how-many-1
counts = {}
for letter in "HELLO":
    counts[letter] = counts.get(letter, 0) + 1
print(counts["L"])
```

```predict
type: number

What output do you expect?
```

<details class="dl-answer"><summary>why</summary>

The output is 2. The letter L occurs twice
in HELLO.

Could we use the same dictionary to investigate
how many characters were in the original
string? What information about the original
would we be unable to recover from its counts?

</details>
