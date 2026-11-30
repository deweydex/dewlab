---
title: "How programming languages came to be"
year: "2026-2027"
version: 2026.10.10.1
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

Here is a number, written two ways. What will the cell print?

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

The output is 42, followed by `True`. The prefix `0b` tells Python to
interpret the following digits as a *binary* numeral. Both literals
represent the same integer. The notation we use to write a value, the
way Python displays it and the way a machine represents it in memory
are three related but distinct ideas. They also apply to the
*programs*{.term} we've been writing.

This final page of the series takes us from early mechanical computing
to high-level languages. We'll explore some decisions that shaped the
way we represent data and express algorithms, and write small programs
that translate between those representations. What work does a notation
do for us, and what work is left to the machine?

## Before there were computers

By 1843, Charles Babbage had designed a machine called the Analytical
Engine. It was mechanical, made of gears and cards, with no electricity,
and it was never finished in his lifetime.

**Ada Lovelace** was translating a paper about the machine into English.
The paper was by an Italian engineer, Luigi Menabrea, and it was written
in French. Lovelace added notes of her own, and one of them described,
step by step, how the Engine could calculate a *sequence*{.term} of numbers, with
*loops*{.term} and with conditional branching. That means the Engine chooses its
next step from a result, as `if` and `else` do. Her notes were longer than the paper
she was translating.

Lovelace is often called the first computer programmer for her published
algorithm for calculating Bernoulli numbers. Babbage had also devised
algorithms for the proposed engine. Their work illustrates an important
idea: we can describe and reason about a computation before a machine
exists to execute it. We have done something similar when writing
pseudocode and tracing an algorithm on paper.

## The only language the machine understands

ENIAC was initially programmed by connecting cables and setting switches.
The stored-program approach allows instructions to be represented in
memory alongside data. *Machine code* is the set of encoded instructions
that a processor executes according to its instruction set. Modern
computers generally represent both instructions and data using binary
patterns, although the meaning of a pattern depends on how it is used.

Our familiar decimal notation uses *base 10*, with ten digits, 0 to 9. Each position in a number is worth a power of 10, so
42 means 4 tens and 2 ones. *Binary* is base 2. It has two digits, 0 and
1, and each position is worth a power of 2: 1, 2, 4, 8, 16, 32, and so on.

    101010  =  1 × 32 + 0 × 16 + 1 × 8 + 0 × 4 + 1 × 2 + 0 × 1  =  42

Why binary? Digital circuits can distinguish two ranges of voltage and
interpret them as 0 and 1. This gives engineers a useful way to represent
and manipulate information reliably. Binary is a design choice, rather
than the only possible way to build a computer. ENIAC, for example,
used decimal arithmetic despite its electronic circuitry.

Python's `bin()` produces a string representing an integer in binary.
The functions below implement the conversions for non-negative integers
and strings of binary digits. Before running the cell, could we predict
the result of `to_binary(72)` and trace the successive divisions?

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

`to_binary` obtains the least significant digit first with `number % 2`,
then uses integer division to remove that digit. Each new digit goes at
the front of the string. `from_binary` reads the digits in the opposite
order, doubling the running total before adding the next digit. The
same accumulation works in decimal with 10 in place of 2.

How could we test both functions together using a round trip? What would
`from_binary(to_binary(0))` return? The current decoder assumes its input
contains only 0s and 1s; how might we detect a digit outside that range?

### Your turn

Can you do these by hand first, and write your working as *comments*{.term}?
Then check each one with `from_binary` and `to_binary`, the functions above.

1. What is binary `11001` in base 10?
2. How do you write 100 in binary?

```python exec
id: your-turn-1
# 1. Binary 11001 = ?
#    Working:

# 2. 100 in binary = ?
#    Working:

# Check:
```

<details class="dl-answer"><summary>answer</summary>

`11001` is 16 + 8 + 1 = 25. 100 is 64 + 32 + 4, which is `1100100`.

</details>

Next, a task about what a pattern of binary digits can stand for.

<div class="dl-world" data-world="secret-messages">

