---
title: "How programming languages came to be — Practice"
practice_for: how-we-got-here
year: "2026-2027"
version: 2026.10.10.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# How programming languages came to be — Practice

These problems connect *binary*{.term} and *hexadecimal*{.term} with the
history of programming languages and their *paradigms*{.term}. Working
through a few conversions by hand helps us explain the notation; we can
then use Python to check our reasoning and explore other examples.

## Tools

This cell defines the tutorial's two conversion functions. Once it
has run, we can use them to check our answers for non-negative integers
and strings of binary digits.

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

Can you change these binary numbers to *base 10*{.term} by hand? Then check
with `from_binary`: `1101`, `10000`, `11111`, `10101010`.

<details class="dl-answer"><summary>answer</summary>

They are 13, 16, 31 and 170. `11111` is 31, not 32. A row of ones is always one less
than the next power of two. That is why eight bits can represent the 256 unsigned integer values
from 0 to 255, rather than 0 to 256.

</details>

## 2. Base 10 to binary

Can you change these to binary by hand? Then check with `to_binary`: 6, 12,
100, 255.

<details class="dl-answer"><summary>answer</summary>

They are 110, 1100, 1100100 and 11111111. 12 is 6 moved one place to the
left. When you double a number in binary, you add a 0 on the end, the
way you do when you multiply by ten in base 10.

</details>

## 3. Base 10 to hex

Can you change these to hexadecimal by hand? Then check with `hex()`: 15,
16, 255, 256, 4095.

<details class="dl-answer"><summary>answer</summary>

They are F, 10, FF, 100 and FFF. FF represents eight bits, or one byte, and FFF represents twelve bits.

</details>

## 4. Hex to binary, straight

Can you change `FF`, `A0` and `7E` from hex to binary, without using
base 10?

<details class="dl-answer"><summary>answer</summary>

They are `11111111`, `10100000` and `01111110`. Each hex digit becomes four binary
digits on its own: F is 1111, A is 1010, 0 is 0000, 7 is 0111 and E is
1110, so no base 10 is needed. The direct correspondence is one reason hexadecimal is useful when
working with binary representations.

</details>

## 5. Two bytes

<div class="dl-world" data-world="secret-messages">

Can you decode `01001000 01001001` as ASCII?

<details class="dl-answer"><summary>answer</summary>

The codes are 72 and 73, which are H and I. The message is `HI`.

</details>

</div>

<div class="dl-world" data-world="pixel-art">

Two rows of a sprite are `00011000` and `00100100`, one bit for each
pixel. Can you draw them with `#` for 1 and `.` for 0?

<details class="dl-answer"><summary>answer</summary>

They are `...##...` and `..#..#..`.

</details>

</div>

## 6. Hex in use

<div class="dl-world" data-world="secret-messages">

The bytes `48 45 4C 50` are in hex, and each one is an ASCII code. Can you
find the word they spell?

<details class="dl-answer"><summary>answer</summary>

The codes are 72, 69, 76 and 80, which are H, E, L and P. The word is
`HELP`.

</details>

</div>

<div class="dl-world" data-world="pixel-art">

The web colour `#FF7F50` is two hex digits each for red, green and blue.
What are the three in base 10?

<details class="dl-answer"><summary>answer</summary>

They are 255, 127 and 80. This colour is called coral.

</details>

</div>

## 7. Reading hex without int

Could we implement `read_hex(text)` for a non-empty string of uppercase
hexadecimal digits, without `int(text, 16)`? Could we use Python's
built-in conversion to check our result afterwards? `digits.index(character)` gives where a
character is in the string `digits`.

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
It is `from_binary` with 16 in place of 2. At each digit, multiply the
total so far by 16, and add the digit's value.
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

## 8. Why binary

Why do most modern digital computers represent information using
binary rather than decimal digits?

<details class="dl-answer"><summary>answer</summary>

Digital logic circuits distinguish two ranges of voltage, representing
0 and 1. Distinguishing two states reliably is generally simpler than
distinguishing many closely spaced states. Transistors are used to
build such circuits, although their physical behaviour is more complex
than just two states. Binary and decimal are both ways of representing
numbers; a computer can calculate and display decimal values too.

