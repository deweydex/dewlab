---
title: "Lists and looping over them"
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  lists-ordered-collections:
    covers: [MIT-6.3]
  changing-a-list:
    covers: [MIT-6.3]
  building-lists-with-loops:
    covers: [MIT-6.3, MIT-6.5]
  looping-over-lists:
    covers: [MIT-6.5, MIT-6.7]
---

# Lists and looping over them

Until now, we have worked with individual values and strings of characters.
Suppose we wanted to work with the words of a message individually. The
next cell groups four words together under one name. Which word do you
expect `words[1]` to select?

```python exec
id: a-list-of-words-1
words = ["MEET", "ME", "AT", "NOON"]
print(words[1])
```

```predict
What output do you expect?

- MEET
  - It is the first word in the list.
- ME
  - Python counts the positions from 0, so 1 is the second word.
- An error
  - A list has no word 1, only a first word.
```

The output is `ME`, the second word. Python numbers positions from zero.
Grouping values in a list lets our *programs*{.term} work with a whole
collection: the words of a sentence, the prices in a shop or the pixels
in a picture. We'll explore how to select, change and process individual
values without losing track of the collection they belong to.

## Lists: ordered collections

A *list* is an ordered collection of values. In Python, we can write a
list using square brackets around comma-separated values. Each item is
called an *element*. The function `len()` counts the elements in a list,
just as `len()` applied to a string counts its characters.

```python exec
id: lists-ordered-collections-1
letters = ["A", "L", "G", "O", "R", "I", "T", "H", "M", "S"]
print(letters)
print(len(letters))
```

Each element has a position, called its *index*. Python uses *zero-based
indexing*: the first element has index 0, and the last of ten has index 9.
Negative indices count backwards from the end, beginning with -1 for the
last element. Which pairs of expressions in the cell below refer to the
same letter?

```python exec
id: lists-ordered-collections-2
print(letters[0])     # the first element
print(letters[9])     # the last of ten
print(letters[-1])    # the last, counted from the end
print(letters[-2])    # the one before it
```

Strings support indexing in the same way. In `"NOON"`, indices 0 and -1
both select the character `"N"`, although they refer to different positions.
What index would select the last element of any non-empty list using
`len()`? What happens if that index is increased by one?

### Taking a slice

Sometimes we want several consecutive elements rather than just one.
A *slice* selects a portion of a list, with a colon separating the start
and stop in the brackets. Which letters do you expect the next cell
to select?

```python exec
id: lists-ordered-collections-3
print(letters[2:5])
```

```predict
What output do you expect?

- ['G', 'O', 'R']
  - A slice stops before its second number.
- ['G', 'O', 'R', 'I']
  - From index 2 to index 5 is four letters: 2, 3, 4 and 5.
- ['L', 'G', 'O', 'R']
  - Counting from 1, the second letter is L.
```

The result is `['G', 'O', 'R']`: three elements. A useful way to picture
slicing is to imagine cuts between the elements. The start and stop
indices describe the boundaries of the portion we want.

```python exec
id: lists-ordered-collections-4
print(letters[2:5])
print(letters[:3])     # no first number: from the start
print(letters[7:])     # no second number: to the end
```

![The ten letters A, L, G, O, R, I, T, H, M and S in a row. Above each one is its index, 0 to 9. Below, along the boundaries between them, are the eleven cut positions, 0 to 10, offset from the indices above. Underneath, each of the three slices is drawn as a band running between the two cuts it names: 2 to 5 takes G, O and R; the start-to-3 slice takes A, L and G; and the 7-to-end slice takes H, M and S.](where-the-cuts-are.svg)

Ten elements have eleven possible cut positions. For the positive indices
shown here, `letters[2:5]` selects everything from the cut before G to the
cut before I. This includes the element at index 2 and excludes the one
at index 5. As with `range()`, the second number is an exclusive boundary.

The slices `letters[:3]` and `letters[3:]` meet at the same cut, so together
they contain every element in its original order. Could we choose any
other cut and put the two resulting lists back together? In the cell
above, we can also investigate the boundary cases `letters[:0]` and
`letters[10:]`. What do we expect each to contain?

## Changing a list

Lists are *mutable*: we can change their contents after creating them.
The next cell makes two kinds of change. One replaces an element at an
existing index; the other adds an element to the end. Which of these
operations changes the length of the list?

```python exec
id: changing-a-list-1
letters = ["A", "L", "G", "O", "R", "I", "T", "H", "M", "S"]
letters[0] = "a"       # replace the first element
print(letters)
letters.append("!")    # add one element at the end
print(letters)
print(len(letters))
```

