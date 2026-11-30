---
title: "From cells to a program"
year: "2026-2027"
version: 2026.10.09.2
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  a-loop-that-waits-for-quit:
    covers: [PDP-LO6]
  asking-until-the-answer-makes-sense:
    covers: [PDP-LO7]
  one-place-to-start-main:
    covers: [PDP-LO8, PDP-LO11]
  running-it-outside-the-page:
    covers: [PDP-LO7]
  three-releases-of-a-small-game:
    covers: [PDP-LO12]
  templates-for-a-team:
    covers: [PDP-LO12]
---

# From cells to a program

How could we stop a loop from inside its own body? In the next cell, what value will `count` have when Python reaches `break`?

```python exec
id: a-loop-that-stops-itself-1
count = 0
while True:
    count = count + 1
    if count == 3:
        break
print(count)
```

```predict
type: number

What will it print?
```

The result is 3. The condition `True` remains true on every iteration;
`break` exits the nearest enclosing loop. Here the program then continues
with `print(count)`. What would happen if the condition inside the loop
were changed to `count == 0`? We can reason about that change without
running a loop that would never end.

So far, our cells have offered a place to try out individual ideas. Now
we'll combine them into an interactive program that somebody else can run.
A menu allows the person using it to choose an operation, repeat it or
quit, and the program can respond to unexpected input.

We'll develop these ideas through small working versions of a game,
then consider how a team could agree on and test its individual pieces.

## A loop that waits for quit

`input("Choose: ")` displays a prompt and waits for a response. When a
cell calls `input()`, a text box appears after the prompt; pressing
Enter submits the response as a string, even if it contains digits.

The next cell offers three choices. Could we predict the value of
`count` after shouting twice and choosing option 2? What happens if
we choose something that isn't on the menu?

```python exec
id: a-loop-that-waits-for-quit-1
count = 0

while True:
    print("1: shout a message   2: count the messages   9: quit")
    choice = input("Choose: ")
    if choice == "9":
        break
    elif choice == "1":
        message = input("Message: ")
        print(message.upper() + "!")
        count = count + 1
    elif choice == "2":
        print("Messages so far:", count)
    else:
        print("There is no choice", choice)
print("Goodbye.")
```

The menu repeats until choice `9` reaches `break`. The cell's **Stop**
button can also interrupt a running cell. This structure is one way of
organising an interactive program: each iteration processes a request
and then offers another choice. Other interfaces, such as graphical
applications, may organise their interaction differently.

### Your turn

Could we extend this smaller menu with a third operation, reversing a
message? Someone trying the program should be able to discover choice
`3` from the menu. `NOON` and `OTTER` offer contrasting tests: a word
that is unchanged by reversal and one that changes. What other input
would help test the operation?

```python exec
id: your-turn-1
while True:
    print("1: shout a message   9: quit")
    choice = input("Choose: ")
    if choice == "9":
        break
    elif choice == "1":
        message = input("Message: ")
        print(message.upper() + "!")
    else:
        print("There is no choice", choice)
print("Goodbye.")
```

```hint
Another `elif`, before the `else`. It asks for the message the same way
choice 1 does. A slice with a step of -1, `[::-1]`, gives a string
backwards.
```

```solution
while True:
    print("1: shout a message   3: backwards   9: quit")
    choice = input("Choose: ")
    if choice == "9":
        break
    elif choice == "1":
        message = input("Message: ")
        print(message.upper() + "!")
    elif choice == "3":
        message = input("Message: ")
        print(message[::-1])
    else:
        print("There is no choice", choice)
print("Goodbye.")
---
NOON stays NOON, and OTTER becomes RETTO. The menu line needs changing
too, or nobody knows choice 3 is there.
```

```typed
3
NOON
3
OTTER
9
```

## Asking until the answer makes sense

An interactive program needs to decide which responses it can use.
For a whole number in a specified range, we might check both the form
of the response and its value. When a response is unsuitable, an
explanation of the expected input gives the person a way to try again.
Here `.isdecimal()` recognises non-empty strings of decimal digits,
including decimal digits in other writing systems.

<div class="dl-world" data-world="secret-messages">

The next cell asks for a Caesar shift between 1 and 25. The sequence
`seven`, `30`, `7` gives us three different responses to investigate.
Which ones should reach the return statement?

