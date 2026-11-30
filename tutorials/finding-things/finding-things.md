---
title: "Searching a list: linear and binary search"
year: "2026-2027"
version: 2026.10.10.2
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  linear-search-the-straightforward-approach:
    covers: [MIT-6.8, CMPS-LO5]
  binary-search-the-power-of-sorted-data:
    covers: [MIT-6.8, CMPS-LO5]
  divide-and-conquer:
    covers: [MIT-6.6]
---

# Searching a list: linear and binary search

How quickly could we find a hidden number between 1 and 100? The first
cell chooses a secret number. Each time we change `guess` in the second
cell and run it, the computer tells us whether we're too high, too low
or correct. We can keep the same secret while trying different guesses.

```python exec
id: guess-my-number-1
import random
secret = random.randint(1, 100)
tries = 0
print("I am thinking of a whole number from 1 to 100.")
```

```python exec
id: guess-my-number-2
guess = 50
tries = tries + 1
if guess == secret:
    print("Yes!", guess, "it is. That took", tries, "tries.")
elif guess < secret:
    print("Higher than", guess)
else:
    print("Lower than", guess)
```

How many guesses did you need? What information did each answer give you?
We could start another game with a different strategy and compare the
number of guesses.

One possible strategy is to start at 50, then guess the middle of the
remaining range. Each unsuccessful guess eliminates at least half the
remaining candidates (rounding down when necessary). Could we describe
that strategy precisely enough for a computer to follow it?

## Linear search: the straightforward approach

In the *search problem*, we want to locate a target in a collection.
*Linear search* checks each *element*{.term} in turn until it finds a
match or reaches the end. Imagine looking for a friend's name on a guest
list that has no particular order. What information would let us rule
out any entry without checking it?

```
FOR each index i in the list:
    IF items[i] equals the target:
        RETURN i
RETURN -1, because the target is not there
```

### Your turn

Our *pseudocode*{.term} describes a function `linear_search(items, target)`.
Its result should be the *index*{.term} of the first matching element, or
`-1` if none exists. The test cases below include an empty list and an
absent target. What would be a useful test with repeated elements?
Remember that `-1` is a valid Python index, so a caller needs to check
for the sentinel before using the result to index the list.

```python exec
id: your-turn-1
names = ["OTTER", "HERON", "BADGER", "WREN", "HARE", "STOAT"]

def linear_search(items, target):
    return -1
```

```inputs
guess: yes
linear_search(names, "WREN")
linear_search(names, "OTTER")     # the first one
linear_search(names, "FOX")       # not there
linear_search([], "FOX")          # an empty list
```

```hint
`for index in range(len(items)):` visits every index. Where does the
`return -1` go, so that it runs only once the whole list has been checked?
```

```solution
names = ["OTTER", "HERON", "BADGER", "WREN", "HARE", "STOAT"]

def linear_search(items, target):
    for index in range(len(items)):
        if items[index] == target:
            return index
    return -1
---
The `return -1` sits after the loop, not inside it. Inside the loop, as an
`else`, it would give up after checking only the first element.
```

### How much work is linear search?

With 10 items, linear search might inspect all 10. With a million, it
might inspect a million. The worst-case number of inspections grows
linearly with the number of items, $n$. We describe this upper bound as
$O(n)$ (big O of n). Doubling the length doubles the worst-case count.
A target at the first position, by contrast, requires just one look.

### Your turn

Each inspection in a linear search compares an element with the target.
The next task has 24 elements and asks us to record the number of
inspections in `looks`, including the matching element. For this first
experiment, the target is guaranteed to occur. Afterwards, how could we
extend the loop to cope with a missing target or an empty collection?

<div class="dl-world" data-world="secret-messages">

A codebreaker is searching an encrypted string for its first `"Q"`.
A `while` loop could advance `position` until `coded[position]` matches
the target. How will `looks` change as we move through the message?

```python exec
id: counting-linear-looks--secret-messages
coded = "WKH NHB LV XQGHU WKH PDW"
target = "Q"
position = 0
looks = 1

print(looks)
```

```inputs
looks
```

