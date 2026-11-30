---
title: "Dictionaries: looking things up by name"
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  making-a-dictionary:
    touches: [PDP-LO4]
---

# Dictionaries: looking things up by name

Here is a small phrasebook, kept as a dictionary. Each Irish word is
joined to its English word. What will the cell print?

```python exec
id: a-phrasebook-1
phrasebook = {"madra": "dog", "capall": "horse", "bó": "cow", "uan": "lamb"}
print(phrasebook["madra"], phrasebook["bó"], phrasebook["capall"])
```

```predict
What will it print?

- dog cow horse
  - Each Irish word is looked up, and its English word comes back.
- madra bó capall
  - The three words are printed as they are.
- An error
  - A dictionary is looked up by position, like a list.
```

The output is `dog cow horse`. With a *list*{.term}, we select an element
by its position. A dictionary lets us select a value by a key we choose,
here an Irish word. Notice that the order of the requested words in the
`print()` call determines the output, not their order in the dictionary.

We'll use that distinction to build lookup tables and count things whose
names we may not know in advance.

## Making a dictionary

A *dictionary* is a collection of pairs. Each pair joins a *key*, the name
we look something up by, to a *value*, what is stored under that key. We
write a dictionary like this:

- curly brackets, `{` and `}`, surround the whole dictionary;
- a colon, `:`, joins each key to its value;
- commas go between the pairs.

```python exec
id: making-a-dictionary-1
sizes = {"S": "small", "M": "medium", "L": "large"}
print(sizes)
print(sizes["M"])
print(len(sizes))
```

The expression `sizes["M"]` looks up the value associated with `"M"`.
The square brackets are familiar from a list *index*{.term}, but here
we supply a key rather than a position. `len(sizes)` counts the pairs.
The single quotes in the displayed dictionary represent the same strings
we wrote with double quotes.

The name comes from a paper dictionary. You look up a word, and find its
meaning beside it. Each key appears only once in a dictionary, but two keys
can share a value. Values can themselves be collections, including lists
and other dictionaries. What might a phrasebook store if an Irish word
has more than one English translation?

### Your turn

<div class="dl-world" data-world="secret-messages">

This key joins each plain letter to its code letter. Can you set `coded` to
the word BEAD, written in the code this key gives?

```python exec
id: your-turn-1--secret-messages
key = {"A": "Q", "B": "W", "C": "E", "D": "R", "E": "T"}
coded = ""
print(coded)
```

```inputs
coded
```

```hint
`key["B"]` gives the code letter for B. How can you join four code letters
into one word?
```

```solution
key = {"A": "Q", "B": "W", "C": "E", "D": "R", "E": "T"}
coded = key["B"] + key["E"] + key["A"] + key["D"]
print(coded)
---
WTQR. Four lookups, one for each letter. A loop could do the looking up
for a word of any length, and it does, further down.
```

</div>

<div class="dl-world" data-world="pixel-art">

In this eight-bit RGB palette, each colour is represented by three values
between 0 and 255, for red, green and blue respectively. We can look up
`palette["o"]` to retrieve a whole colour. How could we then select just
the green component and store it as `green`?

```python exec
id: your-turn-1--pixel-art
palette = {"#": [0, 0, 0], ".": [255, 255, 255], "o": [255, 165, 0]}
green = 0
print(green)
```

```inputs
green
```

```hint
`palette["o"]` is a list of three numbers. Which index is the green one?
```

```solution
palette = {"#": [0, 0, 0], ".": [255, 255, 255], "o": [255, 165, 0]}
green = palette["o"][1]
print(green)
---
165. `palette["o"]` is the list `[255, 165, 0]`, orange, and `[1]` picks
its second number. Two lookups in a row: first by key, then by index.
```

</div>

## Adding and changing values

A dictionary is *mutable*{.term}, like a list. The two middle lines here have the
same shape. How many pairs will the dictionary have at the end?

```python exec
id: adding-and-changing-values-1
sizes = {"S": "small", "M": "medium", "L": "large"}
sizes["XL"] = "extra large"
sizes["M"] = "middle"
print(sizes)
print(len(sizes))
```

```predict
type: number

How many pairs will it have at the end?
```