```python exec
id: asking-until-the-answer-makes-sense-1--secret-messages
def ask_shift():
    """Keep asking until the answer is a whole number from 1 to 25."""
    while True:
        text = input("Shift, 1 to 25: ")
        if text.isdecimal() and 1 <= int(text) <= 25:
            return int(text)
        print("Please type a whole number from 1 to 25.")

print("Shift:", ask_shift())
```

A successful response reaches `return`, ending the function and its
loop. The `and` short-circuits, as in
[Making decisions with if, elif and else](tutorial:making-decisions):
Python evaluates `int(text)` only after the decimal-digit check succeeds.
For exceptionally long input, integer conversion can still fail; these
examples focus on ordinary short menu responses.

</div>

<div class="dl-world" data-world="pixel-art">

The next cell asks how many rows of a picture to show, from 1 to 5.
The responses `seven`, `6`, `3` let us investigate both the form of the
input and its numeric range. Which one should the function return?

```python exec
id: asking-until-the-answer-makes-sense-1--pixel-art
def ask_rows():
    """Keep asking until the answer is a whole number from 1 to 5."""
    while True:
        text = input("Rows to show, 1 to 5: ")
        if text.isdecimal() and 1 <= int(text) <= 5:
            return int(text)
        print("Please type a whole number from 1 to 5.")

print("Rows:", ask_rows())
```

A successful response reaches `return`, ending the function and its
loop. The `and` short-circuits, as in
[Making decisions with if, elif and else](tutorial:making-decisions):
Python evaluates `int(text)` only after the decimal-digit check succeeds.
For exceptionally long input, integer conversion can still fail; these
examples focus on ordinary short menu responses.

</div>

### Your turn

We can separate the decision about an answer from the interaction with
a person. Could we write `first_valid(answers, low, high)` to return the
first string of decimal digits whose integer value is in the inclusive
range from `low` to `high`, or `None` if no answer qualifies?

The list represents a sequence of attempted responses. We can test
whether the function accepts both endpoints, skips unsuitable answers,
and stops at the first valid answer even if more follow.

<div class="dl-world" data-world="secret-messages">

```python exec
id: your-turn-2--secret-messages
def first_valid(answers, low, high):
    return None
```

```inputs
guess: yes
first_valid(["seven", "30", "7"], 1, 25)
first_valid(["0", "1"], 1, 25)
first_valid(["-3", "7.5"], 1, 25)
first_valid([], 1, 25)
```

```python exec
id: your-turn-2-tests--secret-messages
tests: your-turn-2--secret-messages
assert first_valid(["25"], 1, 25) == 25
```

```solution
def first_valid(answers, low, high):
    """The first answer that is a whole number from low to high, or None."""
    for text in answers:
        if text.isdecimal() and low <= int(text) <= high:
            return int(text)
    return None
---
`"-3"` and `"7.5"` are not all digits, so neither counts: `.isdecimal()`
says no to a minus sign and to a point. That suits a shift. For a
temperature, a minus sign would have to count. Keeping the deciding in its own
function is what lets a test check it with no person typing.
```

</div>

<div class="dl-world" data-world="pixel-art">

```python exec
id: your-turn-2--pixel-art
def first_valid(answers, low, high):
    return None
```

```inputs
guess: yes
first_valid(["big", "9", "3"], 1, 5)
first_valid(["0", "1"], 1, 5)
first_valid(["-3", "2.5"], 1, 5)
first_valid([], 1, 5)
```

```python exec
id: your-turn-2-tests--pixel-art
tests: your-turn-2--pixel-art
assert first_valid(["5"], 1, 5) == 5
```

```solution
def first_valid(answers, low, high):
    """The first answer that is a whole number from low to high, or None."""
    for text in answers:
        if text.isdecimal() and low <= int(text) <= high:
            return int(text)
    return None
---
`"-3"` and `"2.5"` are not all digits, so neither counts: `.isdecimal()`
says no to a minus sign and to a point. That suits a number of rows. For a
temperature, a minus sign would have to count. Keeping the deciding in its own
function is what lets a test check it with no person typing.
```

</div>

## One place to start: main()

When Python executes a file, it begins with the top-level statements;
function bodies run when called. A `main()` function is a common way
to organise the high-level steps of a program while leaving individual
operations in separate functions. This gives us a place to see how the
pieces fit together.

<div class="dl-world" data-world="secret-messages">

