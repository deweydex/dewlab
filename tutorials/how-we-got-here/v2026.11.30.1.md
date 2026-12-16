---
title: "How programming languages came to be"
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  before-there-were-computers:
    covers: [PDP-LO1]
  the-only-language-the-machine-understands:
    covers: [PDP-LO1, MIT-1.4]
  assembly-and-why-hexadecimal-exists:
    covers: [PDP-LO1, MIT-1.4]
  languages-people-can-read:
    covers: [PDP-LO1, PDP-LO3]
  the-same-problem-four-ways:
    covers: [PDP-LO3]
---

# How programming languages came to be

We have written the number 42 in decimal many times. Python also
lets us write an integer using the digits 0 and 1, with a prefix
that identifies the notation. What happens when we display this
number and compare it with 42?

```python exec
id: one-number-two-ways-1
print(0b101010)
print(0b101010 == 42)
```

```predict
What will the first line print?

- 101010
  - It prints what is written after the 0b.
- 42
  - 0b means the digits are binary, and Python shows the number in base 10.
- An error
  - A number cannot start with 0b.
```

Both lines tell us something about representation. The first
displays the integer in decimal; the second establishes that the
two ways of writing it describe the same value.

A programmer's choice of notation, the value it describes and
the way a machine represents that value are three different
things. This distinction will help us understand how programming
languages developed, and why we have so many ways of expressing
a computation.

## Before there were computers

Charles Babbage's proposed Analytical Engine was a mechanical
machine, designed to carry out calculations using gears and
punched cards. Although Babbage never completed it, people could
reason about the computations it might perform.

In 1843, **Ada Lovelace** translated a paper about the machine
by Luigi Menabrea from French into English. Her own extensive
notes included a method for calculating Bernoulli numbers, a
mathematical *sequence*{.term}. The method describes operations
on values and repeated groups of instructions, ideas we have
already met in our own *programs*{.term}.

Lovelace is often called the first computer programmer because
of this published algorithm. Babbage had also devised algorithms
for the machine. Their work offers an interesting parallel with
our use of pseudocode: we can describe a computation and reason
about its results independently of the machinery that will
eventually execute it.

## The only language the machine understands

The electronic computer ENIAC was initially programmed using
cables and switches. A stored-program computer, by contrast,
can keep instructions in memory alongside data. Its processor
has an instruction set: a collection of operations that the
hardware can execute. We call the encoded instructions
*machine code*.

Both machine instructions and other data can be represented as
patterns of bits. The meaning of a particular pattern depends
on how we interpret it.

### Representing numbers

In decimal, each position represents a power of 10. The
number 42 is four tens and two ones. In *binary*, each position
instead represents a power of 2:

$$101010_2 = 1 \times 32 + 0 \times 16 + 1 \times 8 + 0 \times 4 + 1 \times 2 + 0 \times 1 = 42_{10}$$

Digital circuits can distinguish two ranges of voltage and
associate them with the values 0 and 1. This is a useful way to
build reliable systems for storing and manipulating information.
It is also a design choice: ENIAC, for example, performed its
arithmetic in decimal.

Python's `bin()` gives us a string containing a binary
representation of an integer. In the following cell, two of our
own functions explore the calculation behind that conversion.
They work with non-negative integers and strings of binary
digits.

```python exec
id: the-only-language-the-machine-understands-1
print(bin(42))

def to_binary(number):
    """Give back number, a whole number, as a string of binary digits."""
    if number == 0:
        return "0"
    text = ""
    while number > 0:
        text = str(number % 2) + text
        number = number // 2
    return text

def from_binary(text):
    """Give back the whole number a string of binary digits stands for."""
    total = 0
    for digit in text:
        total = total * 2 + int(digit)
    return total

print(to_binary(72))
print(from_binary("01001000"))
```

In `to_binary`, the remainder after division by 2 gives the
least significant digit. Integer division by 2 then removes
that digit from the number we are still converting. The new
digits go at the front of the string, one at a time.

The second function, `from_binary`, works from the other end
of the representation. For each digit it doubles the running
total and adds the value of the digit. We could use the same
procedure for decimal, multiplying by 10 instead of 2.

These two functions give us a useful test of one another:
converting a number and then converting the result back should
recover the number we began with. Which values would we include
in a test of that property? Zero and powers of two might give
us interesting cases.

### Your turn

Here are two conversions to investigate using the place values:

1. What is binary `11001` in decimal?
2. How can we represent the decimal number 100 in binary?

The cell offers space to record our reasoning as *comments*{.term}
and compare it with the functions above.