```hint
`looks` starts at 1, because the first letter is always checked. While
`coded[position]` is not the target, what two numbers change before the next
look?
```

```solution
coded = "WKH NHB LV XQGHU WKH PDW"
target = "Q"
position = 0
looks = 1
while coded[position] != target:
    position = position + 1
    looks = looks + 1
print(looks)
---
13: the `"Q"` is at position 12, and the 13th look finds it. A space counts
as a character here, so there are 24 positions. A missing target would
require 24 looks in a complete search; this particular loop would raise
an `IndexError` when it runs beyond the end.
```

</div>

<div class="dl-world" data-world="pixel-art">

Our row of 24 pixels contains brightnesses in no particular order. We
want to find the first fully lit pixel, with value `255`. A `while` loop
could advance `position` until `row[position]` matches the target. Where
would the search stop if several pixels have that brightness?

```python exec
id: counting-linear-looks--pixel-art
row = [0, 10, 0, 0, 30, 0, 0, 0, 0, 20, 0, 0, 255, 0, 0, 0, 40, 0, 255, 0, 0, 10, 0, 0]
target = 255
position = 0
looks = 1

print(looks)
```

```inputs
looks
```

```hint
`looks` starts at 1, because the first pixel is always checked. While
`row[position]` is not the target, what two numbers change before the next
look?
```

```solution
row = [0, 10, 0, 0, 30, 0, 0, 0, 0, 20, 0, 0, 255, 0, 0, 0, 40, 0, 255, 0, 0, 10, 0, 0]
target = 255
position = 0
looks = 1
while row[position] != target:
    position = position + 1
    looks = looks + 1
print(looks)
---
13: the first `255` is at position 12, and the 13th look finds it. The
second `255`, at position 18, is never reached. A complete search for a missing target would need all 24 looks. This
particular loop assumes a match exists and would run past the end if it
did not.
```

</div>

## Binary search: the power of sorted data

The alphabetical order of a paper dictionary provides information a
guest list may lack. Opening near the middle lets us decide whether to
look earlier or later. Each new lookup can narrow the range further.

This is *binary search*. The version below assumes the data is
*sorted* in ascending order, using the same comparison rule as the
search. We maintain a range of indices that could still contain the
target:

1. Remember the part of the list that is still possible. Two indexes
   mark its ends: `low` and `high`.
2. Look at the middle element, at index `mid`.
3. If the middle element is the target, we are done.
4. If the target is smaller, search the left half: set `high = mid - 1`.
5. If the target is larger, search the right half: set `low = mid + 1`.
6. Repeat from step 2, until the target is found, or nothing is left.

![Four passes over a fifteen-item sorted list, searching for 3. The
range still to search shrinks from fifteen cells to seven, then three, then one, with low,
mid and high marked under it each time.](range-collapsing.svg)

The shaded range in the diagram shrinks from fifteen cells to seven,
then three, then one. Two properties matter: if the target exists, it
remains in the candidate range, and every unsuccessful iteration makes
that range smaller. `mid - 1` and `mid + 1` exclude the element just
checked. What would happen in a one-element range if we used `mid`
instead? Could the *loop*{.term} keep running without making progress?

### Your turn

Here is the pseudocode, with three gaps:

```
SET low = 0
SET high = length of list - 1
WHILE low <= high:
    SET mid = (low + high) // 2
    IF items[mid] equals target:
        ???
    ELIF target < items[mid]:
        ???
    ELSE:
        ???
RETURN -1
```

Could we complete the pseudocode and turn it into `binary_search(items,
target)`? The function has the same result convention as linear search.
Try tracing `low`, `mid` and `high` for a missing target before testing
your code. With duplicate elements, do we need the first match or simply
any match? This version promises any match.

```python exec
id: your-turn-2
sorted_numbers = [3, 7, 11, 15, 19, 23, 27, 31, 35, 40, 42, 55, 68, 72, 89]

def binary_search(items, target):
    return -1
```

```inputs
guess: yes
binary_search(sorted_numbers, 31)
binary_search(sorted_numbers, 20)     # not there
binary_search(sorted_numbers, 3)      # the first element
binary_search(sorted_numbers, 89)     # the last element
```