Four pairs. The first assignment adds `"XL"`, a new key. The second
replaces the value for the existing key `"M"`. Dictionaries preserve
insertion order in Python 3.7 and later, so updating `"M"` leaves it in
its original position. What would happen to the length if we added a
second assignment to `"XL"` with a different value?

A value can be used to calculate its own new value, the way
`total = total + n` did in
[Repeating steps with loops](tutorial:repeating-yourself):

```python exec
id: adding-and-changing-values-2
orders = {"tea": 4, "coffee": 2}
orders["tea"] = orders["tea"] + 1
print(orders)
```

The right-hand side is evaluated first: the lookup returns 4, and the
addition produces 5. The assignment stores 5 under `"tea"`. In effect,
each key can have its own running total, which we can use to count
several kinds of things at once.

### Your turn

<div class="dl-world" data-world="secret-messages">

Previously we looked up a handful of letters. Could we generate a full
Caesar cipher table using a loop? For a shift of 3, each of the 26 letters
should map to the letter three places along, wrapping at Z. A second loop
can use the table to encode HELLO as `coded`. How could we test whether
the table handles the end of the alphabet correctly?

```python exec
id: your-turn-2--secret-messages
shift = 3
key = {}

coded = ""
print(coded)
```

```inputs
len(key)
coded
```

```hint
`{}` is an empty dictionary. For each number from 0 to 25, the key is
`chr(number + ord("A"))`. What is its value?
```

```solution
shift = 3
key = {}
for number in range(26):
    key[chr(number + ord("A"))] = chr((number + shift) % 26 + ord("A"))

coded = ""
for letter in "HELLO":
    coded = coded + key[letter]
print(coded)
---
KHOOR. The arithmetic happens once, when the key is built. After that,
coding a letter is one lookup, and the key could be any table at all, not
only a shift.
```

</div>

<div class="dl-world" data-world="pixel-art">

A screen draws a shade of grey as a brightness from 0 to 255. Can you build
`shades`, a dictionary from a level, 0 to 4, to a brightness, with a loop?
Level 0 has brightness 0, and level 4 has 255. Each level in between is
255 / 4 brighter than the one before, rounded to a whole number. Then add a
level 5, which is also 255.

```python exec
id: your-turn-2--pixel-art
shades = {}

print(shades)
```

```inputs
shades
```

```hint
`{}` is an empty dictionary. For each level from 0 to 4, the brightness is
`round(level * 255 / 4)`, where `round()` makes a whole number. How do you
store it under that level?
```

```solution
shades = {}
for level in range(5):
    shades[level] = round(level * 255 / 4)
shades[5] = 255
print(shades)
---
`{0: 0, 1: 64, 2: 128, 3: 191, 4: 255, 5: 255}`. The keys here are whole
numbers, not strings. Dictionary keys must be *hashable*: numbers and
strings work, as do tuples of hashable values, but lists cannot be keys.
```

</div>

## Checking whether a key is there

What happens if we look up a key that isn't in the dictionary? Before
running the next cell, could we predict which key Python will report in
the error message?

```python exec
id: checking-whether-a-key-is-there-1
sizes = {"S": "small", "M": "medium", "L": "large"}
print(sizes["XL"])
```

A `KeyError` means that Python looked for a key and did not find it. The
last line names the key it looked for, here `'XL'`. The key might be present under a different spelling: `"m"` and `"M"`
are different keys. Or the requested data might simply be absent.

We can ask before we look. `in` checks whether a key is in a dictionary,
and gives `True` or `False`. What will the last line print?

```python exec
id: checking-whether-a-key-is-there-2
sizes = {"S": "small", "M": "medium", "L": "large"}
print("S" in sizes)
print("XL" in sizes)
print("small" in sizes)
```

```predict
What will the last line print?

- True
  - small is in the dictionary: it is S's value.
- False
  - `in` checks the keys, and small is a value.
```

The last call displays `False` because `in` checks the keys, not the
values. Together with `if`, this lets a *program*{.term} distinguish
between a known key and an unknown one before attempting a lookup:

```python exec
id: checking-whether-a-key-is-there-3
sizes = {"S": "small", "M": "medium", "L": "large"}
size = "XL"
if size in sizes:
    print(sizes[size])
else:
    print(size, "is not a size we sell")
```

### Looking up with a default