```python exec
id: your-turn-1
# 1. Binary 11001 = ?
#    Working:

# 2. 100 in binary = ?
#    Working:

# Check:
```

<details class="dl-answer"><summary>answer</summary>

`11001` is 16 + 8 + 1 = 25. We can decompose 100 as
64 + 32 + 4, giving the binary representation `1100100`.

</details>

A binary pattern could represent a number, a character in a
message, or part of a picture. We can use the same conversion
tools while choosing a different interpretation of their results.

<div class="dl-world" data-world="secret-messages">

Imagine receiving a message as a collection of binary patterns.
Our fictional message uses *ASCII*, a character encoding first
standardised in 1963. ASCII has seven bits per character; here
each value occupies an eight-bit field with a leading zero.

The pattern `01001000` represents the number 72. ASCII associates
that number with H. Python's `chr(72)` returns the same
character, because Unicode preserves the ASCII assignments.

We have enough pieces to make a decoder. The function
`decode_binary(groups)` should return a string with one
character for each of the supplied groups. An empty collection
should produce an empty message.

```python exec
id: your-turn-2--secret-messages
message_1945 = ["01001000", "01000101", "01001100", "01001100", "01001111"]

def decode_binary(groups):
    return ""
```

```inputs
guess: yes
decode_binary(message_1945)
decode_binary(["01001000", "01001001"])
decode_binary([])
```

```hint
after: 3 runs
For each group: `from_binary` turns it into a number, and `chr()` turns
the number into a character. Add each character to a string.
```

```solution
message_1945 = ["01001000", "01000101", "01001100", "01001100", "01001111"]

def from_binary(text):
    total = 0
    for digit in text:
        total = total * 2 + int(digit)
    return total

def decode_binary(groups):
    text = ""
    for group in groups:
        text = text + chr(from_binary(group))
    return text
---
HELLO. The groups are all eight digits long, so every letter takes the
same space, and the message can be cut into letters without a separator.
```

What could we use as the reverse operation? Perhaps we could
write a function that converts each ASCII character to its
number, then to an eight-bit representation. The two
functions together could become a tool for exchanging messages.

</div>

<div class="dl-world" data-world="pixel-art">

Some early video games represented sprites using one bit per
pixel. Each bit told the display whether that pixel should be
lit or dark. We can represent the same information as a list
of strings, one for each row.

The function `draw_binary(rows)` should turn those rows into a
list of strings of `#` and `.` characters. The conversion
should retain the dimensions of each row. The next cell displays
the picture returned by our function.

```python exec
id: your-turn-2--pixel-art
sprite = ["00011000", "00111100", "01111110", "11111111", "00011000", "00011000"]

def draw_binary(rows):
    return []

for line in draw_binary(sprite):
    print(line)
```

```inputs
guess: yes
draw_binary(["101", "010"])
draw_binary(sprite)
draw_binary([])
```

```hint
after: 3 runs
For each row, build a line: `#` for each `"1"`, and `.` for each `"0"`.
Append each line to a list, and give the list back.
```

```solution
sprite = ["00011000", "00111100", "01111110", "11111111", "00011000", "00011000"]

def draw_binary(rows):
    lines = []
    for row in rows:
        line = ""
        for bit in row:
            if bit == "1":
                line = line + "#"
            else:
                line = line + "."
        lines.append(line)
    return lines

for line in draw_binary(sprite):
    print(line)
---
A tree. If we packed its eight pixels per row into bits, the pixel data
would occupy six bytes. Our Python list of strings occupies more memory:
it is a convenient representation to work with rather than a packed image.
```

We might design a picture by working in the opposite direction,
turning the visible characters back into binary digits. Can
we recover our original picture after both transformations?

</div>

## Assembly, and why hexadecimal exists

Consider the two byte patterns `01001000` and `01001100`.
They differ in a single position. As patterns grow longer,
reading and remembering them becomes considerable work.

*Assembly language* gives programmers symbolic names for
machine operations, such as `ADD`, `MOV` and `JMP`.
An *assembler* translates the source into machine instructions
and associated data. We now have a program that helps us produce
another program.

Hexadecimal offers another tool for working with binary data.
It is base 16, using the digits 0 to 9 and the letters A to F
for the values ten through fifteen.

Every group of four bits can be represented by one hex digit.
For example, `1010` is A and `1111` is F. That means we
can represent an eight-bit byte with exactly two hex digits.

```python exec
id: assembly-and-why-hexadecimal-exists-1
print(hex(255))
print(0x48)
print(int("48", 16))
print(to_binary(int("48", 16)))
```

The prefix `0x` indicates a hexadecimal integer literal.
The function `hex()` writes an integer in that notation,
while `int("48", 16)` reads a string as a base-16 integer.

All of the following describe the same integer:

| Decimal | Hexadecimal | Binary | Eight-bit binary |
|---|---|---|---|
| 72 | 48 | 1001000 | 01001000 |

The leading zero does not change the integer's value, but
it does tell us something about the width of the field we
are representing. That can matter when a program is reading
a sequence of bytes.

### Your turn

<div class="dl-world" data-world="secret-messages">

A *memory dump* describes the contents of a region of memory.
In our fictional example, the bytes appear in hexadecimal
rather than binary.

Our earlier decoder turned a number into a character with
`chr()`. How much of that approach can we reuse in
`decode_hex(groups)`?

```python exec
id: your-turn-3--secret-messages
memory_dump_1958 = ["43", "4F", "44", "45"]

