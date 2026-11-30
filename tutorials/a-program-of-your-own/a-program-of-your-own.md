---
title: "A program of your own"
year: "2026-2027"
version: 2026.10.09.2
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  choosing-what-to-build:
    covers: [PDP-LO7]
  planning-before-you-code:
    covers: [PDP-LO6]
  release-1:
    covers: [PDP-LO7]
---

# A program of your own

<div class="dl-world" data-world="secret-messages">

Here is a complete *program*{.term} that uses the same function twice.
What will the second line of its output be?

```python exec
id: a-whole-program-1--secret-messages
def encode(message, shift):
    coded = ""
    for character in message:
        if "A" <= character <= "Z":
            position = ord(character) - ord("A")
            coded = coded + chr((position + shift) % 26 + ord("A"))
        else:
            coded = coded + character
    return coded

secret = encode("MEET ME AT NOON", 3)
print(secret)
print(encode(secret, -3))
```

```predict
type: choice

What will the second line be?

- MEET ME AT NOON
  - The second line shifts the coded message back by 3, the other way.
- PHHW PH DW QRRQ
  - This is the first line again. Does the second line use the same shift?
- SKKZ SK GZ TUUT
  - This shifts the coded message forward by 3 again. The second call uses -3.
```

The two calls use the same function but opposite shifts. The first takes
our original message and produces a coded one, and the second recovers
the original. The program brings together a function that does the work,
data (a message and a shift), and a few lines that use the function and
show the results.

We can use the second call as a test of the first: does encoding and
then decoding recover the message for any shift? This version shifts A
through Z and preserves other characters, including accented letters.

</div>

<div class="dl-world" data-world="pixel-art">

Here is a whole *program*{.term}. Before you run it, what do you think the
last row of the second picture will be?

```python exec
id: a-whole-program-1--pixel-art
def mirror(picture):
    mirrored = []
    for row in picture:
        flipped = ""
        for pixel in row:
            flipped = pixel + flipped
        mirrored.append(flipped)
    return mirrored

def show(picture):
    for row in picture:
        print(row)

letter = ["###..", "#.#..", "###..", "#...."]
mirrored = mirror(letter)
show(mirrored)
print()
show(mirror(mirrored))
```

```predict
type: choice

What will the last row of the second picture be?

- `#....`
  - The second picture is the mirror of a mirror. Where does each pixel end up?
- `....#`
  - This is the last row of the first picture. Does the second picture mirror it again?
- `.....`
  - Mirroring moves pixels from one side to the other. Does it remove any?
```

The second picture is the original again. The two functions have
separate responsibilities: `mirror` returns a new picture, and `show`
displays a picture. The last few lines combine them using a picture made
of rows of text. Could we use the same functions on a picture of your
own, and check that mirroring twice always recovers the original?

</div>

Functions, data and the code that connects them are enough to build a
useful program. Over the next week or two, we'll design and release a
first version of a program of your own choosing. The ideas from earlier
pages are available to use, alongside anything else you discover.

A successful first version has a purpose, gives us results we can check,
and offers something we can share with another person.

## Choosing what to build

A project can begin with something small enough to finish in an evening
and still have *room to grow*. Here are some possibilities for a first
version and directions we might take it afterwards.

<div class="dl-world" data-world="secret-messages">

**A cipher tool.** The first version codes and decodes one message with a
Caesar shift, like the program above. It has room to grow:

- a key of your own, kept in a *dictionary*{.term}, in place of a shift;
- small letters, spaces and punctuation handled on purpose;
- cracking a shift with no key, by counting letters;
- a keyword cipher, where each letter has its own shift, taken from a
  word the two spies share.

</div>

<div class="dl-world" data-world="pixel-art">

**A pixel-art maker.** The first version draws one picture from a list of
strings, with `#` and `.`, like the program above. It has room to grow:

- a palette dictionary, with more characters and more colours;
- functions that change a picture: turn it upside down, make its
  negative;
- a function that makes a picture twice as big, each pixel becoming a
  2 × 2 square;
- a picture made by a rule, such as a checkerboard, a border or a circle.

</div>

**Something of your own.** It could be a tool for a thing you do by hand,
a small quiz or game, or a program that answers a question you have. A few questions help us explore its scope:

- Who would use the first version, and what would they be able to do?
- What is the smallest example of a useful result?
- Which parts could we build using what we already know, and which would
  require investigation?

A project involving a login, an external service or an unfamiliar library
may be worth exploring. Could the first version work with sample data or
local files instead, so that we can investigate the interesting part
before adding those dependencies?