The method `append()` adds an element to the existing list and returns
`None`. Replacing an element, by contrast, leaves the length unchanged.
Strings also support indexing. What happens when we attempt an indexed
assignment on a string in the next cell?

```python exec
id: changing-a-list-2
word = "NOON"
word[0] = "M"
print(word)
```

```predict
What output do you expect?

- MOON
  - A string is indexed like a list, so it changes like one.
- NOON
  - Python leaves the string as it was, and continues.
- An error
  - A string cannot be changed once it is made.
```

Python raises a `TypeError`: `'str' object does not support item
assignment`. Strings are *immutable*, so changing the text means creating
a new string. The expression `"M" + word[1:]` combines the new first
character with the remaining characters of the original. How could we
use a similar expression to replace a character in the middle?

### Your turn

<div class="dl-world" data-world="secret-messages">

A spy has already prepared a message, but the meeting arrangements have
changed. The list in the next cell contains the original words. Could we
revise the message so that `"STATION"` replaces `"BRIDGE"` and `"TONIGHT"` appears
at the end?

We can inspect the revised message in three ways:

- The first word.
- The last word.
- A slice containing `"BY"`, `"THE"` and `"STATION"`.

Which of those expressions would still work if we appended another word?

```python exec
id: your-turn-1--secret-messages
message = ["MEET", "ME", "BY", "THE", "BRIDGE"]

print(message)
```

```inputs
message
```

```hint
Which index is `"BRIDGE"` at? And which cut comes just before `"BY"`, and
which just after `"STATION"`?
```

```solution
message = ["MEET", "ME", "BY", "THE", "BRIDGE"]
message[4] = "STATION"
message.append("TONIGHT")
print(message[0])
print(message[-1])
print(message[2:5])
print(message)
---
`message[-1]` finds the last word however long the message grows, so
nobody has to count it.
```

</div>

<div class="dl-world" data-world="pixel-art">

A row of pixels in the cell below contains seven brightness values, from
0 (black) to 255 (white). Our next investigation involves examining part of the row, extending
the list and examining the result. The order matters:

1. Display the middle three pixels and the last pixel of the original row.
2. Make the first pixel white and append a black pixel.
3. Display the modified row.

What would change if we extended the row before inspecting its middle
section?

```python exec
id: your-turn-1--pixel-art
row = [0, 40, 80, 120, 160, 200, 240]

print(row)
```

```inputs
row
```

```hint
Seven pixels have eight cuts, from 0 to 7. Which two cuts are either side
of the middle three?
```

```solution
row = [0, 40, 80, 120, 160, 200, 240]
print(row[2:5])
print(row[-1])
row[0] = 255
row.append(0)
print(row)
---
The middle three are `[80, 120, 160]`, and the last pixel is 240. Printing
them first matters: after `append()`, the row has eight pixels, and no three
are in the middle.
```

</div>

## Building lists with loops

An empty list, `[]`, is a useful starting point when we want to collect
values during a calculation. The *loop*{.term} below builds the alphabet
using `chr()` from
[Variables, data types and text](tutorial:storing-and-computing).
What will the list contain after three iterations? How many elements will
we have when the loop ends?

```python exec
id: building-lists-with-loops-1
alphabet = []
for number in range(26):
    alphabet.append(chr(ord("A") + number))
print(alphabet)
print(len(alphabet))
```

```predict
type: number

How long will the list be?
```

The first three iterations produce `['A', 'B', 'C']`, and the completed
list contains 26 letters. This is another example of the
*accumulator pattern*{.term} from
[Repeating steps with loops](tutorial:repeating-yourself): instead of
adding numbers to a running total, we append elements to a growing
collection.

### Your turn

<div class="dl-world" data-world="secret-messages">

A cipher table can be represented by two lists: the plain alphabet and
its shifted counterpart. In the cell below, our goal is to build the
second list, `shifted`. With a shift of 3, the new list should begin with `"D"`,
`"E"`, `"F"` and end with `"A"`, `"B"`, `"C"`.

How could we use the index of a letter in the plain alphabet to look up
its replacement? Would the same program work for a negative shift?

```python exec
id: your-turn-2--secret-messages
shift = 3
shifted = []

print(shifted)
```

```inputs
shifted
```

```hint
Which letter of the plain alphabet belongs at position `number` of
`shifted`, when everything moves `shift` places along? What should happen
when `number + shift` goes past 25?
```

