---
title: "Dictionaries: looking things up by name — Practice"
practice_for: looking-things-up-by-name
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Dictionaries: looking things up by name — Practice

A dictionary allows a program to express relationships between
values. We can use one to associate a word with its translation,
an item with its count or a character with a colour.

The following problems investigate how those relationships are
represented and how we can build them from other data.

## 1. Five lookups

A shop associates the names of three clothing sizes with their
abbreviations. Given
`sizes = {"S": "small", "M": "medium", "L": "large"}`,
what would each expression produce?

- (a) `sizes["M"]`
- (b) `len(sizes)`
- (c) `"medium" in sizes`
- (d) `sizes.get("XL", "?")`
- (e) `sizes["XL"]`

```python exec
id: five-lookups-1
sizes = {"S": "small", "M": "medium", "L": "large"}
print(sizes["M"])
```

<details class="dl-answer"><summary>answer</summary>

The results are "medium", 3, `False`, and "?".
The last expression raises a `KeyError`.

Membership in a dictionary checks its keys. The two
expressions involving XL illustrate a different distinction:
a missing key can produce a supplied default or an exception.

</details>

## 2. The same key twice

Our next dictionary is constructed with two pairs that
have the same key. How many entries will it contain?

```python exec
id: the-same-key-twice-1
counts = {"E": 1, "T": 4, "E": 2}
print(counts)
```

```predict
What output do you expect?

- {'E': 1, 'T': 4, 'E': 2}
  - A dictionary keeps every pair it is given.
- {'E': 2, 'T': 4}
  - A key appears once, so the later value replaces the first.
- An error
  - Python will not allow the same key twice.
```

<details class="dl-answer"><summary>why</summary>

The dictionary contains `{'E': 2, 'T': 4}`. A key has
one associated value, so the later pair for E replaces
its earlier value.

Suppose we wanted to keep both measurements made for E.
What could we use as its value so that the measurements
remained distinguishable?

</details>

## 3. The first pair

Dictionaries preserve insertion order. Does that mean
we can use their positions as we use the positions of
a list?

```python exec
id: the-first-pair-1
sizes = {"S": "small", "M": "medium", "L": "large"}
print(sizes[0])
```

```predict
What output do you expect?

- small
  - `[0]` is the first pair's value, as in a list.
- An error
  - A dictionary has no positions, only keys.
```

<details class="dl-answer"><summary>why</summary>

The expression raises a `KeyError` for the integer 0.
Looking up a dictionary entry uses its key rather than
its position.

We could add an entry whose key was actually 0.
Would retrieving that entry depend on where we inserted it?

</details>

## 4. Two changes

The next example modifies the counts for two letters.
Only one of those letters already appears in the
dictionary.

```python exec
id: two-changes-1
counts = {"E": 2}
counts["T"] = counts.get("T", 0) + 1
counts["E"] = counts["E"] + 1
print(counts)
```

```predict
What output do you expect?

- {'E': 3, 'T': 1}
  - T was new, so it starts at 0 + 1. E goes up from 2.
- {'E': 2, 'T': 1}
  - Only T was added.
- An error
  - T is not in the dictionary, so it cannot be looked up.
```

<details class="dl-answer"><summary>why</summary>

The result is `{'E': 3, 'T': 1}`. Looking up T with
`.get("T", 0)` supplies a starting count of zero.
The assignment creates an entry with a count of one.

The existing count for E can be retrieved directly
and increased. What would happen if we tried that
same approach on a letter we had not yet counted?

</details>

## 5. How many in all

Our dictionary describes the quantities of fruit
in a shop. We want `total` to contain the number
of individual pieces, rather than the number of
different kinds of fruit.

```python exec
id: how-many-in-all-1
counts = {"apples": 14, "pears": 8, "plums": 2}
total = 0

print(total)
```

```inputs
total
```

```solution
title: with what you've met so far
counts = {"apples": 14, "pears": 8, "plums": 2}
total = 0
for fruit, count in counts.items():
    total = total + count
print(total)
```

```solution
title: a shorter way you'll meet later
counts = {"apples": 14, "pears": 8, "plums": 2}
total = sum(counts.values())
print(total)
---
`.values()` gives the values without the keys, and `sum()` adds them up:
24.
```

An empty dictionary offers a useful case to check:
how many pieces of fruit would it represent?

## 6. The rarest

A café has recorded the number of drinks sold.
We want `rarest` to identify a drink with the
lowest sales count. If several have that count,
the first in the dictionary's order should be
selected. Assume that the dictionary is non-empty.

```python exec
id: the-rarest-1
counts = {"tea": 9, "coffee": 6, "juice": 3, "milk": 2, "cocoa": 1, "soda": 1}
rarest = ""

print(rarest)
```

