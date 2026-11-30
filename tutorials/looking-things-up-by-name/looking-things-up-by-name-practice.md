---
title: "Dictionaries: looking things up by name — Practice"
practice_for: looking-things-up-by-name
year: "2026-2027"
version: 2026.10.10.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Dictionaries: looking things up by name — Practice

These problems use dictionaries for lookup, counting, grouping and
representing relationships, with three connections to earlier pages.
When working with a dictionary, it helps to consider what its keys and
values represent, and what should happen when a key is missing.

## 1. Five lookups

With `sizes = {"S": "small", "M": "medium", "L": "large"}`, what does each
of these give? Could we predict which lookups succeed and which
report an error, then check our predictions in the cell?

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

(a) `'medium'`. (b) 3, the number of pairs. (c) `False`, because `in` checks
the keys, and medium is a value. (d) `'?'`, the default. (e) A
`KeyError: 'XL'`.

</details>

## 2. The same key twice

```python exec
id: the-same-key-twice-1
counts = {"E": 1, "T": 4, "E": 2}
print(counts)
```

```predict
What will it print?

- {'E': 1, 'T': 4, 'E': 2}
  - A dictionary keeps every pair it is given.
- {'E': 2, 'T': 4}
  - A key appears once, so the later value replaces the first.
- An error
  - Python will not allow the same key twice.
```

<details class="dl-answer"><summary>why</summary>

`{'E': 2, 'T': 4}`. Each key appears only once, and the second `"E"`
replaces the first one's value, as `counts["E"] = 2` would. The later value replaces the earlier one without an error. When would
that behaviour be useful? If we needed to keep both values for E,
what other representation could we use?

</details>

## 3. The first pair

```python exec
id: the-first-pair-1
sizes = {"S": "small", "M": "medium", "L": "large"}
print(sizes[0])
```

```predict
What will it print?

- small
  - `[0]` is the first pair's value, as in a list.
- An error
  - A dictionary has no positions, only keys.
```

<details class="dl-answer"><summary>why</summary>

A `KeyError: 0`. Python looked for the key `0`, and there is none. A
dictionary finds values by key, not by position, even though it keeps
its pairs in insertion order. What would change if we added a pair
whose key actually was the integer 0?

</details>

## 4. Two changes

```python exec
id: two-changes-1
counts = {"E": 2}
counts["T"] = counts.get("T", 0) + 1
counts["E"] = counts["E"] + 1
print(counts)
```

```predict
What will it print?

- {'E': 3, 'T': 1}
  - T was new, so it starts at 0 + 1. E goes up from 2.
- {'E': 2, 'T': 1}
  - Only T was added.
- An error
  - T is not in the dictionary, so it cannot be looked up.
```

<details class="dl-answer"><summary>why</summary>

`{'E': 3, 'T': 1}`. `.get("T", 0)` gives 0 for a missing key, so T starts
at 1 with no error. `counts["T"] + 1` would have stopped with a
`KeyError`.

</details>

## 5. How many in all

Could we calculate `total`, the number of pieces of fruit represented
by the counts? What should the same calculation give for an empty
dictionary?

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

## 6. The rarest

A café recorded its drinks sales. Could we set `rarest` to the name
of the least frequently sold drink, keeping the first one in the
record when counts tie? The dictionary is non-empty. What would a
useful answer be if there were no recorded drinks?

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
`cocoa`. `soda` has the same count, and `<` keeps the first one it finds.
Starting from `"tea"` works because `"tea"` is a key. Starting from `""`
would stop with a `KeyError` on the first comparison.
```

## 7. By first letter

Could we construct `groups`, a *dictionary*{.term} whose values are
*lists*{.term} of words grouped by first letter? Assume each word is
non-empty. How could we check that every input word appears in the
appropriate group?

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

## 8. Counting a vote

A class voted for the colour of a poster. Could we construct `votes`,
a dictionary of counts for the colours that occur in `ballots`? A useful
check is that the sum of those counts equals the number of ballots.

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
`{'red': 3, 'blue': 2, 'green': 1}`. The loop does not need to know the
colours before it starts. A new one gets a count the first time it
appears.
```