```solution
shift = 3
shifted = []
for number in range(26):
    shifted.append(chr((number + shift) % 26 + ord("A")))
print(shifted)
---
`% 26` takes the last three positions back round to A, B and C. Try a
shift of 13: that table undoes itself, because 13 and 13 make 26.
```

</div>

<div class="dl-world" data-world="pixel-art">

An eight-bit brightness value ranges from 0 to 255. We can deliberately
use wraparound to generate a repeating pattern of brightnesses. In the
cell below, could we build `glow`, a list of eight pixels starting at 0
and increasing by `increase` (initially 60) at each position, wrapping
around at 256?

Which pixel first wraps around? What pattern would an increase of 128
produce?

```python exec
id: your-turn-2--pixel-art
increase = 60
glow = []

print(glow)
```

```inputs
glow
```

```hint
With no limit, pixel number `step` would be worth `step * increase`. What
does `%` do to a number that has gone past a limit?
```

```solution
increase = 60
glow = []
for step in range(8):
    glow.append((step * increase) % 256)
print(glow)
---
The sixth pixel would be 300, and `% 256` takes it back round to 44. A
byte has 256 possible unsigned values. Here `% 256` explicitly gives us
the wraparound behaviour; Python integers themselves can exceed 255.
```

</div>

## Looping over lists

A `for` loop can visit each element of a list directly, one at a time,
in order.

```python exec
id: looping-over-lists-1
words = ["MEET", "ME", "AT", "NOON"]
for word in words:
    print(word, len(word))
```

The string method `.split()` creates a list of words by separating text
at whitespace (spaces, tabs or line breaks). For instance,
`"MEET ME AT NOON".split()` gives
`['MEET', 'ME', 'AT', 'NOON']`.

For tasks where the position matters as much as the value, `enumerate()`
provides both. Each iteration supplies a pair: an index and its element.

```python exec
id: looping-over-lists-2
words = ["MEET", "ME", "AT", "NOON"]
for index, word in enumerate(words):
    print(index, word)
```

What difference would `enumerate(words, 1)` make in the cell above?
Would the resulting counts still be suitable as indexes into `words`?

<details class="dl-answer"><summary>What each line does</summary>

- `enumerate(words)` gives the pairs `0, "MEET"`, then `1, "ME"`, and so
  on, one pair each time round.
- `for index, word in` splits each pair: the first value goes into
  `index`, and the second into `word`.
- `print(index, word)` shows both. With `enumerate(words, 1)`, the
  counting starts at 1 instead of 0, and the words stay the same.

</details>

There is a second way to get the same pairs: loop over every index, and
look each element up.

```python exec
id: looping-over-lists-3
words = ["MEET", "ME", "AT", "NOON"]
for index in range(len(words)):
    print(index, words[index])
```

Both examples produce the same pairs. Using `enumerate()` expresses the
idea of visiting each element alongside its index directly.
`range(len(words))` gives us the indices themselves, which is particularly
useful if we need to compare neighbouring elements.

If a loop looks up the next element at `index + 1`, what happens when
`index` identifies the last element? How could we choose a range that visits each
adjacent pair exactly once?

### Your turn

<div class="dl-world" data-world="secret-messages">

Counting the E's in a message tells us how frequently the letter appears.
Keeping their positions tells us something about the message's structure,
too. In the next cell, could we build `places`, a list containing the
index of every `"E"` in `message`? What would a message with no E's produce?

```python exec
id: your-turn-3--secret-messages
message = "MEET ME BY THE OLD TREE"
places = []

print(places)
```

```inputs
places
```

```hint
`enumerate()` works on a string too, one character at a time. When the
character is an E, what goes into `places`?
```

```solution
message = "MEET ME BY THE OLD TREE"
places = []
for index, letter in enumerate(message):
    if letter == "E":
        places.append(index)
print(places)
---
There are six, at `[1, 2, 6, 13, 21, 22]`. The spaces have positions too,
which is why the second word's E is at 6.
```

</div>

<div class="dl-world" data-world="pixel-art">

Imagine a sensor that reports the brightness at each position in a row.
In the cell below, our goal is to use a loop to find the index of a
brightest pixel and store it as `brightest`. The example contains two
pixels of equal maximum brightness. Which should our program choose?
Could we design the search to prefer either the first or the last?

```python exec
id: your-turn-3--pixel-art
row = [30, 90, 250, 120, 250, 60]
brightest = 0

print(brightest)
```

```inputs
brightest
```

