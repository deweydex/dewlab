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

Imagine a phrasebook made from two lists, one of Irish words and the
other of their English translations. To translate a word, we would
first need to find its position in one list and then use that
position in the other. The following cell represents the same
information differently. What will its three lookups produce?

```python exec
id: a-phrasebook-1
phrasebook = {"madra": "dog", "capall": "horse", "bó": "cow", "uan": "lamb"}
print(phrasebook["madra"], phrasebook["bó"], phrasebook["capall"])
```

```predict
Which translations will the cell display?

- dog cow horse
  - Each Irish word is looked up, and its English word comes back.
- madra bó capall
  - The three words are printed as they are.
- An error
  - A dictionary is looked up by position, like a list.
```

The translations appear in the order we requested them: dog, cow,
horse. We could rearrange the pairs in the phrasebook without changing
that result. Unlike the elements of a *list*{.term}, these values have
keys of their own.

A *dictionary* represents relationships between keys and their
associated values. We will explore
how to make such relationships, reverse them and discover new ones by
examining data.

## Making a dictionary

Each entry in a dictionary associates a *key* with a *value*.
The key is what we supply when looking something up; the value is
what comes back. Here the keys are short size labels.

```python exec
id: making-a-dictionary-1
sizes = {"S": "small", "M": "medium", "L": "large"}
print(sizes)
print(sizes["M"])
print(len(sizes))
```

There are a few pieces of notation to recognise:

- Curly brackets, `{` and `}`, enclose the dictionary.
- A colon joins each key to its value.
- Commas separate the pairs.

The expression `sizes["M"]` resembles a lookup using a list
*index*{.term}, but its argument is a key rather than a position.
The call to `len()` counts the pairs. Python displays the strings
using single quotes, which represent the same values as double quotes.

In a dictionary, a key can have only one associated value. That
value could itself be a collection. If we were making a more
extensive phrasebook, an Irish word might have several translations;
a list of translations could be its value.

### Your turn

<div class="dl-world" data-world="secret-messages">

This dictionary represents part of a substitution cipher. We can
find the code for any of its five letters by looking that letter
up. The word BEAD can be encoded using those letters alone.
Our task is to store the resulting code in `coded`.

What other words could we encode with this small dictionary?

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
WTQR. We have used four lookups, one for each letter. A loop could
perform the same operation for a word of any length, as we will explore
later.
```

</div>

<div class="dl-world" data-world="pixel-art">

A palette associates a character with a colour. Each colour in the
dictionary below is a list of three eight-bit values, representing
red, green and blue. In an image represented by characters, we could
look up the colour of any pixel using this palette.

The cell asks for just the green component of the colour represented
by `"o"`. We have two kinds of lookup available: by key, and by
position. How can we use them together to calculate `green`?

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

A dictionary is *mutable*{.term}: like a list, its contents can
change while the dictionary itself remains the same object. There
are two assignments in the following cell that look similar.
What effect will they have on the number of entries?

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

How many entries will the dictionary contain at the end?
```

The length is now four. The assignment to the new key `"XL"`
creates an entry, and the assignment to `"M"` changes the value of
an existing entry. Dictionaries in modern Python preserve insertion
order; changing the value for M leaves its entry in the same position.

As an experiment, we might assign yet another value to XL and
see whether the dictionary grows again.

We can also use an existing value in the calculation of its
replacement. Consider a café keeping track of the number of
drinks ordered. A customer orders another tea:

```python exec
id: adding-and-changing-values-2
orders = {"tea": 4, "coffee": 2}
orders["tea"] = orders["tea"] + 1
print(orders)
```

Python first looks up the current number of tea orders, 4, and adds
1. The assignment stores the result under the same key. This is the
accumulation we saw in [Repeating steps with loops](tutorial:repeating-yourself),
but now there can be a separate running total for each drink.

### Your turn

<div class="dl-world" data-world="secret-messages">

We previously encoded a word using a dictionary containing just five
letters. Instead of making a dictionary by hand, we could generate
the complete alphabet's mapping using our Caesar shift formula.
The next cell starts with an empty dictionary. The finished
`key` should have 26 entries, and `coded` should contain the
encoded form of HELLO.

One advantage of this representation is that we can build the key
once and use it to encode several messages. Which letters should we
look up to check that the alphabet wraps around?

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

Suppose an image uses five levels of gray, but the display expects
brightnesses from 0 to 255. We can generate a palette, `shades`,
that converts each level to its corresponding brightness.