</details>

## 9. Why hex

Why might we choose hexadecimal to inspect data stored as bits?

<details class="dl-answer"><summary>answer</summary>

Hexadecimal provides a compact representation: one hex digit
corresponds to four bits, so two hex digits can represent one byte.
For example, `FF` and `11111111` denote the same unsigned integer.
Hexadecimal does not change the underlying data.

</details>

## 10. Lovelace

What did Ada Lovelace do, and why does it matter that the machine was
never built?

<details class="dl-answer"><summary>answer</summary>

In her 1843 notes accompanying a translation about Charles Babbage's
Analytical Engine, Lovelace described a method for calculating a
*sequence*{.term} of Bernoulli numbers. The complete engine was not
built in her lifetime. We can nevertheless examine the algorithm as
a description of a computation, independently of whether that
particular machine was available to execute it.

</details>

## 11. In order

Can you put these in order, and say what each one made easier? They are
high-level languages, *machine code*{.term} and *assembly language*{.term}.

<details class="dl-answer"><summary>answer</summary>

1. Machine code, in the 1940s: binary the hardware runs directly.
2. Assembly, in the 1950s: short names like `ADD` in place of binary,
   turned back into binary by an *assembler*{.term}.
3. *High-level languages*{.term}, developed from the 1940s and 1950s
   onwards: abstractions that let programmers express computations
   without describing every machine instruction.

These approaches overlap historically and coexist today. Assembly
and high-level languages need a suitable implementation to execute
on particular hardware.

</details>

## 12. Compiled or interpreted

What are some potential advantages of compiling a *program*{.term}
before execution, and of using an interactive interpreter while
investigating it?

<details class="dl-answer"><summary>answer</summary>

A *compiler*{.term} translates code into another representation, often
optimising it. An interpreter executes instructions from a representation
of the program. These approaches can be combined: CPython compiles
source to bytecode before interpreting it. Performance depends on the
implementation and the task. An interactive environment can let us
investigate a *bug*{.term} one expression at a time, whether or not
compilation occurs internally.

</details>

## 13. The overnight batch

A bank processes the day's payments overnight, in one large batch. Which
language from the table on the tutorial page would you expect to find doing that job? Why?

<details class="dl-answer"><summary>answer</summary>

COBOL is a plausible choice: it was designed for business data
processing and has a long history in banking. The workload alone
cannot tell us which language a particular bank uses. Existing
systems, their reliability, maintenance and replacement costs all
influence that choice.

</details>

## 14. Which paradigm

Which paradigm is each closest to? What told you?

- (a) `total = 0`, then a *loop*{.term} adding each price to it
- (b) `sum(price for price in prices)`
- (c) `basket.add(4.50)`, then `basket.total()`
- (d) `apply_to_all(double, prices)`

<details class="dl-answer"><summary>answer</summary>

(a) Procedural: a *variable*{.term} changed step by step. (b) *Declarative*{.term}: it says
what the answer is. (c) *Object-oriented*{.term}: the basket keeps its prices, and
adding and totalling are things it does. (d) *Functional*{.term}: a function,
`double`, is handed to another function as a value.

</details>

## 15. Back to a loop

Can you rewrite `doubled = [number * 2 for number in numbers]` in the *procedural*{.term} style?

<details class="dl-answer"><summary>answer</summary>

```python
doubled = []
for number in numbers:
    doubled.append(number * 2)
```

The loop uses three lines in place of one, to do the same thing. Which is
better depends
on who is reading it.

</details>

## 16. Is one of them right

How could we choose among the four approaches for a particular
problem? Could a program use more than one?

<details class="dl-answer"><summary>answer</summary>

Paradigms provide different ways to organise a computation. A loop
can make intermediate steps explicit; a declarative expression can
emphasise the desired result. Objects can associate data with
operations, and functional techniques can help compose transformations.
A program may use several approaches. We can compare them by asking
what each communicates and how readily we can test or change it.

</details>

## 17. Bytes in a file