This program encodes messages. The menu converts the message to uppercase;
`encode(message, shift)` shifts A through Z and preserves other characters.
`ask_shift()` obtains the shift, and `main()` combines the operations.
One possible interaction is choice `1`, message `otter`, shift `3`, then
choice `9`. We expect `RWWHU` before the goodbye message. How could we
check that the encoding function works independently of the menu?

```python exec
id: one-place-to-start-main-1--secret-messages
def encode(message, shift):
    """Give back message with each A–Z letter moved shift places along."""
    coded = ""
    for character in message:
        if "A" <= character <= "Z":
            position = ord(character) - ord("A")
            coded = coded + chr((position + shift) % 26 + ord("A"))
        else:
            coded = coded + character
    return coded

def ask_shift():
    """Keep asking until the answer is a whole number from 1 to 25."""
    while True:
        text = input("Shift, 1 to 25: ")
        if text.isdecimal() and 1 <= int(text) <= 25:
            return int(text)
        print("Please type a whole number from 1 to 25.")

def main():
    """Code messages until the person chooses to quit."""
    while True:
        choice = input("1: code a message   9: quit   Choose: ")
        if choice == "9":
            break
        if choice == "1":
            message = input("Message: ").upper()
            shift = ask_shift()
            print(encode(message, shift))
    print("Goodbye.")

main()
```

</div>

<div class="dl-world" data-world="pixel-art">

This program shows the top of a *sprite*: a small picture drawn with
`#` for a filled square and `.` for an empty one. `SPRITES` holds three of
them, each a list of five rows. `top_part(rows, count)` joins the first
`count` rows into one block of text, with a line break between the rows.
`ask_rows()` obtains the requested count and `main()` combines the
operations. One possible interaction is choice `1`, sprite `heart`,
count `3`, then choice `9`. What should be displayed if we request an
unknown sprite? Which functions could we test without the menu?

```python exec
id: one-place-to-start-main-1--pixel-art
SPRITES = {
    "HEART": [".#.#.", "#####", "#####", ".###.", "..#.."],
    "TREE": ["..#..", ".###.", "#####", "..#..", "..#.."],
    "FLAG": ["####.", "#####", "#....", "#....", "#...."],
}

def top_part(rows, count):
    """Give back the first count rows of a picture, as one block of text."""
    return "\n".join(rows[:count])

def ask_rows():
    """Keep asking until the answer is a whole number from 1 to 5."""
    while True:
        text = input("Rows to show, 1 to 5: ")
        if text.isdecimal() and 1 <= int(text) <= 5:
            return int(text)
        print("Please type a whole number from 1 to 5.")

def main():
    """Show the top of a sprite until the person chooses to quit."""
    while True:
        choice = input("1: show a sprite   9: quit   Choose: ")
        if choice == "9":
            break
        if choice == "1":
            name = input("Sprite (HEART, TREE or FLAG): ").upper()
            if name in SPRITES:
                print(top_part(SPRITES[name], ask_rows()))
            else:
                print("There is no sprite", name)
    print("Goodbye.")

main()
```

</div>

Reading `main()` gives us an overview of the interaction, with the
calculations and validation in separate functions. In a Python file,
we commonly use a guard around the call:

```python
if __name__ == "__main__":
    main()
```

`__name__` is `"__main__"` when the file is run as a program, and
something else when another program borrows its functions with `import`.
So the file can be both: a program to run, and a toolkit to borrow from,
without the menu starting uninvited. The cells above call `main()` directly so we can start the interaction
using Run.

## Running it outside the page

We can also share the program as a Python file. One way to run it on
your own computer is:

1. Install Python from <https://www.python.org/downloads/>, or install
   Thonny, <https://thonny.org>, which comes with Python and a simple
   editor, and suits a first program well.
2. Copy your program into a file ending in `.py`, such as `game.py`.
3. Run it: Thonny's Run button, or `python game.py` in a terminal.
   `input()` waits for you there, as it did on this page.

Without installing anything, the [Notebook](../compose/notebook.html) runs
Python in the browser, and keeps files. `input()` waits for typing there
too.

To share the file, send it, or keep it on GitHub, the way the web-authoring
pages do. [Creating a GitHub account](tutorial:a-github-account) shows
how to make one. Git records committed versions of files; pushing those commits to GitHub
makes the history available to collaborators. A release can identify a
particular tested version.

## Three releases of a small game

Here is a small game built the way a team would build it: three releases,
each one something a person could use.

<div class="dl-world" data-world="secret-messages">

The game is *Codebreaker*: the computer codes a word with a secret shift,
and the player tries to read it.