`.get()` does that check and the lookup in one. `sizes.get(size, default)`
returns the size's value if it is a key. If it is not, it returns
the *default*, the value we choose to get when nothing else is there.

```python exec
id: looking-up-with-a-default-1
sizes = {"S": "small", "M": "medium", "L": "large"}
print(sizes.get("S", "?"))
print(sizes.get("XL", "?"))
print(sizes.get("XL"))
```

With no explicit default, an absent key makes `.get()` return `None`,
Python's value for the absence of a result. Choosing a lookup depends on
what absence means in our program:

- A required key that is missing may indicate a mistake; square brackets
  give us a `KeyError` at that point.
- An optional key may have a meaningful default, which `.get()` supplies.

What if a dictionary stores `None` as a value? How could we distinguish
that stored value from a missing key?

## Looping over a dictionary

A `for` loop can loop over a dictionary. Each time the loop runs, it gives a key.
`.items()` gives each pair instead, as a key and a value together, the way
`enumerate()` gave an index and an *element*{.term} in
[Lists and looping over them](tutorial:lists-and-sequences).

```python exec
id: looping-over-a-dictionary-1
sizes = {"S": "small", "M": "medium", "L": "large"}
for size in sizes:
    print(size)
for size, name in sizes.items():
    print(size, "is", name)
```

### Your turn

<div class="dl-world" data-world="secret-messages">

To decode a message, we need a lookup in the opposite direction: from
code letters to plain letters. Could we build `decode_key` from the
existing `key` and use it to recover `plain`? A good test would encode a
word and then decode it to recover the original. Would that still work
if two original letters were assigned the same code?

```python exec
id: your-turn-3--secret-messages
key = {"A": "Q", "B": "W", "C": "E", "D": "R", "E": "T"}
decode_key = {}

message = "EQRT"
plain = ""
print(plain)
```

```inputs
decode_key
plain
```

```hint
`for letter, code in key.items():` gives each pair. In `decode_key`, which
of the two is the key, and which the value?
```

```solution
key = {"A": "Q", "B": "W", "C": "E", "D": "R", "E": "T"}
decode_key = {}
for letter, code in key.items():
    decode_key[code] = letter

message = "EQRT"
plain = ""
for code in message:
    plain = plain + decode_key[code]
print(plain)
---
CADE, a name. Reversing a key like this works only because no two
letters share a code letter. If two did, the second would overwrite the
first, and the message could not be read back.
```

</div>

<div class="dl-world" data-world="pixel-art">

Our palette maps picture characters to colour names. To write a picture
from a list of names, we need a lookup in the other direction. Could we
build `symbol_for` from `palette`, then create `row` with one character
per colour? What would happen if the palette used two different
characters for red?

```python exec
id: reverse-a-palette--pixel-art
palette = {"#": "black", ".": "white", "r": "red"}
symbol_for = {}

colours = ["red", "black", "red", "white"]
row = ""
print(row)
```

```inputs
symbol_for
row
```

```hint
`for character, name in palette.items():` gives each pair. In
`symbol_for`, which of the two is the key, and which the value?
```

```solution
palette = {"#": "black", ".": "white", "r": "red"}
symbol_for = {}
for character, name in palette.items():
    symbol_for[name] = character

colours = ["red", "black", "red", "white"]
row = ""
for name in colours:
    row = row + symbol_for[name]
print(row)
---
`r#r.`. Reversing a palette like this works only because no two characters
share a colour. If two did, the second would overwrite the first, and a
colour name could no longer identify its original character uniquely.
```

</div>

## Counting things

How often does each character appear in a piece of text? We may not know
which characters will appear, and introducing a separate *variable*{.term}
for every possible one would be impractical. We can instead keep a
running count under each character's key, introducing keys as needed.

```
START with an empty dictionary
FOR each letter in the text
    IF the letter is already a key: ADD 1 to its count
    OTHERWISE: store the letter with a count of 1
DISPLAY the dictionary
```

We can trace the first four iterations using `MEET`: what keys will
exist, and what will their counts be? The remaining characters in the
cell let us check our prediction and extend it to a longer text.

```python exec
id: counting-things-1
text = "MEET ME BY THE TREE"
counts = {}
for letter in text:
    if letter in counts:
        counts[letter] = counts[letter] + 1
    else:
        counts[letter] = 1
