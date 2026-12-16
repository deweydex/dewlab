---
title: "From cells to a program"
year: "2026-2027"
version: 2026.11.30.1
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

How many rounds will someone play before they choose to quit?
We can write a game without knowing the answer. We need a way
to start another round and a way for the player to leave.

In the next cell, `while True` looks as though it will keep going
forever. Which line could let us reach `print(count)`?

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

The result is 3. Python reaches `break` on the third iteration
and leaves the nearest enclosing loop. Execution then continues
with `print(count)`.

We can decide whether to leave a loop using a condition inside
it, rather than only the one at its beginning. What would
happen if the condition were changed to `count == 0`? We can
work out why that loop would not finish without running it.

We’ll use that idea to make a menu, try a game and decide what
to change after someone plays it. Along the way, we’ll see how
two people can work on different parts of the same program.

## A loop that waits for quit

The function `input()` allows a person to supply text while a
program is running. In our cells, a text box appears after its
prompt. Pressing Enter submits the response as a string, even
when that response consists of digits.

We can use a response to choose between several operations.
The menu below offers three choices, each represented by
a string.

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

Imagine choosing 1 twice, entering a message each time, and then
choosing 2. What would the program display? What would happen
if we selected a number that was absent from the menu?

The loop maintains the count of messages between interactions.
Choosing 2 displays that count without changing it. Choosing 9
exits the loop, and the final line displays the goodbye message.
We can also interrupt a running cell using its **Stop** button.

This kind of structure is useful for games and other interactive
tools. Each iteration processes one request and makes the menu
available again.

### Your turn

Suppose we want a new operation in the menu: choice 3 should
display a message backwards. A person using our program needs
to be able to discover that choice as well as use it.

The starter below keeps choices 1 and 9 from the first menu.
Where would we need to add choice 3? We can try `NOON` and
`OTTER` as messages. Why might a test with just `NOON` let a
mistake slip through?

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

Can we find a sequence of responses that checks both the new
operation and an existing one, before quitting? We might keep
that sequence for the next version of the program.

## Asking until the answer makes sense

Imagine that the program asks for a number in a particular
range. The person using it could type a number outside that
range, a word, or nothing at all. We need some way to decide
whether their response represents a value the program can use.

The method `.isdecimal()` checks whether a string consists
of one or more decimal digits. Those may be digits in other
writing systems as well as 0 through 9. We can use that check
before calling `int()`, then compare the resulting integer
with the permitted range.

<div class="dl-world" data-world="secret-messages">

A Caesar cipher moves each letter a fixed number of places along
the alphabet. A shift of 3 takes A to D and wraps X round to A.
With 26 letters, why might the menu offer shifts from 1 to 25?

What do you expect the next cell to do if we try `seven`, then
`30`, then `7` at successive prompts?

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

</div>

<div class="dl-world" data-world="pixel-art">

Our picture is five rows high. We’ll let the player see the first
few rows, from just one row to the whole picture.

What do you expect the next cell to do if we try `seven`, then
`6`, then `3` at successive prompts?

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

</div>

Two conditions are connected using `and`. As we saw in
[Making decisions with if, elif and else](tutorial:making-decisions),
Python evaluates the second condition only if the first is true.
A response such as "seven" therefore never reaches the
conversion with `int()`.

If the converted number is in the range, `return` ends the
whole function, including its loop. Otherwise, a message
explains what the program expects and the loop asks again.

These examples are designed for short responses to a menu.
Exceptionally long strings of digits can still cause integer
conversion to fail. We will encounter situations where a
different kind of input needs a different rule.

### Your turn

How could we test our decision about a response without
asking somebody to type it every time?

We can give `first_valid(answers, low, high)` a list of short
strings in the order someone typed them. We’re looking for the
first string made entirely of decimal digits whose value is
between `low` and `high`, including both ends.

The function returns that value as an **integer**. For example,
`first_valid(["", "03", "4"], 1, 5)` should give us `3`.
If none of the responses qualifies, the function returns `None`.