**Release 1: one playable round.** The word is fixed in the code, the
shift varies, and the program checks one answer.

```python exec
id: three-releases-of-a-small-game-1--secret-messages
import random

def encode(message, shift):
    coded = ""
    for character in message:
        if "A" <= character <= "Z":
            position = ord(character) - ord("A")
            coded = coded + chr((position + shift) % 26 + ord("A"))
        else:
            coded = coded + character
    return coded

word = "OTTER"
shift = random.randint(1, 25)
print("Decode this:", encode(word, shift))
guess = input("Your answer: ").upper()
if guess == word:
    print("Yes!")
else:
    print("No: it was", word)
```

We now have a small complete interaction to test and share. Could a
player recover the word from the coded message alone? What might make
the round more interesting without changing how encoding works?

**Release 2: several rounds and a score.** The menu allows repeated
play and normalises guesses to uppercase, so `otter` counts.

```python exec
id: three-releases-of-a-small-game-2--secret-messages
import random

def encode(message, shift):
    coded = ""
    for character in message:
        if "A" <= character <= "Z":
            position = ord(character) - ord("A")
            coded = coded + chr((position + shift) % 26 + ord("A"))
        else:
            coded = coded + character
    return coded

def play_round(word):
    """Play one round with word. Give back True if the player read it."""
    shift = random.randint(1, 25)
    print("Decode this:", encode(word, shift))
    guess = input("Your answer: ").upper()
    if guess == word:
        print("Yes!")
        return True
    print("No: it was", word)
    return False

def main():
    words = ["OTTER", "HERON", "BADGER"]
    rounds = 0
    score = 0
    while True:
        choice = input("1: play   2: score   9: quit   Choose: ")
        if choice == "9":
            break
        elif choice == "1":
            word = words[rounds % len(words)]
            rounds = rounds + 1
            if play_round(word):
                score = score + 1
        elif choice == "2":
            print("You have read", score, "of", rounds)
        else:
            print("There is no choice", choice)
    print("Goodbye.")

main()
```

`words[rounds % len(words)]` takes the words in turn, and goes back to
the first after the last. This uses the remainder again, like the hours
on a clock.

**Release 3: preparing to share.** We could now develop and test the
following improvements:

- a docstring on every function, saying what goes in and what comes out;
- tests for the parts that can be tested without typing, such as
  `assert encode("ABC", 1) == "BCD"` and
  `assert encode(encode("OTTER", 5), 21) == "OTTER"`;
- a word chosen at random from a longer list, with `random.choice(words)`;
- a change log, saying what each release changed.

</div>

<div class="dl-world" data-world="pixel-art">

The game is *Name the sprite*: the computer shows the top rows of a
sprite, and the player tries to name it.

**Release 1: one playable round.** The sprite is fixed in the code, the
number of visible rows varies, and the program checks one answer.

```python exec
id: three-releases-of-a-small-game-1--pixel-art
import random

def top_part(rows, count):
    return "\n".join(rows[:count])

sprite = [".#.#.", "#####", "#####", ".###.", "..#.."]
name = "HEART"
rows_shown = random.randint(2, 4)
print("Name this sprite:")
print(top_part(sprite, rows_shown))
guess = input("Your answer: ").upper()
if guess == name:
    print("Yes!")
else:
    print("No: it was", name)
```

We now have a small complete interaction to test and share. Could the
top rows of two different sprites be identical? If so, how might we
make a round fair to the player?

**Release 2: several rounds and a score.** The menu allows repeated
play and normalises guesses to uppercase, so `heart` counts.

```python exec
id: three-releases-of-a-small-game-2--pixel-art
import random

SPRITES = {
    "HEART": [".#.#.", "#####", "#####", ".###.", "..#.."],
    "TREE": ["..#..", ".###.", "#####", "..#..", "..#.."],
    "FLAG": ["####.", "#####", "#....", "#....", "#...."],
}

def top_part(rows, count):
    return "\n".join(rows[:count])

def play_round(name):
    """Play one round with the sprite called name. Give back True if the player named it."""
    rows_shown = random.randint(2, 4)
    print("Name this sprite:")
    print(top_part(SPRITES[name], rows_shown))
    guess = input("Your answer: ").upper()
    if guess == name:
        print("Yes!")
        return True
    print("No: it was", name)
    return False

def main():
    names = ["HEART", "TREE", "FLAG"]
    rounds = 0
    score = 0
    while True:
        choice = input("1: play   2: score   9: quit   Choose: ")
        if choice == "9":
            break
        elif choice == "1":
            name = names[rounds % len(names)]
            rounds = rounds + 1
            if play_round(name):
                score = score + 1
        elif choice == "2":
            print("You have named", score, "of", rounds)
        else:
            print("There is no choice", choice)
    print("Goodbye.")

main()
```