```inputs
rarest
```

```hint
Start with any drink as the rarest so far. Loop over `counts.items()`.
Is this count smaller than the rarest so far?
```

```solution
counts = {"tea": 9, "coffee": 6, "juice": 3, "milk": 2, "cocoa": 1, "soda": 1}
rarest = "tea"
for drink, count in counts.items():
    if count < counts[rarest]:
        rarest = drink
print(rarest)
---
The result is `cocoa`. The count for `soda` is equally low, but the
strict comparison retains the first minimum encountered.
Starting from `"tea"` works because `"tea"` is a key. Starting from `""`
would stop with a `KeyError` on the first comparison.
```

Our solution can be adapted to a café whose drinks
have different names. How could we select an
initial candidate without knowing a key in advance?

## 7. By first letter

A dictionary can associate each initial letter with
a list of words beginning with that letter.
Our variable `groups` should contain such a
*dictionary*{.term}, with *lists*{.term} as its values.
Assume each word is non-empty.

```python exec
id: by-first-letter-1
words = ["OTTER", "OWL", "HEDGEHOG", "BAT", "HARE"]
groups = {}

print(groups)
```

```inputs
groups
```

```hint
The first time a letter appears, its value needs to be a new list. After
that, the word is appended to that list.
```

```solution
words = ["OTTER", "OWL", "HEDGEHOG", "BAT", "HARE"]
groups = {}
for word in words:
    first = word[0]
    if first not in groups:
        groups[first] = []
    groups[first].append(word)
print(groups)
---
`{'O': ['OTTER', 'OWL'], 'H': ['HEDGEHOG', 'HARE'], 'B': ['BAT']}`. The
values are lists, so `append()` changes the list inside the dictionary.
```

Could we check that each input word appears in the
correct group, and that the total number of words
across the groups has not changed?

## 8. Counting a vote

A class is choosing a colour for a poster. Each entry
in `ballots` represents one person's choice.
The dictionary `votes` should associate each colour
that occurs with the number of votes it receives.

```python exec
id: counting-a-vote-1
ballots = ["red", "blue", "red", "green", "red", "blue"]
votes = {}

print(votes)
```

```inputs
votes
```

```solution
ballots = ["red", "blue", "red", "green", "red", "blue"]
votes = {}
for colour in ballots:
    votes[colour] = votes.get(colour, 0) + 1
print(votes)
---
`{'red': 3, 'blue': 2, 'green': 1}`. We need no predetermined list of colours. The first occurrence of each
colour creates a new count.
```

How might we extend the program to report all the
winning colours when there is a tie?

## 9. Two lists into one dictionary

Our phrasebook begins with two lists of equal
length. Each Irish word corresponds to the English
word at the same position, and each Irish word
occurs once.

We want `phrasebook` to represent those relationships
directly: each Irish word becomes a *key*{.term}, and
its translation becomes the associated *value*{.term}.

```python exec
id: two-lists-into-one-1
irish = ["madra", "capall", "bó", "uan"]
english = ["dog", "horse", "cow", "lamb"]
phrasebook = {}

print(phrasebook)
```

```inputs
phrasebook
```

```solution
title: with what you've met so far
irish = ["madra", "capall", "bó", "uan"]
english = ["dog", "horse", "cow", "lamb"]
phrasebook = {}
for index in range(len(irish)):
    phrasebook[irish[index]] = english[index]
print(phrasebook)
```

```solution
title: a shorter way you'll meet later
irish = ["madra", "capall", "bó", "uan"]
english = ["dog", "horse", "cow", "lamb"]
phrasebook = dict(zip(irish, english))
print(phrasebook)
---
Sorting either list independently would change the correspondence.
A dictionary represents the pairs directly, though each key still
has just one associated value. If we allowed multiple translations,
we could instead associate each word with a list.
```

A phrasebook might also contain several translations of
one word. How could we change the representation to
support that?

## 10. List or dictionary

Consider the operations that a program might need
to perform on each of these collections:

1. The moves made during a game of chess.
2. The phone numbers of people in an address book.
3. The number of occurrences of each word in a book.
4. A game's high scores, displayed in descending order.

Which kind of collection would you choose for each,
and what would its entries represent?

<details class="dl-answer"><summary>one way to answer</summary>

A list can preserve the order of the chess moves.
An address book could use a dictionary with a unique
contact identifier as its key, and a collection of phone
numbers among the contact's details.

For the book, a dictionary can associate each word
with a count. A leaderboard might be a list ordered
by score, with each entry containing a player's name
and score.

In each case the representation depends on the
operations we want to support. We might also use a
combination of lists and dictionaries.