The keys are the levels 0 through 4, and the values are
the nearest integers to equally spaced brightnesses between
0 and 255. Finally, we can add a sixth level, 5, that also
represents 255. Will two keys with the same value still occupy
two entries?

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
`round(level * 255 / 4)`, where `round()` makes a whole number. How can we associate that brightness with its level in the dictionary?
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

So far, every key we have looked up has been present. What happens
when a requested key is absent?

```python exec
id: checking-whether-a-key-is-there-1
sizes = {"S": "small", "M": "medium", "L": "large"}
print(sizes["XL"])
```

The exception is a `KeyError`, and the last line of the message
identifies the missing key, XL. Depending on the program, that
might tell us about a mistake in our data, or simply about a
request that we cannot fulfil.

We can ask a dictionary whether a key is present using `in`.
The last line of the next cell supplies a value instead of one
of the keys.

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

The last result is `False`: membership in a dictionary checks
the keys. Our *program*{.term} can use that result to decide
what to do before looking anything up.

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

Another approach is to supply a value to use if the key is
absent. The method `.get()` takes the key and an optional
second argument, our *default*.

```python exec
id: looking-up-with-a-default-1
sizes = {"S": "small", "M": "medium", "L": "large"}
print(sizes.get("S", "?"))
print(sizes.get("XL", "?"))
print(sizes.get("XL"))
```

The first call retrieves the stored value. The next returns our
chosen default, and the last returns `None`, Python's default
when we have not supplied one.

Which lookup suits a program depends on what the data represents.
If we expect every product to have a price, a missing entry might
be a problem worth reporting with an exception. If we are counting
the orders for drinks, zero could be a meaningful default for a
drink nobody has ordered yet.

Here is a further question: suppose a dictionary actually contains
`None` as one of its values. Which of the tools we have seen
could distinguish that entry from an absent key?

## Looping over a dictionary

Sometimes our program needs to examine every pair, rather than
look up one particular value. In a `for` loop, iterating over
the dictionary itself gives us its keys. The method `.items()`
provides key-value pairs instead.

```python exec
id: looping-over-a-dictionary-1
sizes = {"S": "small", "M": "medium", "L": "large"}
for size in sizes:
    print(size)
for size, name in sizes.items():
    print(size, "is", name)
```

The second loop has two variables, receiving the two parts of
each pair. This resembles the way `enumerate()` gave us a
position and an *element*{.term} in
[Lists and looping over them](tutorial:lists-and-sequences).

Having access to both parts of each pair opens up some interesting
possibilities. What if we wanted to look things up in the opposite
direction?

### Your turn

<div class="dl-world" data-world="secret-messages">

Our cipher key tells us which code letter represents each plain
letter. To read a coded message, we need the reverse relationship.
The task is to construct `decode_key` from the existing key,
then use it to recover the message as `plain`.

We can investigate whether this works for other messages as well.
What happens if the original key maps two different letters to
the same code letter? Would the encoded message contain enough
information for us to distinguish them?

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

Our palette tells us the colour of each picture character. Suppose
we want to construct a picture starting with the names of colours.
A second dictionary, `symbol_for`, could associate each colour
with its character. We can use it to convert the list of colours
into the string `row`.

What if two different characters in our original palette both
represented red? We could still choose a character for red,
but could we recover the original character after converting
it to a colour name?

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

What letters appear in a piece of text, and how often does each
occur? We could have a separate *variable*{.term} for every letter,
but the characters in a text might include things we have not
anticipated. A dictionary lets us introduce a new count whenever
we encounter a new character.

```
START with an empty dictionary
FOR each letter in the text
    IF the letter is already a key: ADD 1 to its count
    OTHERWISE: store the letter with a count of 1
DISPLAY the dictionary
```

Imagine tracing the first four iterations for the text in the
next cell. Which keys will exist after MEET, and what counts
will they have? The program lets us extend our trace to the
rest of the text.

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

We have used the *accumulator pattern*{.term}, with one running
total per key. A missing key represents something we have not
encountered so far. The default 0 in a call to `.get()` could
therefore stand for its count.

```python exec
id: counting-things-2
text = "MEET ME BY THE TREE"
counts = {}
for letter in text:
    counts[letter] = counts.get(letter, 0) + 1
print(counts)
```

Now the *loop*{.term} treats both cases in one line. The first encounter with a character produces 0 + 1. Each subsequent
encounter increases the count already stored under that key.

Both implementations count every character, including spaces.
Their results should agree, and the sum of all the counts
should equal the length of the text. These two properties
give us ways to investigate our implementation.

### Your turn

We can develop a reusable function `count_letters(text)` from
this approach. This time we want counts only for characters
Python recognises as uppercase (the ones for which
`.isupper()` returns `True`).