Imagine an operator leaving a message as binary numbers. Our fictional
example uses *ASCII*, a character encoding first standardised in 1963.
ASCII uses seven bits per character; here each value is written in an
eight-bit byte with a leading zero. `01001000` represents 72, the code
for `H`, which Python's `chr(72)` also returns. Can you write
`decode_binary(groups)`, which gives back the message as a string, and then
call it on `message_1945`?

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

</div>

<div class="dl-world" data-world="pixel-art">

Early games kept their pictures as rows of binary digits, one bit for each
pixel: 1 lit, 0 dark. Can you write `draw_binary(rows)`, which returns
the picture as a list of rows of `#` and `.`?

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

</div>

## Assembly, and why hexadecimal exists

The patterns `01001000` and `01001100` differ in one digit. Comparing
longer binary patterns or remembering the patterns for instructions
can require considerable work. Assembly language and hexadecimal give
us different ways of representing such information.

*Assembly language* gives each machine instruction a short name, such as
`ADD`, `MOV` or `JMP`, in place of a binary pattern. An *assembler* is a
program that translates assembly source into machine instructions and
associated data. We can now use one program to help produce another.

*Hexadecimal*, base 16, became the usual short way to write binary. It
uses the digits 0 to 9 and then the letters A to F, for ten to fifteen.
One hex digit is exactly four binary digits: `1111` is `F`, and `1010` is
`A`. So an eight-digit byte is exactly two hex digits. (Some early machines
used base 8 for the same job. Hexadecimal became the standard in the
1960s, along with the eight-digit byte.) Hexadecimal is particularly useful here because every four bits can be
represented by exactly one hex digit.

```python exec
id: assembly-and-why-hexadecimal-exists-1
print(hex(255))
print(0x48)
print(int("48", 16))
print(to_binary(int("48", 16)))
```

`hex()` writes a number in hex, with `0x` in front. `0x48` is a number
written in hex, and `int("48", 16)` reads hex from a string. The last line
prints `1001000`. Earlier we gave `from_binary` the string `01001000`. The
leading zero does not change the numeric value, but it can matter when
we represent a fixed-width field. So `48` in hex, 72 in decimal,
`1001000` and `01001000` in binary all represent the same number.

### Your turn

<div class="dl-world" data-world="secret-messages">

Here is a fictional memory dump: a representation of bytes stored in a
computer's memory, written in hexadecimal. Could we write
`decode_hex(groups)` to interpret these values as ASCII characters?
The function needs to return the same message regardless of whether
we started with binary or hexadecimal representations of those bytes.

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

Here is a vault of codes, written in two bases. Each entry is a pair: the
base it is written in, and the code. You have written both halves already.
Can you put them into one function, `crack_the_vault(pairs)`, which gives
back the message as a string, with an `if` to choose between them?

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

</div>

<div class="dl-world" data-world="pixel-art">

Games kept their sprites in hex, two hex digits for each row of eight
pixels. Can you write `draw_hex(rows)`, which returns the picture as
a list of rows of `#` and `.`? Each row has to become eight binary digits, zeros in
front included.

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

Web pages still write colours in hex: `#1E90FF` is two hex digits each
for red, green and blue. Can you write `rgb(colour)`, which returns the
three as a list of numbers?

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

</div>

## Languages people can read

Assembly instructions correspond to a particular processor's instruction
set. Moving a program to a different architecture may therefore require
rewriting its assembly code. Could we express the same calculation in
a notation that is independent of those instruction names?

The next step was the *high-level language*: code that reads more like
English or mathematics, which software translates into machine code, so a
person does not have to.

| Year | Language | What it was for |
|---|---|---|
| 1957 | FORTRAN | Scientific and engineering calculation |
| 1959 | COBOL | Business data processing |
| 1958–1960 | LISP | Symbolic and mathematical reasoning, and the ancestor of functional programming |
| 1972 | C | Systems programming, close to the hardware |
| 1991 | Python | General purpose, readable, and what you are writing now |

A *compiler* translates code into another representation, which may be
native machine code or an intermediate form. An *interpreter* executes
a program by processing its instructions at runtime. These approaches
can work together. A typical C implementation compiles to native code;
CPython compiles Python source to bytecode, which its virtual machine
executes. Other implementations may use different strategies.