<div class="dl-world" data-world="secret-messages">

A file's first two bytes are `50 4B` in hex. What are they as characters,
and what might they tell you about the file?

<details class="dl-answer"><summary>answer</summary>

They are 80 and 75, which are P and K. Many ZIP records begin with
these bytes, named after Phil Katz. A file beginning with `PK` might
therefore be a ZIP archive or a ZIP-based format, but the two bytes
alone are not proof. More complete signatures and structural checks
can help identify a format independently of its extension.

</details>

</div>

<div class="dl-world" data-world="pixel-art">

A game stores a small sprite as three bytes, one for each row of eight
pixels: `3C 42 81` in hex. Can you draw it with `#` and `.`, without using
base 10?

<details class="dl-answer"><summary>answer</summary>

The rows are `..####..`, `.#....#.` and `#......#`. Each hex digit becomes
four bits: 3 is 0011, C is 1100, 4 is 0100, 2 is 0010, 8 is 1000 and 1 is
0001, and the sprite is an arch.

</details>

</div>

## 18. The other way

<div class="dl-world" data-world="secret-messages">

Could we write `to_hex_message(text)` for a string of ASCII characters,
returning each character's code as exactly two hex digits? The result
should also preserve leading zeros for ASCII codes below 16.
`hex(number)[2:]` is the hex without its `0x`, and `.upper()` makes it capitals.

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
For an ASCII character, `ord(character)` gives its code. We can use
`hex()` and `.zfill(2)` to represent it with two digits, then collect
the results in a list.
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

</div>

<div class="dl-world" data-world="pixel-art">

Could we write `row_to_hex(row)` for exactly eight pixels represented
by `#` and `.`, returning two hex digits? We could test all-dark and
all-lit rows, then check whether decoding a result recovers the
original row.
`hex(number)[2:]` is the hex without its `0x`, and `.upper()` makes it capitals.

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
First turn the row into binary digits, 1 for `#` and 0 for `.`. Then
`from_binary` gives the number, and `hex()` writes it.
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
`"##..##.."` is `CC`, and a dark row is `00`. Without the last line, it
would be `0`, one digit, and a program reading two digits a row would lose
its place.
```

</div>

## 19. From earlier: a key that is missing

From *Dictionaries: looking things up by name* and *Finding bugs in
bigger programs*.

```python exec
id: from-earlier-a-key-that-is-missing-1
counts = {"A": 1}
print(counts.get("B") + 1)
```

```predict
What will it do?

- Print 1
  - A missing count is 0, and 0 + 1 is 1.
- Stop with a KeyError
  - B is not a key.
- Stop with a TypeError
  - `.get()` gives None, and None + 1 is not allowed.
```

<details class="dl-answer"><summary>why</summary>

It raises a `TypeError`. `.get()` with no default gives `None`, and
`None + 1` has no meaning. The mistake is the missing default,
`.get("B", 0)`, and the error appears a step later, on the `+`.

</details>

## 20. From earlier: a test that asks the wrong thing

From *Designing and testing good functions* and *Sorting a list*.

```python exec
id: from-earlier-a-test-that-asks-the-wrong-thing-1
assert [3, 1, 2].sort() == [1, 2, 3]
print("passed")
```

```predict
What will it do?

- Print passed
  - The list sorted is [1, 2, 3].
- Stop with an AssertionError
  - `.sort()` gives back None.
```

<details class="dl-answer"><summary>why</summary>

It stops with an `AssertionError`. `.sort()` sorts its list and returns
`None`, and `None` is not `[1, 2, 3]`. The *test*{.term} fails because the mistake
is in the test itself. It meant `sorted([3, 1, 2])`.

</details>

## 21. From earlier: how many

From *Dictionaries: looking things up by name*.

```python exec
id: from-earlier-how-many-1
counts = {}
for letter in "HELLO":
    counts[letter] = counts.get(letter, 0) + 1
print(counts["L"])
```

```predict
type: number

What will it print?
```

<details class="dl-answer"><summary>why</summary>

The answer is 2. The loop counts each letter as it meets it, and there are two Ls.

</details>