## Planning before you code

A plan gives us something to test against as our code develops. As in
[Algorithms, pseudocode and your first Python](tutorial:first-steps), we
can describe the steps in plain English, identify the functions we need,
and consider what each takes in and returns. The plan can change as we
learn more about the problem.

<div class="dl-world" data-world="secret-messages">

`encode` above takes a message and a shift, and returns the coded message.
Its plan, one step per line, could be:

```
1. Start with an empty coded message.
2. For each character in the message:
   a. If it is between A and Z, shift it, wrapping around the alphabet.
      Otherwise, keep the character as it is.
   b. Add the resulting character to the coded message.
3. Return the coded message after all characters have been processed.
```

</div>

<div class="dl-world" data-world="pixel-art">

`mirror` above takes a picture, and returns the mirrored picture. Its plan,
one step per line, could be:

```
1. Start with an empty list of mirrored rows.
2. For each row in the picture:
   a. Begin with an empty flipped row.
   b. For each pixel in the row, put it at the front of the flipped row.
   c. Add the flipped row to the list.
3. Return the list after all rows have been processed.
```

</div>

When we identify the inputs and expected outputs, each function becomes
something we can test independently. What is one small example with a
result we already know? Are there any inputs our function won't support?
The next cell gives us space to work on those decisions.

```python exec
id: planning-before-you-code-1
# My program:
# What its first version does, in one sentence:
#
# The plan, one step per line:
#
# The functions it needs, and what goes in and comes out of each:
#
```

The Notebook offers more space for a program that grows beyond a few
cells. This starter opens there with space for your plan and functions:

```python challenge
# Name:
# Version 1, and the date:
# What it does, in one sentence:


# For each function: what goes in, and what comes out.
```

## Release 1

A *release* is a version of your program that somebody else can use.
Release 1 is a small but complete version of the idea you have chosen.
The following checklist offers a way to see whether it is ready to share.

- [ ] it runs from the top in a fresh session, with no errors;
- [ ] it does one thing a person could use, however small;
- [ ] a *comment*{.term} at the top gives its name, a version number and the date;
- [ ] each function's name says what it does, and a comment under its
  `def` line says what goes in and what comes out;
- [ ] you have tried at least three inputs with known expected results,
  including a boundary case, and recorded what happened;
- [ ] somebody else has tried the program using the instructions you
  provide, and you have gathered feedback about their experience;
- [ ] you have kept a copy of it before you change it for Release 2. On
  this page, **Export a copy**, in the Notes panel, does that.

Keeping Release 1 gives us a reference point. When we develop Release 2,
we can rerun the original tests alongside new ones to check whether the
behaviour we intended to preserve still works.

## Looking back

The **Your notes** area in the **Notes** panel is a place to record what
we learn while building and sharing the first version. These questions
can help us reflect on the work:

- What did you plan that you did not build? What did you build that you
  had not planned?
- Where did you get stuck, and what helped you continue: a hint, an
  earlier page, a person, or a break?
- Which part of the code best communicates its purpose? Which would you
  revisit, and what would you change?
- When somebody else ran it, what did they do that you did not expect?
- What would Release 2 add, and what is the smallest version of that?

The next page, [Searching a list: linear and binary search](tutorial:finding-things),
looks at a question every program meets at some point: how to find one
thing among many, and how long it takes.

## Where to read more

Downey, A. B. (2015). *Think Python: How to Think Like a Computer Scientist*
(2nd ed.). Green Tea Press. Free at <https://greenteapress.com/wp/think-python-2e/>.
Chapter 4 is a case study in designing functions and developing a program
in small steps.

<div class="dl-world" data-world="secret-messages">

Singh, S. (1999). *The Code Book: The Secret History of Codes and
Codebreaking*. Fourth Estate. Chapters 1 and 2 are full of ciphers a
cipher tool could grow into, including the keyword cipher above.

</div>

<div class="dl-world" data-world="pixel-art">

Ben Eater. *The world's worst video card?*
<https://www.youtube.com/watch?v=l7rce6IQDWs>. He builds a screen that
draws pictures from numbers kept in memory. It shows what a pixel-art
maker is doing, one level down. The video is about 33 minutes long.

</div>

DevDuck (2020). *When is it Time to Move On from a Personal Project?*
<https://www.youtube.com/watch?v=4f3Ss5n7SRQ>. A developer talks about
losing the will to work on a project he started. He covers creative
blocks, burnout, and what to do about them. The video is about seven
minutes long.