Compilation can move some work out of runtime, while an interactive
environment can make trying small changes convenient. Performance also
depends on the implementation and the task. Our browser-based Python
cells offer an example of a convenient interactive environment. What
might change if we instead distributed a compiled executable?

## The same problem, four ways

A *paradigm* is a way of organising a program. It is a set of habits
about where the logic goes and what the pieces are. Many languages support several paradigms, including Python. All four
examples below double every number in a list. The last uses a `class`;
for now, we can focus on how it groups data and operations. What is
shared between the four solutions, and where does each put the logic?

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

The procedural version expresses the steps through a loop and an
accumulator. The comprehension describes the collection to construct.
The functional version treats `double` as a value passed to another
function, as `sorted()` received a `key=`. And the
object-oriented version makes a new kind of thing, a `NumberList`, that
carries its values and knows how to double them. `self` is the particular
list being asked. None of them is the one way to do it. They are
habits of thought, and which suits depends on the problem, and on who will
read the code. The object-oriented course builds classes properly.

For each of these, which paradigm is it closest to, and what told you?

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

1 is procedural: a running total, changed step by step. 2 is declarative:
it says the answer is the sum of the prices, and leaves the loop to
Python. 3 is object-oriented: the basket holds its prices, and adding to
it and totalling it are things the basket does. The clues matter most.
They are a changing *variable*{.term}, a description of the answer, and a thing
that carries its own data.

</details>

## Looking back

A notation or a programming language gives us ways of expressing ideas
about computation. Different choices make different kinds of work easier.
For example, hexadecimal is convenient for fixed-width binary values,
while high-level languages allow us to express an algorithm without
specifying each machine instruction. Which of the ideas from this page
would be useful in explaining your own program to somebody else?

This is the end of the series. Here is something to make with all of it.
The following projects offer ways to combine several ideas from the
series, beginning with a small working version.

<div class="dl-world" data-world="secret-messages">

**Break a classmate's cipher.** Each of you codes a paragraph of English,
a few sentences long, with a cipher of your own, and swaps it. Then write a
program that cracks the other's without the key. The first step is a
Caesar shift. Frequency analysis gives a possible shift, which we can test by decoding.
A harder extension uses a one-to-one substitution of the alphabet.
Letter frequencies can suggest mappings, but short texts may have very
different frequencies from typical English. Could we combine frequency
clues with repeated-letter patterns and candidate words?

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

**Make a pixel-art animation.** An animation is a list of pictures, the
frames, shown one after another. The first step is two frames of a
sprite, one with its eyes open and one with them shut, printed one under
the other. An extension could generate frames from a rule, such as a sprite moving
one pixel right each time, a picture growing from its middle or a palette
cycling through colours. How should movement behave at the edge? Could
we test that every generated frame has the same dimensions?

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

The mixed problems, [Mixed problems: programming](tutorial:mixed-programming),
review the whole series, with no label on which page each problem
needs.

## Where to read more

These resources explore the history of computing and its representations.

Computerphile (2016). *Computer Science's Wonder Woman: Ada Lovelace*.
<https://www.youtube.com/watch?v=wnHHzBY1SPQ>. It tells the fuller story
of the translator's note that became longer than the paper it was
translating.

Khan Academy. *The Binary Number System*.
<https://www.khanacademy.org/computing/computers-and-internet/xcae6f4a7ff015e7d:digital-information/xcae6f4a7ff015e7d:binary-numbers/v/the-binary-number-system>.
This video explains binary more slowly, with worked examples, for anyone
who wants a second example before trying the conversions.

Eater, B. *Build an 8-Bit Computer*. <https://eater.net/8bit>. On video,
Ben Eater builds everything this page only describes: machine code, binary
and an instruction set. He builds it by hand, one logic gate at a time.

CrashCourse (2017). *The First Programming Languages: Crash Course
Computer Science #11.* <https://www.youtube.com/watch?v=RU1u-js7db8>. It
goes from machine code to assembly to FORTRAN, and explains why each step
made programs easier for people to write. The video is about eleven
minutes long.