```hint
The three gaps are: return `mid`; move `high` to just before `mid`;
move `low` to just after `mid`. Why just before and just after, and not
`mid` itself?
```

```solution
sorted_numbers = [3, 7, 11, 15, 19, 23, 27, 31, 35, 40, 42, 55, 68, 72, 89]

def binary_search(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        elif target < items[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1
---
31 is found at once: it is exactly in the middle. 3 and 89 each take four
looks, the picture's four rows. `mid` has been checked already, so the new
range leaves it out. With `high = mid`, the range could stop shrinking.
```

### Your turn

The next task uses binary search as a building block in another program.
Your own `binary_search` function can go at the top of the task cell; the
version in the fold is also available if you want to focus on the new
problem.

<details class="dl-answer"><summary>a binary_search you can paste</summary>

```python
def binary_search(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        elif target < items[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1
```

</details>

<div class="dl-world" data-world="secret-messages">

A codebreaker has a coded word, and does not know the Caesar shift. The
codebreaker tries every shift from 0 to 25, and checks each decoding against
a list of English words in alphabetical order. Python compares these uppercase English strings lexicographically,
which matches their alphabetical order here.
The cell has `decode(word, shift)`, which undoes one shift. Can you set
`found` to a list of the shifts whose decoding is in `words`, using
`binary_search`?

```python exec
id: your-turn-3--secret-messages
words = ["AND", "ARE", "BIRD", "BRIDGE", "CODE", "DOOR", "EAST", "FROM",
         "HELLO", "HOUSE", "KEY", "LETTER", "MEET", "NIGHT", "NOON",
         "OTTER", "SPY", "THE", "TREE", "WEST"]

def decode(word, shift):
    plain = ""
    for letter in word:
        plain = plain + chr((ord(letter) - ord("A") - shift) % 26 + ord("A"))
    return plain

coded = "KHOOR"
found = []

print(found)
```

```inputs
found
```

```hint
Loop over the shifts, `range(26)`. For each one, decode the word, and ask
`binary_search(words, ...)` whether it is there. It is there when the
result is not `-1`, and then you can append the shift to `found`.
```

```solution
words = ["AND", "ARE", "BIRD", "BRIDGE", "CODE", "DOOR", "EAST", "FROM",
         "HELLO", "HOUSE", "KEY", "LETTER", "MEET", "NIGHT", "NOON",
         "OTTER", "SPY", "THE", "TREE", "WEST"]

def decode(word, shift):
    plain = ""
    for letter in word:
        plain = plain + chr((ord(letter) - ord("A") - shift) % 26 + ord("A"))
    return plain

def binary_search(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        elif target < items[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1

coded = "KHOOR"
found = []
for shift in range(26):
    if binary_search(words, decode(coded, shift)) != -1:
        found.append(shift)
print(found)
---
`[3]`: shift 3 gives HELLO. A real word list has tens of thousands of
words. With 30,000 sorted words, binary search needs at most 15 inspections per
lookup, whereas linear search might need all 30,000. Here we perform 26
lookups. A small word list can miss a perfectly valid decoding; a match
is a candidate, rather than proof of the correct shift.
```

</div>

<div class="dl-world" data-world="pixel-art">

A picture 100 pixels wide and 100 tall has 10,000 pixels. Number them
along each row, so the pixel at `row` and `column` is number
`row * 100 + column`. This picture is a diagonal line, and `lit` is the
sorted list of the numbers of its lit pixels. Is the pixel at each point in
`points` lit? Can you set `answers` to a list of `True` or `False`, one for
each point, using `binary_search`?

```python exec
id: your-turn-3--pixel-art
lit = [row * 100 + row for row in range(100)]
points = [[42, 42], [42, 43], [0, 0], [99, 99], [50, 49]]
answers = []

print(answers)
```

```inputs
answers
```

```hint
Loop over `points`. For each one, find its number, `row * 100 + column`.
Is that number in `lit`? It is when `binary_search` does not return `-1`,
and then you can append `True` to `answers`.
```