def decode_hex(groups):
    return ""
```

```inputs
guess: yes
decode_hex(memory_dump_1958)
decode_hex(["48", "49"])
```

```hint
after: 3 runs
What number does `int("43", 16)` give? Which function turns a number into
its character, as in the last task?
```

```solution
memory_dump_1958 = ["43", "4F", "44", "45"]

def decode_hex(groups):
    text = ""
    for group in groups:
        text = text + chr(int(group, 16))
    return text
---
CODE. Two hex digits a letter, where binary took eight: the same bytes,
four times shorter to write.
```

Now we have two representations of character codes and two
ways to read them. Suppose the sender labels each code with
its base. We want a single function, `crack_the_vault(pairs)`,
that accepts these labelled pairs and recovers the message.

```python exec
id: your-turn-4--secret-messages
vault = [
    ["hex", "54"], ["hex", "48"], ["hex", "45"], ["bin", "00100000"],
    ["hex", "46"], ["hex", "49"], ["hex", "52"], ["hex", "53"], ["hex", "54"],
    ["bin", "00100000"], ["hex", "50"], ["hex", "52"], ["hex", "4F"],
    ["hex", "47"], ["hex", "52"], ["hex", "41"], ["hex", "4D"], ["hex", "4D"],
    ["hex", "45"], ["hex", "52"],
]

def crack_the_vault(pairs):
    return ""
```

```inputs
guess: yes
crack_the_vault(vault)
crack_the_vault([["bin", "01001000"], ["hex", "49"]])
```

```hint
after: 3 runs
`for base, code in pairs:` takes each pair apart. If the base is `"bin"`,
use `from_binary`; if it is `"hex"`, use `int(code, 16)`. Then `chr()`.
```

```solution
vault = [
    ["hex", "54"], ["hex", "48"], ["hex", "45"], ["bin", "00100000"],
    ["hex", "46"], ["hex", "49"], ["hex", "52"], ["hex", "53"], ["hex", "54"],
    ["bin", "00100000"], ["hex", "50"], ["hex", "52"], ["hex", "4F"],
    ["hex", "47"], ["hex", "52"], ["hex", "41"], ["hex", "4D"], ["hex", "4D"],
    ["hex", "45"], ["hex", "52"],
]

def from_binary(text):
    total = 0
    for digit in text:
        total = total * 2 + int(digit)
    return total

def crack_the_vault(pairs):
    text = ""
    for base, code in pairs:
        if base == "bin":
            number = from_binary(code)
        else:
            number = int(code, 16)
        text = text + chr(number)
    return text
---
THE FIRST PROGRAMMER: a reference to Lovelace in the first section.
The two binary entries represent 32, the ASCII code for a space.
```

The function's result should depend on the numbers represented,
rather than the notation used to write them. How could we test
that property? We could encode the same word in several
different combinations of binary and hexadecimal and compare
the results.

</div>

<div class="dl-world" data-world="pixel-art">

A sprite stored using one byte per row can also be represented
with two hexadecimal digits per row. The challenge is to
develop `draw_hex(rows)`, returning a list of strings of
`#` and `.` characters.

The dimensions matter here. A row represented by 18 in hex
contains eight bits, including the leading zeros. How will
we make sure each resulting row has eight characters?

```python exec
id: your-turn-3--pixel-art
invader = ["18", "3C", "7E", "DB", "FF", "24", "5A", "A5"]

def draw_hex(rows):
    return []

for line in draw_hex(invader):
    print(line)
```

```inputs
guess: yes
draw_hex(["FF", "81"])
draw_hex(invader)
```