The starter always returns `None`. Which examples will it already
pass? The separate test cell checks the upper end of the range.
What test could we add to check that we stop at the first valid answer?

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
The minus sign in `"-3"` and the decimal point in `"7.5"` both
make `.isdecimal()` return `False`. That suits our menu. What if
we wanted to allow a shift of −3 to move letters backwards? Would
changing `low` be enough?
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
Neither `"-3"` nor `"2.5"` consists entirely of digits. What about
`"0"` and `"6"`? Both pass the digit check. Which part of the
condition rules them out for this picture?
```

</div>

We can now test a whole list of responses without typing at a
prompt. Which part of the menu would we still need to try with
someone using the program?

## One place to start: main()

When Python executes a file, it runs the statements at the
top level in order. A definition creates a function; the
body of that function runs when the function is called.

As a program grows, we often collect its overall sequence of
operations in a function called `main()`. The name is a
convention, rather than a special Python instruction. It
provides a place where we can see how the smaller pieces
fit together.

<div class="dl-world" data-world="secret-messages">

In the next cell, `main()` runs the menu. It turns the message
into capitals and calls `ask_shift()` to get a number. The
function `encode()` shifts the letters A–Z along the alphabet,
leaving spaces and punctuation in place.

Suppose we choose 1, type `otter!` and ask for a shift of 3.
What do you expect to see? Which function decides what happens
to the exclamation mark?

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

The result is `RWWHU!`. We can check the first letter by
counting three places on from O. What happens if we choose
a menu option other than 1 or 9?

</div>

<div class="dl-world" data-world="pixel-art">

The following program lets somebody choose a *sprite*, a small
picture. A dictionary called `SPRITES` associates each name
with its rows. The function `top_part(rows, count)` joins
the first few rows into one string, using a line break
between them.

Suppose we choose 1, type `heart` and ask for three rows. Can
we sketch the output from the list in `SPRITES` before we run
the cell? Where does `heart` become the key `HEART`?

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

What if we type `star` instead? Will we still get a chance to
choose the number of rows? Which line decides?

</div>

Reading just `main()` gives us an overview of the
interaction. We can also examine the calculation independently
of that interaction. These are two different kinds of reading
that become increasingly useful in larger programs.

When we save a program as a Python file, we often place its
final call inside the following condition.

```python
if __name__ == "__main__":
    main()