```solution
def binary_search(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        mid = (low + high) // 2
        if items[mid] == target:
            return mid
        elif target < items[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return -1

lit = [row * 100 + row for row in range(100)]
points = [[42, 42], [42, 43], [0, 0], [99, 99], [50, 49]]
answers = []
for row, column in points:
    answers.append(binary_search(lit, row * 100 + column) != -1)
print(answers)
---
`[True, False, True, True, False]`. Keeping only the lit pixels, in order,
saves space when most of a picture is empty. Binary search needs at most 7
looks among these 100.
```

</div>

### How much work is binary search?

Each unsuccessful inspection leaves at most half the candidates, rounded
down. Starting with 1,000,000 items, the remaining range is bounded by:

| After | Items left to search |
|---|---|
| 1 step | 500,000 |
| 2 steps | 250,000 |
| 10 steps | 976 |
| 19 steps | 1 |
| 20 steps | 0 |

Binary search needs at most 20 inspections on a million items, while
linear search might need a million. For a non-empty list of length $n$,
the maximum is $\lfloor\log_2 n\rfloor + 1$. The growth rate is
$O(\log n)$: doubling the length adds at most one inspection to the
worst case. Here we count inspected elements rather than each individual
Python comparison operator.

If the data is already sorted, we can use binary search immediately.
Otherwise we must also account for sorting and maintaining that order.
For a single lookup in unsorted data, linear search may be preferable;
repeated lookups can justify the initial sorting cost.

### Your turn

The table promises at most about 20 looks for a million items. Does a real
list keep the promise? The cell has `count_looks(items, target)`, which does
what `binary_search` does, and gives back the number of looks it made. It
comes in the world you chose. Can you set `most` to the largest number of
looks it needs, over every item in the list as the target?

<div class="dl-world" data-world="secret-messages">

The list is `words`, the 20 English words in alphabetical order that a
codebreaker checks each decoding against. Make each word the target in turn,
and keep the largest count.

```python exec
id: counting-binary-looks--secret-messages
words = ["AND", "ARE", "BIRD", "BRIDGE", "CODE", "DOOR", "EAST", "FROM",
         "HELLO", "HOUSE", "KEY", "LETTER", "MEET", "NIGHT", "NOON",
         "OTTER", "SPY", "THE", "TREE", "WEST"]

def count_looks(items, target):
    looks = 0
    low = 0
    high = len(items) - 1
    while low <= high:
        looks = looks + 1
        mid = (low + high) // 2
        if items[mid] == target:
            return looks
        elif target < items[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return looks

most = 0

print(most)
```

```inputs
most
```

```hint
Loop over `words`, with `for word in words:`. For each word, ask
`count_looks(words, word)`. When is the count larger than `most`, and what
should `most` become then?
```

```solution
words = ["AND", "ARE", "BIRD", "BRIDGE", "CODE", "DOOR", "EAST", "FROM",
         "HELLO", "HOUSE", "KEY", "LETTER", "MEET", "NIGHT", "NOON",
         "OTTER", "SPY", "THE", "TREE", "WEST"]

def count_looks(items, target):
    looks = 0
    low = 0
    high = len(items) - 1
    while low <= high:
        looks = looks + 1
        mid = (low + high) // 2
        if items[mid] == target:
            return looks
        elif target < items[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return looks

most = 0
for word in words:
    looks = count_looks(words, word)
    if looks > most:
        most = looks
print(most)
---
5. In the worst case, four unsuccessful looks reduce the range to one
word, and one more look checks it.
Linear search could need all 20 for one word.
```

</div>

<div class="dl-world" data-world="pixel-art">

The list is `lit`, the 100 numbers of a diagonal line's lit pixels, in
order. Make each number the target in turn, and keep the largest count.

```python exec
id: counting-binary-looks--pixel-art
lit = [row * 100 + row for row in range(100)]

def count_looks(items, target):
    looks = 0
    low = 0
    high = len(items) - 1
    while low <= high:
        looks = looks + 1
        mid = (low + high) // 2
        if items[mid] == target:
            return looks
        elif target < items[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return looks

most = 0

print(most)
```

```inputs
most
```