```hint
after: 3 runs
`to_binary(int(row, 16))` gives the binary digits, but `"18"` gives
`11000`, with no zeros in front. How many digits are missing, and how can
you add them? Then draw each bit, as you did with binary.
```

```solution
invader = ["18", "3C", "7E", "DB", "FF", "24", "5A", "A5"]

def to_binary(number):
    if number == 0:
        return "0"
    text = ""
    while number > 0:
        text = str(number % 2) + text
        number = number // 2
    return text

def draw_hex(rows):
    lines = []
    for row in rows:
        bits = to_binary(int(row, 16))
        bits = "0" * (8 - len(bits)) + bits
        line = ""
        for bit in bits:
            if bit == "1":
                line = line + "#"
            else:
                line = line + "."
        lines.append(line)
    return lines

for line in draw_hex(invader):
    print(line)
---
An invader, with eight bytes of packed pixel data. Without the leading
zeros, `"18"` would become `11000`, only five pixels wide, shifting
its lit pixels to the left. What would happen to an entirely dark row
represented by `"00"`?
```

Hexadecimal is also useful for representing a colour on the
web. In a six-digit RGB colour such as `#1E90FF`, the first
pair describes red, the second green and the third blue.
The function `rgb(colour)` should return those components
as a list of three integers.

```python exec
id: your-turn-4--pixel-art
def rgb(colour):
    return [0, 0, 0]
```

```inputs
guess: yes
rgb("#1E90FF")
rgb("#FFD700")
rgb("#000000")
```

```hint
after: 3 runs
`colour[1:3]` is the red pair. Which slices are the green and the blue?
```

```solution
def rgb(colour):
    return [int(colour[1:3], 16), int(colour[3:5], 16), int(colour[5:7], 16)]
---
`[30, 144, 255]`, the blue called dodger blue, and `[255, 215, 0]`, gold.
Three bytes fit in six hex digits, with no doubt about where one ends.
```

A palette of these colour strings could become a collection
of numeric values we can transform, compare or sort.
[A canvas of numbers](tutorial:a-canvas-of-numbers) begins
another exploration of how numbers can represent pictures.

</div>

## Languages people can read

Assembly language allows us to name machine operations, but
its instructions are still connected to a processor's
architecture. Moving a program to a different architecture
can therefore require substantial changes.

A higher-level programming language provides abstractions
for expressing a computation without describing every machine
instruction. We have already used several of these abstractions:
functions, lists, dictionaries and loops.

Here are some influential languages and the purposes that
shaped their development.

| Period | Language | Purpose |
|---|---|---|
| 1957 | FORTRAN | Scientific and engineering calculation |
| 1958–1960 | LISP | Symbolic computation and reasoning |
| 1959 | COBOL | Business data processing |
| 1972 | C | Systems programming |
| 1991 | Python | General-purpose programming |

A language and its implementation are distinct. A *compiler*
translates code into another representation, which might be
native machine code or an intermediate form. An *interpreter*
executes instructions by processing a representation of a
program at runtime.

The two approaches can work together. A typical C
implementation compiles source into native code. CPython
compiles Python source into bytecode, which its virtual
machine then executes. Other implementations may use
different strategies.

This distinction has consequences for how we work. Our
interactive cells allow us to experiment with an expression
without preparing a separate executable file. Distributing
a compiled executable could instead allow somebody to run
the program without installing the tools used to write it.
Both approaches have their uses.

## The same problem, four ways

A *paradigm* offers a way of organising a computation. Python
supports several paradigms, and we have already encountered
some of them without necessarily giving them names.

The following four snippets all double the elements of the
same list. The last uses a `class`, a tool we will meet
properly in object-oriented programming. We can consider
where each snippet keeps the data and the operation.

```python exec
id: the-same-problem-four-ways-1
numbers = [1, 2, 3, 4, 5]

# Procedural: step-by-step instructions that change something as they go.
doubled = []
for number in numbers:
    doubled.append(number * 2)
print("Procedural:     ", doubled)

# Declarative: say what the answer is, not how to build it.
print("Comprehension:  ", [number * 2 for number in numbers])

# Functional: functions are values, and one can be handed to another.
def double(number):
    return number * 2

def apply_to_all(rule, values):
    return [rule(value) for value in values]

print("Functional:     ", apply_to_all(double, numbers))

# Object-oriented: keep the data, and what you do with it, together.
class NumberList:
    def __init__(self, values):
        self.values = values

    def doubled(self):
        return [value * 2 for value in self.values]

print("Object-oriented:", NumberList(numbers).doubled())
```

The procedural version describes successive steps using a
loop and an accumulator. The comprehension describes the
collection we intend to construct.