print(counts)
```

This is the *accumulator pattern*{.term} again, with one accumulator for each key.
`.get()` makes the *loop*{.term} shorter. Why is the default 0 here?

```python exec
id: counting-things-2
text = "MEET ME BY THE TREE"
counts = {}
for letter in text:
    counts[letter] = counts.get(letter, 0) + 1
print(counts)
```

On a character's first appearance, `.get()` supplies 0, so the new
count is 1. Later appearances retrieve the count so far. Both cells
produce the same dictionary. A useful check: the sum of all the counts
should equal the length of the text, including its spaces.

### Your turn

Could we turn the counting loop into a reusable function? For
`count_letters(text)`, we'll count the characters for which Python's
`.isupper()` returns `True`, leaving out lowercase letters, spaces and
ordinary punctuation. The supplied calls cover repeated characters,
spaces and an empty string. What additional test would reveal whether
we are ignoring lowercase letters?

```python exec
id: your-turn-4
def count_letters(text):
    counts = {}
    return counts
```

```inputs
guess: yes
count_letters("BANANA")
count_letters("MEET ME")        # the space is left out
count_letters("")
```

```hint
The loop we just wrote counts every character. `.isupper()`, from
[Making decisions with if, elif and else](tutorial:making-decisions), can
decide which characters to count.
```

```solution
def count_letters(text):
    counts = {}
    for character in text:
        if character.isupper():
            counts[character] = counts.get(character, 0) + 1
    return counts
---
`count_letters("BANANA")` gives `{'B': 1, 'A': 3, 'N': 2}`. An empty text
gives an empty dictionary, `{}`: no letters, so no counts.
```

<div class="dl-world" data-world="secret-messages">

In large samples of English text, E is usually the most frequent letter.
A Caesar cipher preserves frequencies while changing the letters. This
gives us a hypothesis: the most frequent coded letter may represent E.
Could we find `most`, the letter with the greatest count in this message?
For a short message the hypothesis might fail; decoding and checking
whether the result makes sense gives us more evidence.

```python exec
id: your-turn-5--secret-messages
message = "WKH HQHPB LV PHHWLQJ DW WKH EULGJH DW WKUHH"
counts = {}
for character in message:
    if character.isupper():
        counts[character] = counts.get(character, 0) + 1

most = ""
print(most, counts.get(most))
```

```inputs
most
```

```hint
Loop over `counts.items()`, and keep the letter with the biggest count so
far.
```

```solution
message = "WKH HQHPB LV PHHWLQJ DW WKH EULGJH DW WKUHH"
counts = {}
for character in message:
    if character.isupper():
        counts[character] = counts.get(character, 0) + 1

most = ""
for letter, count in counts.items():
    if count > counts.get(most, 0):
        most = letter
print(most, counts.get(most))
---
H, nine times. If H represents E, the shift is 3. We can test that
hypothesis by decoding with a shift of 3. If two letters shared the
largest count, this loop would keep the one encountered first.
```

</div>

<div class="dl-world" data-world="pixel-art">

The cell has collected the frequencies of all picture characters. Could
we find `most`, the character with the largest count? Suppose black and
red occur equally often in a different picture. What would our program
return, and what would be a useful way to represent the tie?

```python exec
id: most-used-character--pixel-art
picture = [
    "..rr..",
    ".rrrr.",
    "rr##rr",
    ".rrrr.",
]
counts = {}
for row in picture:
    for character in row:
        counts[character] = counts.get(character, 0) + 1

most = ""
print(most, counts.get(most))
```

```inputs
most
```

```hint
Loop over `counts.items()`, and keep the character with the biggest count
so far.
```

```solution
picture = [
    "..rr..",
    ".rrrr.",
    "rr##rr",
    ".rrrr.",
]
counts = {}
for row in picture:
    for character in row:
        counts[character] = counts.get(character, 0) + 1

most = ""
for character, count in counts.items():
    if count > counts.get(most, 0):
        most = character