```

Python sets the module's `__name__` to `"__main__"` when
we run the file directly. When another program imports the
module, its name is normally different. The condition makes
it possible to import the functions without starting the
menu.

For our interactive cells, we have called `main()` directly
so that choosing Run starts the program.

## Running it outside the page

A program that somebody else can use might be shared as a
Python file, such as `game.py`. Here are a few ways to run
that file.

- [Thonny](https://thonny.org) includes Python and an editor
  with a Run button.
- With [Python](https://www.python.org/downloads/) installed,
  a terminal opened in the file's directory can run the
  program using `python game.py` (or `python3 game.py` on
  systems where that is the Python command).
- The browser-based [Notebook](../compose/notebook.html)
  provides a place to keep and run Python files without
  installing another program.

If we wrote the program in the Notebook, **Settings** has a
**Keep a copy** section. The **.py** button saves a Python file.
**Load a .ipynb or .py** lets us open a copy in the Notebook.
The **Export a copy** button in this tutorial’s Notes panel saves
work on this page. A program written in the Notebook needs its
own copy.

Could someone else open the file, play a round and quit? Trying
the saved version gives us a chance to catch a missing function
or a menu that never starts.

Git provides a way of recording versions of our files.
Pushing the commits to GitHub can make them available to
other members of a team.
[Creating a GitHub account](tutorial:a-github-account)
introduces that service.

## Three releases of a small game

What is enough to make a first version of a game playable?
We can begin with a single complete interaction, and use
what we learn from it to develop the next version.

<div class="dl-world" data-world="secret-messages">

The game is *Codebreaker*. The computer encodes a word using
a secret shift, and the player tries to read it.

**Release 1: a single round.**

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

The word is fixed and the shift varies. This gives us a
working round, and also a design question. Does the player
have enough information to identify the original word?
A longer message, a small vocabulary or a clue about the
shift could make an interesting difference.

**Release 2: repeated rounds.** We can develop a game that
chooses from several words and keeps track of the player's
successes. The scoring rules and interaction are now
separate responsibilities.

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

The function `play_round(word)` returns a Boolean. Its
caller uses that result to decide whether to increase the
score. The expression `rounds % len(words)` selects words
in turn, returning to the beginning after the last one.

**Release 3: a version to develop.** Suppose a player has
tried the second release. What could we learn from their
experience? We might introduce a longer vocabulary,
select words using `random.choice(words)` or give the
player clues about possible decodings.

The encoding operation can be checked separately. For
example, `assert encode("ABC", 1) == "BCD"` examines a
particular shift, while
`assert encode(encode("OTTER", 5), 21) == "OTTER"`
checks a round trip.

</div>

<div class="dl-world" data-world="pixel-art">

The game is *Name the sprite*. The computer displays the
first few rows of a picture, and the player tries to name it.

**Release 1: a single round.**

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

The picture is fixed and the number of visible rows varies.
Could two different sprites begin with identical rows? If
they did, we would have an interesting question about the
rules of the game: how could a player distinguish them?

**Release 2: repeated rounds.** The next version has a
collection of sprites and keeps track of the player's score.
We can use the same picture transformation in each round.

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

The function `play_round(name)` returns a Boolean, and
`main()` uses that result to update the score. The
expression `rounds % len(names)` selects the next sprite,
wrapping around after the last one.

**Release 3: a version to develop.** A player who has used
the second release could help us decide which changes
would make the game more interesting. We might add a
larger collection of pictures, choose sprites using
`random.choice(names)`, or design a way to ask for a
further row when the visible rows are ambiguous.

The picture operation can be checked separately. For
example, `assert top_part(["#.", ".#", "##"], 2) == "#.\n.#"`
checks the result for two rows. A request for three rows
from a one-row sprite gives us another case to investigate.

</div>

In both worlds, the first two releases are runnable examples.
The third is a proposed direction for our own development.
We can retain the earlier versions, use docstrings to
communicate the responsibilities of our functions, and
record the changes and their reasons in a change log.

What happens to the score after a successful round, an
unsuccessful one and a request to display the score?
We can try that sequence as a manual test. A property we
would expect to hold throughout the interaction is that
the score never exceeds the number of completed rounds.

## Templates for a team

Imagine two people developing different pieces of the game.
One is working on the menu, and the other is developing the
rules for a round. How can they work independently and still
make their code fit together?

**An interface agreement** describes the relationship between
their pieces. They can agree what one function supplies and
what it receives in return.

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

What if the menu is ready before the round is playable? We can
try a temporary version of `play_round` that always returns
`True`, then one that always returns `False`. What score should
we see after each round? Which part of the game have we tested,
and what will we still need to check when we join the two pieces?

**A team charter** provides a place to record how we intend
to work together.

```
Our project, in one sentence:
Who is building which piece:
When we meet, and where we talk between meetings:
How we decide when we disagree:
How we ask for help and make it possible for others to help:
How we make sure everyone gets to design, implement and review code:
```

**A review checklist** offers a starting point for reading
one another's code. For each function, we could ask:

- [ ] Do the name and docstring communicate its purpose?
- [ ] Which inputs are supported, and what happens outside that range?
- [ ] Do the functions have clear responsibilities, or is there
  an operation that could be shared?
- [ ] Do the tests still pass after combining our work?

**A change log** records how each release developed. Here is
an example for our game.

<div class="dl-world" data-world="secret-messages">

```
Release 2, 14 November
- Added a menu, several rounds and a score.
- Kept the option to guess in lowercase.
- Known problem: the same three words, in the same order.
```

</div>

<div class="dl-world" data-world="pixel-art">

```
Release 2, 14 November
- Added a menu, several rounds and a score.
- Kept the option to guess in lowercase.
- Known problem: the same three sprites, in the same order.
```

</div>

The agreements and records can evolve as our understanding
of the problem changes. We can return to them when two pieces
of the program need to work together in a new way.

## Looking back

What difference did it make to separate the calculation
from the interaction? Which of the functions in our examples
could somebody reuse in a different program?

The final challenge has a menu with a way to quit. At the moment,
every other choice leads back to the menu. How could we make
choice `"1"` play a round while keeping other responses from
starting the game?

We might begin with one round that somebody else can try.
What would make them want another go? Their answer could help
us choose what to develop next.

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

The next page,
[Reviewing code and reflecting on your work](tutorial:critique-and-reflection),
explores how to learn from the program we have developed and
from the programs of our classmates.

## Where to read more

Sweigart, A. (2019). *Automate the Boring Stuff with Python*
(2nd ed.). No Starch Press. Free at
<https://automatetheboringstuff.com/>. Chapter 2 explores
control flow, and chapter 8 examines input validation.

Python Software Foundation. *The Python Tutorial*, section 6.1.1,
"Executing modules as scripts".
<https://docs.python.org/3/tutorial/modules.html#executing-modules-as-scripts>.
An explanation of the relationship between running a file and
importing its functions.