The functional version passes the function `double` into
another function. We did something similar when supplying a
sorting key or generating a mathematical sequence from a rule.

The object-oriented version defines a kind of object called
`NumberList`. It associates data with an operation that
uses that data. Here `self` refers to the particular
`NumberList` instance.

These approaches are not mutually exclusive. For example,
the method in the object-oriented snippet uses a list
comprehension.

The next three snippets calculate the total cost of a basket.
What similarities and differences can we identify between
their approaches?

```python exec
id: the-same-problem-four-ways-2
prices = [4.50, 2.20, 7.00]

# Snippet 1
total = 0
for price in prices:
    total = total + price
print(total)

# Snippet 2
print(sum(price for price in prices))

# Snippet 3
class Basket:
    def __init__(self):
        self.prices = []

    def add(self, price):
        self.prices.append(price)

    def total(self):
        return sum(self.prices)

basket = Basket()
basket.add(4.50)
basket.add(2.20)
basket.add(7.00)
print(basket.total())
```

<details class="dl-answer"><summary>one way to answer</summary>

The first uses a procedural approach, with an accumulator
whose value changes on each iteration. The second describes
the result through a generator expression and a call to
`sum()`. The third introduces an object that holds the
prices and provides methods for adding and totalling them.

Each produces the same result for the given data. What
would happen if we wanted to add another price after the
first total had been calculated? That gives us a new way
of comparing the designs.

</details>

## Looking back

We have met several ways of representing the same information
and expressing the same computation. A choice between them
can affect how easily a person can read a program, how
conveniently the program can manipulate data and how much
work a computer needs to perform.

Our next investigations combine ideas from across the series.

<div class="dl-world" data-world="secret-messages">

**Break a classmate's cipher.** Imagine exchanging encrypted
paragraphs with a classmate. Could we build tools that let
us investigate one another's messages without knowing the
keys?

A Caesar shift gives us a first version of the challenge.
The starter ranks the letters by frequency. From there, we
could explore several proposed shifts, display the resulting
messages and compare them.

A more ambitious challenge uses a one-to-one substitution
of the alphabet. Which additional clues could we use if
frequencies alone are insufficient? Repeated letters, word
lengths and patterns shared between words offer possibilities
for a second version.

```python challenge
# Paste your classmate's coded paragraph here.
coded = "WKLV LV D PHVVDJH IURP WKH IURQW OLQH"

counts = {}
for character in coded:
    if character.isupper():
        counts[character] = counts.get(character, 0) + 1

def how_often(letter):
    return counts[letter]

print(sorted(counts, key=how_often, reverse=True))
# Guess which letter is E. What shift, or what key, does that suggest?
```

</div>

<div class="dl-world" data-world="pixel-art">

**Make a pixel-art animation.** A sequence of pictures
displayed in turn can produce an animation. The starter
represents two frames using grids of characters.

We could begin with an animation of our own, then investigate
how to generate frames from a rule rather than drawing each
one separately. Perhaps an object moves around the picture,
a pattern grows from its centre, or a palette changes over
time.

How would we represent a frame? What would the animation
do when the object reaches the boundary? We can test that
the generated frames retain their intended dimensions.

```python challenge
# Each frame is a picture: a list of rows.
frames = [
    ["..##..", ".#..#.", "..##.."],
    ["..##..", ".####.", "..##.."],
]

for number, frame in enumerate(frames):
    print("Frame", number)
    for row in frame:
        print(row)
    print()
# Can a function make the frames for you, from a rule?
```

</div>

[Mixed problems: programming](tutorial:mixed-programming)
offers further opportunities to combine the tools and ideas
from the series in problems of our own.

## Where to read more

Computerphile (2016). *Computer Science's Wonder Woman: Ada Lovelace*.
<https://www.youtube.com/watch?v=wnHHzBY1SPQ>. A fuller account of
Lovelace's work on the proposed Analytical Engine.

Khan Academy. *The Binary Number System*.
<https://www.khanacademy.org/computing/computers-and-internet/xcae6f4a7ff015e7d:digital-information/xcae6f4a7ff015e7d:binary-numbers/v/the-binary-number-system>.
Worked examples of place values and binary conversions.

Eater, B. *Build an 8-Bit Computer*. <https://eater.net/8bit>.
A project that connects machine instructions and binary representations
with the circuitry that implements them.

CrashCourse (2017). *The First Programming Languages: Crash Course
Computer Science #11.* <https://www.youtube.com/watch?v=RU1u-js7db8>.
An eleven-minute exploration of the development of programming
languages from machine code onwards.