print(most, counts.get(most))
---
`r`, 14 times out of 24. An image file can store a picture this way: a
palette of the colours it uses, and each pixel as a short key into it.
```

</div>

## Dictionary or list?

Lists and dictionaries both keep many values together. Here they are side
by side.

| | List | Dictionary |
|---|---|---|
| We find a value by | its position: `row[0]` | its key: `key["A"]` |
| We write it with | square brackets, `[ ]` | curly brackets, `{ }` |
| It is a good choice when | positions and sequence matter, including repeated elements | values are associated with distinct keys |
| An example | the scores in a game, in order | a phone's contacts |
| A missing item gives | `IndexError` | `KeyError` |

Both collections preserve order, but their ways of addressing data
differ. A useful design question is how the program will need to access
its data: by position, by key, or perhaps both. For instance, a dictionary
could associate each player's ID with a list of scores.

Which representation would suit each of these situations? In the cell,
we can use a *comment*{.term} to describe our choice and the operations
we would need it to support.

1. The ten songs in a playlist, in the order they play.
2. The number of goals each player on a team has scored.
3. The rainfall on each day of March.
4. A phrasebook that gives the English word for each Irish word.
5. The people waiting in a queue.

```python exec
id: dictionary-or-list-1
# 1.
# 2.
# 3.
# 4.
# 5.
```

<details class="dl-answer"><summary>one way to answer</summary>

1. A list. The order the songs play in matters most.
2. A dictionary. A unique player ID is the key, and the goal count is
   the value. Two players might share a name.
3. A list. The position is the day: index 0 is the 1st of March.
4. A dictionary. You look up an Irish word, and find the English word
   under it.
5. A list. A queue is all about order: who is first, and who is next.

Some could be either. The rainfall could be a dictionary with the date
as its key. Your reason matters more than which one you picked.

</details>

## Looking back

A list answers "what is at position 3?", and a dictionary answers "what
goes with this name?". Think of a program you use every day: a phone's
contacts, a shopping app, a game. Where do you think it keeps values under
names, and where in order?

<div class="dl-world" data-world="secret-messages">

A challenge: can we crack a Caesar shift without knowing its key? The
starter code collects frequencies. From them we can propose a shift and
try decoding the message. What if there is a tie for the most common
letter, or our guess about E is wrong? Could our program produce several
candidate messages for comparison? There are only 26 possible shifts,
so trying every one is also a reasonable strategy.

```python challenge
# Crack this Caesar shift: count, guess E, find the shift, decode.
message = "WKLV LV D PHVVDJH IURP WKH IURQW OLQH"
counts = {}
for character in message:
    if character.isupper():
        counts[character] = counts.get(character, 0) + 1
print(counts)
```

</div>

<div class="dl-world" data-world="pixel-art">

A challenge: could we build a text bar chart of a picture's colours?
Each colour name should be displayed beside a bar with one `*` per pixel.
We can check that the combined bar lengths equal the number of pixels.
How should the chart handle a palette colour that is unused, or a picture
character that isn't in the palette?

```python challenge
# Count the characters, then print each colour's name and a row of stars.
palette = {"#": "black", ".": "white", "r": "red"}
picture = [
    "..rr..",
    ".rrrr.",
    "rr##rr",
    ".rrrr.",
]
counts = {}
for row in picture:
    for character in row:
        counts[character] = counts.get(character, 0) + 1
print(counts)
```

</div>

The next page, [A program of your own](tutorial:a-program-of-your-own), is
a chance to build something with everything so far.

## Where to read more

These resources explore dictionaries, lookup tables and their applications.

Python Software Foundation. *The Python Tutorial*, section 5.5,
"Dictionaries". <https://docs.python.org/3/tutorial/datastructures.html#dictionaries>.
This is the official reference for dictionaries, including the methods this page
does not cover.

<div class="dl-world" data-world="secret-messages">

Singh, S. (1999). *The Code Book: The Secret History of Codes and
Codebreaking*. Fourth Estate. Chapter 1 tells how Arab scholars in the
ninth century cracked substitution ciphers by counting letters, which is
the challenge above, done by hand.

</div>

<div class="dl-world" data-world="pixel-art">

Wikipedia. *Indexed color*. <https://en.wikipedia.org/wiki/Indexed_color>.
It describes the palette method used in the tasks above: a picture stores a
short number for each pixel, and a table of the real colours.

</div>

SimonDev (2021). *Hash Tables, Associative Arrays, and Dictionaries.*
<https://www.youtube.com/watch?v=S5NY1fqisSY>. This video shows how a
dictionary finds a value from its key without looking at everything, and what happens
when two keys land in the same place. About twelve minutes.