</details>

## 11. Letting things through

<div class="dl-world" data-world="secret-messages">

Imagine we are developing a decoder but only know
some of the substitutions. We want to see the
partially decoded message while retaining the
characters whose mappings are still unknown.

The function `decode(message, key)` should return a
string with each mapped character replaced by its
corresponding letter. Other characters should remain
unchanged.

```python exec
id: letting-things-through-1--secret-messages
key = {"W": "B", "T": "E", "Q": "A", "R": "D"}

def decode(message, key):
    plain = ""
    return plain
```

```inputs
guess: yes
decode("WTQR", key)
decode("WTQR WTQR", key)
decode("", key)
```

```hint
The expression `key.get(character, character)` returns the decoded
letter for a known key, or the original character for an unknown key.
```

```solution
key = {"W": "B", "T": "E", "Q": "A", "R": "D"}

def decode(message, key):
    plain = ""
    for character in message:
        plain = plain + key.get(character, character)
    return plain
---
The default argument to `.get()` can be the key itself. In this example,
characters absent from the mapping remain unchanged.
```

For a key mapping individual characters to individual
characters, the length of the message should remain the
same. Can we check that property while experimenting
with new partial keys?

</div>

<div class="dl-world" data-world="pixel-art">

Our picture consists of characters that represent
brightness values. We would like
`brightness(row, shades)` to return a list of the
corresponding numbers, using 0 whenever the character
has no entry in `shades`.

```python exec
id: letting-things-through-1--pixel-art
shades = {"#": 255, "+": 128, ".": 32}

def brightness(row, shades):
    values = []
    return values
```

```inputs
guess: yes
brightness("#+.", shades)
brightness("# x", shades)
brightness("", shades)
```

```hint
The expression `shades.get(character, 0)` retrieves the brightness of a
known character and gives 0 for an unknown one.
```

```solution
shades = {"#": 255, "+": 128, ".": 32}

def brightness(row, shades):
    values = []
    for character in row:
        values.append(shades.get(character, 0))
    return values
---
`brightness("# x", shades)` gives `[255, 0, 0]`: a space and an x are
both unknown, so both are black. Is black a good choice? A default of 0 can be appropriate for a blank space, but the same
default may conceal an unexpected symbol. Could we use a stricter contract for a
picture editor that needs to report invalid characters?
```

The default is a design decision. Would we want the
program to distinguish an unknown symbol from a
symbol deliberately mapped to zero? What could we
return or report in a different version?

</div>

## 12. From earlier: two names for one dictionary

We investigated shared lists in the grids tutorial.
What happens when two names refer to a dictionary?

```python exec
id: from-earlier-two-names-1
sizes = {"S": "small"}
spare = sizes
spare["M"] = "medium"
print(sizes)
```

```predict
What output do you expect?

- {'S': 'small'}
  - Only `spare` was changed.
- {'S': 'small', 'M': 'medium'}
  - `sizes` and `spare` are two names for one dictionary.
```

<details class="dl-answer"><summary>why</summary>

The dictionary printed is
`{'S': 'small', 'M': 'medium'}`. Both names refer to the
same *mutable*{.term} object, so adding an entry through
one name affects what we observe through the other.

The expression `dict(sizes)` creates a separate outer
dictionary. If one of its values were a list, however,
that list would still be shared. We can investigate
that relationship using a dictionary of word groups
like the one we built earlier.

</details>

## 13. From earlier: counting from 1

Sometimes the numbers we display need to begin at 1
even though the positions in the collection begin at
zero. What does the second argument of
`enumerate()` change?

```python exec
id: from-earlier-counting-from-1-1
for index, letter in enumerate(["X", "Y", "Z"], 1):
    print(index, letter)
```

```predict
What will the last line print?

- 3 Z
  - Counting starts at 1, so the third letter is 3.
- 2 Z
  - The last index of three elements is 2.
```

<details class="dl-answer"><summary>why</summary>

The final line displays `3 Z`. The argument 1
sets the starting count. The list still has
*indexes*{.term} 0, 1 and 2.

</details>

## 14. From earlier: which error

Consider these three expressions:

- (a) `int("12.5")`
- (b) `[1, 2, 3][3]`
- (c) `"12" + 5`

Which operation fails in each case, and what kind of
exception would identify that problem?

<details class="dl-answer"><summary>answer</summary>

The conversion in (a) raises a `ValueError`, because
the text does not represent an integer. The lookup in
(b) raises an `IndexError`: there is no position 3.
The addition in (c) raises a `TypeError` because its
two operand types do not support that operation together.

Each message provides a different kind of information.
What exception would we expect from an unsuccessful
dictionary lookup?

</details>