```hint
Keep the index of the brightest pixel so far. Each time round, is this
pixel brighter than the one at that index?
```

```solution
row = [30, 90, 250, 120, 250, 60]
brightest = 0
for index, value in enumerate(row):
    if value > row[brightest]:
        brightest = index
print(brightest)
---
The output is 2. Two pixels have a brightness of 250. Using `>` retains
the first index at which the maximum occurs; using `>=` retains the last
and gives 4. Either choice meets the original task. A function's
contract could specify which index the caller should expect.
```

</div>

### Your turn: adding up a list

<div class="dl-world" data-world="secret-messages">

The message below has already been separated into words. Could we use an
accumulator loop to find the total number of letters and store it as
`total`? The words themselves are the input, so the same code should
work if the message contains more or fewer words.

```python exec
id: your-turn-4--secret-messages
words = ["MEET", "ME", "BY", "THE", "OLD", "TREE"]
total = 0

print(total)
```

```inputs
total
```

```solution
words = ["MEET", "ME", "BY", "THE", "OLD", "TREE"]
total = 0
for word in words:
    total = total + len(word)
print(total)
---
18. Each time round, the loop adds one word's length to the running total.
```

</div>

<div class="dl-world" data-world="pixel-art">

A single number summarising the brightness of a row could help us compare
pictures. In the next cell, we can use a loop to accumulate the brightness
values and calculate their mean, stored as `average`. What happens when
all the pixels have the same brightness? For an empty row, is there a
mean to calculate?

```python exec
id: your-turn-4--pixel-art
row = [30, 90, 250, 120, 250, 60]
total = 0
average = 0

print(average)
```

```inputs
average
```

```solution
row = [30, 90, 250, 120, 250, 60]
total = 0
for value in row:
    total = total + value
average = total / len(row)
print(average)
---
The total is 800, and the average about 133.3. Dividing by `len(row)`, and
not by 6, keeps the code right when the row changes length.
```

</div>

## Looking back

The exclusive stopping boundary links slicing and `range()`.
`letters[0:len(letters)]` selects the entire list, while
`range(len(letters))` visits all of its valid indices. Why does the list's length make a useful stopping boundary, even though
that number is not a valid index?

The following challenges explore a different idea: separating alternating
elements and recovering the original sequence.

<div class="dl-world" data-world="secret-messages">

A two-rail fence cipher writes the letters of a message alternately on
two rails, then reads the top rail followed by the bottom. The top rail
contains the even indices; the bottom contains the odd indices.

Could we encode the message in the cell below and recover the original
from the encoded text alone? How many letters belong to each rail when
the original message has an odd length? A round-trip test with messages
of several lengths would help us check our decoding rule.

```python challenge
# A rail-fence cipher: even indexes on the top rail, odd on the bottom.
message = "MEETMEATNOON"
top = []
bottom = []
# Fill the two rails with a loop, then join them into one coded message.
# Can you get the message back from the coded one?
```

</div>

<div class="dl-world" data-world="pixel-art">

Imagine sending a row of pixels across two channels, alternating which
channel receives each pixel. In the cell below, we can collect pixels from
even and odd indices into separate lists. Could we weave the two lists
back into the original row? What would our reconstruction need to do when
the lists have different lengths?

```python challenge
# Split a row: even indexes into one list, odd indexes into the other.
row = [0, 40, 80, 120, 160, 200, 240, 255]
even_pixels = []
odd_pixels = []
# Fill the two lists with a loop, then weave them back into one row.
# Can you get the original row back?
```

</div>

The next page,
[Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids),
writes these loops on one line, keeps a whole grid in a list of lists,
and shows what happens when two names share one list.

## Where to read more

These resources explore lists from several perspectives, including their
implementation and their use in Python programs.

Downey, A. B. (2015). *Think Python: How to Think Like a Computer Scientist*
(2nd ed.). Green Tea Press. Free at <https://greenteapress.com/wp/think-python-2e/>.
Chapter 10, "Lists", covers indexing, slicing and looping at greater length,
with exercises.

Python Software Foundation. *The Python Tutorial*, section 3.1.3, "Lists".
<https://docs.python.org/3/tutorial/introduction.html#lists>. This is the official
introduction to lists, including slicing with a step, which this page leaves
for the practice.

Reducible (2019). *What if you had to invent a dynamic array?*
<https://www.youtube.com/watch?v=5AllG-i_yto>. This video shows what a Python
list does underneath, so that adding to the end stays quick however long the list
grows. About fourteen minutes.