The supplied cases give us repeated letters, a space and an
empty string. A text with both uppercase and lowercase letters
would help us investigate the filtering rule.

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

A Caesar cipher changes letters but preserves their frequencies.
In a large sample of English text, E is usually the most frequent
letter. Perhaps the most frequent letter in a coded English message
represents E.

The cell counts the letters in an intercepted message. Our task
is to find the letter with the greatest count, storing it as
`most`. Once we have that letter, we can propose a shift and see
whether the resulting decoded text makes sense. A short message
might have quite different frequencies from English as a whole,
so the most frequent letter offers a clue rather than a conclusion.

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

The dictionary in this cell records how many pixels use each
character in a picture. A picture editor might use that
information to describe its colour usage. Our task is to find
the most frequent character, storing it as `most`.

If two colours share the highest count, the editor could report the
first encountered, show both, or apply another rule. We can try a
picture with equally many red and black pixels to see which
behaviour our implementation has.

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
`r`, 14 times out of 24. An indexed-colour image uses a related representation: a palette of
colours and an index into that palette for each pixel.
```

</div>

## Dictionary or list?

We now have several ways of representing a collection. A list and
a dictionary differ in how we address their contents.

| | List | Dictionary |
|---|---|---|
| We find a value by | its position: `row[0]` | its key: `key["A"]` |
| Notation | square brackets, `[ ]` | curly brackets, `{ }` |
| Useful when | positions and repeated elements matter | values are associated with distinct keys |
| Example | a sequence of scores | a collection of named contacts |
| An absent position or key | `IndexError` | `KeyError` |

Both preserve an order, and both can hold other collections.
A dictionary could associate a player's ID with a list of scores
from successive games. The player's ID and the game number would
then give us two different ways of looking things up.

Consider the following collections. What operations might a
program perform on each of them? Our choice of representation
could follow from the operations we want to support. We can
use a *comment*{.term} in the cell to record our reasoning.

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

A list could represent the playlist, since we want to retrieve the
next song and perhaps repeat a song at another position. A dictionary
could associate each player's unique ID with their goal count,
letting us update that count directly.

The rainfall could be a list whose index 0 represents 1 March,
or a dictionary whose keys are dates. The second version might
be especially useful if there are days when no measurements
were recorded.

The phrasebook gives us a relationship between words and
translations, for which a dictionary is useful. A list could
represent the queue, where the order of the people determines
who is served next.

</details>

## Looking back

We have used dictionaries both to represent relationships we
already know and to discover information about a collection as
we examine it. Think of a program you might want to make. What information would your program need to keep? Which values would
you access by position, and which by key?

The next challenge is an opportunity to develop one of the
tools we have explored into something more useful.

<div class="dl-world" data-world="secret-messages">

Can we decode a Caesar cipher without knowing the shift?
The starter below counts the letters in a new message.
From those counts we might propose a shift, decode the
message and inspect the result.

One approach would use a frequency clue. Another would
try every possible shift and compare the candidate messages.
We could build either approach, or combine them. How might
we decide which of our candidate messages is worth showing
a person first?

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

Imagine a picture editor with a report that tells us how much
of the picture each colour occupies. The starter has already
counted the characters. We want a text bar chart, with each
colour's name and one star for each corresponding pixel.

Would our report include palette colours that are unused?
What if a character in the picture has no entry in the
palette? The sum of the bar lengths gives us one possible
check on the resulting report. A more ambitious version might
also report the proportion of the picture using each colour.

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

On [A program of your own](tutorial:a-program-of-your-own),
we will have an opportunity to develop a project using the
ideas we have met so far.

## Where to read more

Python Software Foundation. *The Python Tutorial*, section 5.5,
"Dictionaries". <https://docs.python.org/3/tutorial/datastructures.html#dictionaries>.
The reference gives examples of constructing, updating and
iterating over dictionaries.

<div class="dl-world" data-world="secret-messages">

Singh, S. (1999). *The Code Book: The Secret History of Codes and
Codebreaking*. Fourth Estate. The first chapter discusses the
development of frequency analysis for deciphering substitution
ciphers.

</div>

<div class="dl-world" data-world="pixel-art">

Wikipedia. *Indexed color*. <https://en.wikipedia.org/wiki/Indexed_color>.
This article describes a way of storing images using a palette
and a small index for each pixel, related to the representation
in our exercises.

</div>

SimonDev (2021). *Hash Tables, Associative Arrays, and Dictionaries.*
<https://www.youtube.com/watch?v=S5NY1fqisSY>. This twelve-minute
video explores an underlying data structure that supports
key-based lookups, including what happens when keys collide.