```hint
Loop over `lit`, with `for number in lit:`. For each number, ask
`count_looks(lit, number)`. When is the count larger than `most`, and what
should `most` become then?
```

```solution
lit = [row * 100 + row for row in range(100)]

def count_looks(items, target):
    looks = 0
    low = 0
    high = len(items) - 1
    while low <= high:
        looks = looks + 1
        mid = (low + high) // 2
        if items[mid] == target:
            return looks
        elif target < items[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return looks

most = 0
for number in lit:
    looks = count_looks(lit, number)
    if looks > most:
        most = looks
print(most)
---
7. Six halvings take 100 pixels down to 1, and one more look checks it.
Linear search could need all 100 for one number.
```

</div>

## Divide and conquer

Binary search illustrates a divide-and-conquer strategy in the design
of *algorithms*{.term}: divide the problem into smaller parts. More
precisely, it is decrease-and-conquer, because we can discard one part
and continue with just the other. In sorting, we'll also encounter
algorithms that need to solve both parts and combine their results.

In the game at the top of this page, what is the largest number of guesses
you could need, if you always guess the middle of what is left? How do you
know?

<details class="dl-answer"><summary>answer</summary>

You could need seven. After each unsuccessful guess, at most 50, 25,
12, 6, 3 and then 1 candidate remains. The seventh guess checks that
last candidate. Six guesses can cover at most $2^6 - 1 = 63$ possible
secrets; seven can cover $2^7 - 1 = 127$.

</details>

## Putting it together

The next cell counts inspections of list elements for both searches,
using the same target and list. The list holds 334 multiples of 3 from
0 through 999, and the target is 600. Could we predict the count for
linear search and trace the sequence of middle elements for binary search?
The code labels each inspection a comparison.

```python exec
id: putting-it-together-1
def linear_search_counted(items, target):
    comparisons = 0
    for index in range(len(items)):
        comparisons = comparisons + 1
        if items[index] == target:
            return comparisons
    return comparisons

def binary_search_counted(items, target):
    comparisons = 0
    low = 0
    high = len(items) - 1
    while low <= high:
        comparisons = comparisons + 1
        mid = (low + high) // 2
        if items[mid] == target:
            return comparisons
        elif target < items[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return comparisons

data = list(range(0, 1000, 3))
target = 600
print("Linear search:", linear_search_counted(data, target), "comparisons")
print("Binary search:", binary_search_counted(data, target), "comparisons")
```

```predict
type: number
tolerance: 1

How many comparisons will binary search make?
```

Linear search makes 201 inspections, and binary search 8. Binary search
never needs more than 9 for this list. We can compare the algorithms on
the first element, the last, a middle element and an absent target.
Which examples favour linear search? Could we find a target for which
the two counts are equal?

## Looking back

Binary search needs sorted data, and sorting takes time. When is it worth
sorting a list first, and when is a linear search the better choice?

A challenge: what is the average number of guesses in our opening game
if all 100 secrets are equally likely and we always guess the middle?
We could automate the game, collect the counts for every secret from 1
to 100, and calculate their mean. How many secrets require exactly one,
two or seven guesses? Does the maximum agree with the bound we worked out?

```python challenge
# Guess my number, played by the computer, for every secret from 1 to 100.
def guesses_needed(secret):
    low = 1
    high = 100
    count = 0
    # Guess the middle of low and high until the guess is the secret.
    return count

print(guesses_needed(50))
```

The next page,
[Sorting a list: bubble, insertion and selection sort](tutorial:putting-things-in-order),
looks at the other side of the problem. It shows how data gets sorted.

## Where to read more

These resources explore search algorithms and the way their costs grow.

Pound, M. (Computerphile) (2023). *Binary Search Algorithm*.
<https://www.youtube.com/watch?v=hDn8iOc30Tk>. It explains the same
halve-and-repeat idea as this page, with a different worked example.

Computerphile (2013). *Getting Sorted & Big O Notation*.
<https://www.youtube.com/watch?v=kgBjXUE_Nwc>. It explains where O(log n)
and O(n) come from, and how the same notation applies to sorting as well as
searching.
