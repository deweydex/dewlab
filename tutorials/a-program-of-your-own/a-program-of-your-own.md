---
title: "A program of your own"
year: "2026-2027"
version: 2026.12.16.1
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

Imagine sending somebody a message that they can read only if they know
the shift you used. This little *program*{.term} both encodes a message
and tries to recover it. What will the second line of output be?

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

The two calls use the same function with opposite shifts. We recover
the original message by supplying the result of the first call to the
second. This also gives us a way to test an encoder: if we encode and
decode a message, we should get the same message back.

There is room to investigate that property with other messages and
shifts. Our function shifts the letters A through Z and preserves
everything else, including accented letters. Would you keep those
rules if you were making a cipher tool for somebody else?

</div>

<div class="dl-world" data-world="pixel-art">

The letter P in this small picture is represented by four strings.
Our *program*{.term} reflects the picture from left to right, then
reflects the result again. What will the last row of the second
picture be?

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

Reflecting twice recovers the original picture. We can use that property
to test our transformation with any picture we invent. Notice the two
separate functions: `mirror` produces a new picture, and `show`
displays one. A program with other transformations could reuse
`show` without changing it.

What picture or transformation would you like to try with these tools?
That question might become the starting point for your own program.

</div>

The example brings together ideas we have met separately: a
representation of data, functions that work with that representation
and a few lines that combine the functions into a useful operation.
We now have enough to begin designing programs that answer questions
of our own.

Over the next week or two, we'll work towards a first release of a
program. You can draw on the earlier tutorials and explore other tools
and ideas as the project develops.

## Choosing what to build

What might you enjoy investigating or making? A first version can be
quite small while offering several interesting directions to explore.

<div class="dl-world" data-world="secret-messages">

**A cipher tool.** Our opening program could become a way for two people
to exchange puzzles. A first version might encode one message and
recover it given the shift. Other possibilities include:

- exchanging messages using a substitution key stored in a
  *dictionary*{.term};
- designing a puzzle that another person can solve by inspecting
  patterns or counting letters;
- exploring a keyword cipher in which the shift changes from letter
  to letter according to a shared word.

What information should be available to each person? How might somebody
tell whether a proposed decoding is the one they were looking for?

</div>

<div class="dl-world" data-world="pixel-art">

**A pixel-art maker.** A first version might take a picture represented
as strings and offer one way of changing it. The same representation
opens up other possibilities:

- a palette dictionary with more characters and colours;
- transformations such as reflection, inversion or scaling;
- pictures generated by a mathematical rule, perhaps a border,
  checkerboard or a circle;
- combining two pictures, deciding what happens where they overlap.

What would somebody need in order to create a picture of their own?
How might we let them combine two or more of these operations?

</div>

**Something of your own.** Perhaps there is a game you would like to
invent, a calculation you do repeatedly, a dataset you want to explore
or a question that a program could help you answer. Here are three
questions that can help shape that idea:

1. Who might use the first version, and for what purpose?
2. What is an example of a useful input and the result they would want?
3. Which part of the idea interests you enough to spend time exploring?

The answers may suggest a small first version. If your idea involves
a login, another service or a new library, you might be able to explore
the central calculation first using a few examples of your own data.
We can add the other pieces as we learn what the program needs.

## Planning before you code

A plan helps us express a problem in terms of things we can investigate.
We first met this idea in
[Algorithms, pseudocode and your first Python](tutorial:first-steps).
For a larger program, planning also gives us an opportunity to decide
where one function's responsibility ends and another's begins.

<div class="dl-world" data-world="secret-messages">

The `encode` function takes a message and a shift and returns the
transformed message. We can describe its algorithm independently of
Python's syntax:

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

The `mirror` function takes a picture and returns a new picture.
Here is one way of describing that transformation before choosing
the Python statements:

```
1. Start with an empty list of mirrored rows.
2. For each row in the picture:
   a. Begin with an empty flipped row.
   b. For each pixel in the row, put it at the front of the flipped row.
   c. Add the flipped row to the list.
3. Return the list after all rows have been processed.
```

</div>

Notice that we can consider a function's input and expected output
before implementing it. That lets us invent small examples to test
our approach. The plan itself can change: a first attempt might
reveal that we need another function, or that a different way of
representing the data would simplify several operations.

The next cell offers a place to describe your program, sketch an
algorithm and consider which functions it might need.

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

The Notebook provides more room to develop the program beyond a few
cells. The starter below opens there. Alongside the code, you might
keep examples of inputs and expected results, or a note of a question
you are investigating.

```python challenge
# Name:
# Version 1, and the date:
# What it does, in one sentence:


# For each function: what goes in, and what comes out.
```

## Release 1

A *release* is a version of a program that somebody else can use.
Our first release gives us something we can share, investigate and
develop further. The following checklist can help us prepare that release.

- [ ] The program runs from the beginning in a fresh session.
- [ ] The program performs the useful operation described in our plan.
- [ ] A *comment*{.term} at the top identifies the program, its version
  and date.
- [ ] The names and explanations of the functions communicate their
  purpose, inputs and outputs.
- [ ] We have recorded at least three examples with expected results,
  including a boundary case.
- [ ] Somebody else has tried the program and we have gathered feedback
  about their experience.
- [ ] We’ve saved a copy of the program and checked that we can open it
  again.

If we wrote the program in the Notebook, we can open **Settings** and
choose **.py** under **Keep a copy**. To try the saved file, we can use
**Load a .ipynb or .py** in the Notebook. **Export a copy** in this
page’s Notes panel saves our tutorial work. It leaves out the program
we wrote in the Notebook.

A copy of this version and its tests provides a reference point for
Release 2. When we add something, we can investigate both the new
behaviour and the behaviour we intended to retain.

## Looking back

What have you learned about the problem by trying to solve it?

The **Your notes** area in the **Notes** panel offers a place to record
a few observations. Perhaps an example exposed an assumption, a
function turned out to be useful in two different places, or somebody
used the program in a way you had not anticipated. Is there a part of
the code or an earlier plan that helps explain what you discovered?

Our next tutorial,
[Searching a list: linear and binary search](tutorial:finding-things),
explores how to find something among many values. As we encounter
new algorithms, we can also return to our own program and consider
whether any of them would help us extend it.

## Where to read more

Downey, A. B. (2015). *Think Python: How to Think Like a Computer Scientist*
(2nd ed.). Green Tea Press. Free at <https://greenteapress.com/wp/think-python-2e/>.
Chapter 4 develops a program through functions and successive designs.

<div class="dl-world" data-world="secret-messages">

Singh, S. (1999). *The Code Book: The Secret History of Codes and
Codebreaking*. Fourth Estate. The first two chapters introduce ciphers
that could become the subject of your own program.

</div>

<div class="dl-world" data-world="pixel-art">

Ben Eater. *The world's worst video card?*
<https://www.youtube.com/watch?v=l7rce6IQDWs>. He builds a circuit that
generates video signals using numbers stored in memory. We can see
how a representation of pixels becomes a picture on a screen. The
video is about 33 minutes long.

</div>

DevDuck (2020). *When is it Time to Move On from a Personal Project?*
<https://www.youtube.com/watch?v=4f3Ss5n7SRQ>. A developer reflects on
the experience of working on a creative project, including what might
happen when our interest in it changes. The video is about seven
minutes long.