`names[rounds % len(names)]` takes the sprites in turn, and goes back to
the first after the last. This uses the remainder again, like the hours
on a clock.

**Release 3: preparing to share.** We could now develop and test the
following improvements:

- a docstring on every function, saying what goes in and what comes out;
- tests for the parts that can be tested without typing, such as
  `assert top_part(["#.", ".#", "##"], 2) == "#.\n.#"` and
  `assert top_part(["#."], 3) == "#."`;
- a sprite chosen at random from a longer list, with
  `random.choice(names)`;
- a change log, saying what each release changed.

</div>

The first two releases are runnable examples. Release 3 is a proposed
set of improvements for us to implement and test. For both games, what
would a short manual test of the menu look like? We might play one
successful round, one unsuccessful round, inspect the score and quit.
The score should never exceed the number of completed rounds.

## Templates for a team

The templates below can help a team make its decisions visible. A shared
document or a file alongside the code gives everyone a place to revisit
those decisions as the project develops.

**An interface agreement** describes how separately developed pieces
will work together. Could two team members agree on a function's
inputs, result and side effects before implementing their own pieces?

<div class="dl-world" data-world="secret-messages">

```
Function:     play_round(word)
Written by:   ...
Called by:    main(), written by ...
Takes:        word, a string in capitals
Gives back:   True if the player read it, False if not
Prints:       the coded word, and whether the answer was right
```

</div>

<div class="dl-world" data-world="pixel-art">

```
Function:     play_round(name)
Written by:   ...
Called by:    main(), written by ...
Takes:        name, a string in capitals, a key of SPRITES
Gives back:   True if the player named the sprite, False if not
Prints:       the top rows of the sprite, and whether the answer was right
```

</div>

**A team charter**, agreed in the first meeting:

```
Our project, in one sentence:
Who is building which piece:
When we meet, and where we talk between meetings:
How we decide when we disagree:
How we ask for help and make it possible for others to help:
How we make sure everyone gets to design, implement and review code:
```

**A review checklist**, for reading each other's code before a release:

- [ ] Can I tell what each function does from its name and docstring?
- [ ] What does it do with an empty list, a zero, or a word where a number
  was expected?
- [ ] Have we written the same thing twice, in two places?
- [ ] Does every test still pass?

**A change log**, one entry for each release:

<div class="dl-world" data-world="secret-messages">

```
Release 2, 14 November
- Added a menu, several rounds and a score.
- Guesses in small letters now count.
- Known problem: the same three words, in the same order.
```

</div>

<div class="dl-world" data-world="pixel-art">

```
Release 2, 14 November
- Added a menu, several rounds and a score.
- Guesses in small letters now count.
- Known problem: the same three sprites, in the same order.
```

</div>

## Looking back

Which decisions belong to the interaction, and which belong to the
functions that calculate results? How would you demonstrate that a
part of the program works without running its whole menu?

A challenge: could we build a small first release of a game of your
own choosing? The starter provides a menu; your program needs a playable
round, a way to quit and a clear rule for checking the answer. What
would somebody else need to know to test the release?

```python challenge
def main():
    while True:
        choice = input("1: play   9: quit   Choose: ")
        if choice == "9":
            break
        # Your game's one round goes here.
    print("Goodbye.")

main()
```

The next page, [Reviewing code and reflecting on your work](tutorial:critique-and-reflection),
turns to reading code: your own program, and somebody else's.

## Where to read more

These resources explore interactive programs and organising Python modules.

Sweigart, A. (2019). *Automate the Boring Stuff with Python* (2nd ed.). No
Starch Press. Free at <https://automatetheboringstuff.com/>. Chapter 2 has
`while True`, `break` and `input()`, run on your own computer, and chapter
8 is about checking what a person types.

Python Software Foundation. *The Python Tutorial*, section 6.1.1,
"Executing modules as scripts".
<https://docs.python.org/3/tutorial/modules.html#executing-modules-as-scripts>.
This section explains what `if __name__ == "__main__":` is for, in the
official words.