## 9. Two lists into one dictionary

A phrasebook is represented by two equally long lists in matching
order, with distinct Irish words. Could we construct `phrasebook`, a
dictionary whose *key*{.term} is each Irish word and whose *value*{.term}
is the corresponding English word? What assumptions would break if we
added an alternative translation for an existing word?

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

## 10. List or dictionary

For each of these, would you use a list or a dictionary, and why?

1. The moves in a game of chess, in the order they were played.
2. The phone number of each person in your contacts.
3. How many times each word appears in a book.
4. The high scores on a game's leaderboard, best first.

<details class="dl-answer"><summary>one way to answer</summary>

1. A list, because the order matters. 2. A dictionary, if we have a unique identifier for each contact.
Names alone can collide, and a person may have multiple phone numbers. 3. A dictionary. Each word is a key, and its
count the value. 4. A list, because the order matters, though each entry might
be a small dictionary holding a name and a score.

</details>

## 11. Letting things through

<div class="dl-world" data-world="secret-messages">

This key contains a partial mapping of characters. Could we write
`decode(message, key)` to substitute characters that are keys and
preserve all others, including spaces? How could we test that applying
the mapping leaves the message length unchanged?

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
`key.get(character, character)` gives the character's decoded letter if
it is a key, and the character itself if it is not.
```

```solution
key = {"W": "B", "T": "E", "Q": "A", "R": "D"}

def decode(message, key):
    plain = ""
    for character in message:
        plain = plain + key.get(character, character)
    return plain
---
The default in `.get()` can be the thing being looked up. Here that means
"if there is no code for it, leave it alone".
```

</div>

<div class="dl-world" data-world="pixel-art">

A picture's rows are strings of characters, and `shades` joins each
character to a brightness. Could we write `brightness(row, shades)` to return a list of brightness
values, with 0 for characters not present in `shades`? What would happen
if a row contained an unrecognised symbol or a symbol explicitly
mapped to 0?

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
`shades.get(character, 0)` gives the character's brightness if it is a
key, and 0 if it is not.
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
both unknown, so both are black. Is black a good choice? A default of 0 can be appropriate for a blank space, but it can also
conceal an unexpected symbol. Could we use a stricter contract for a
picture editor that needs to report invalid characters?
```

</div>

## 12. From earlier: two names for one dictionary

From *Comprehensions, grids and aliasing*.

```python exec
id: from-earlier-two-names-1
sizes = {"S": "small"}
spare = sizes
spare["M"] = "medium"
print(sizes)
```

```predict
What will it print?

- {'S': 'small'}
  - Only `spare` was changed.
- {'S': 'small', 'M': 'medium'}
  - `sizes` and `spare` are two names for one dictionary.
```

<details class="dl-answer"><summary>why</summary>

`{'S': 'small', 'M': 'medium'}`. A dictionary is *mutable*{.term}, like a
list, so the same thing happens. `spare = sizes` gives one dictionary a
second name. `spare = dict(sizes)` creates a separate dictionary, but its values
are still references to the original objects. Here the values are
strings. How would a value that was itself a list behave?

</details>

## 13. From earlier: counting from 1

From *Lists and looping over them*.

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

`3 Z`. The second number given to `enumerate()` is where the counting
starts. The list's own *indexes*{.term} are still 0 to 2.

</details>

## 14. From earlier: which error

From *Reading an error message*. Which error does each of these raise?

- (a) `int("12.5")`
- (b) `[1, 2, 3][3]`
- (c) `"12" + 5`

<details class="dl-answer"><summary>answer</summary>

(a) A `ValueError`, because `int()` cannot interpret that string as an integer literal. `float("12.5")` works. (b) An `IndexError`,
because three *elements*{.term} have indexes 0 to 2. (c) A `TypeError`, because
`+` will not join a string to a number.

</details>
