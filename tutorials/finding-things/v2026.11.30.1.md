---
title: "Searching a list: linear and binary search"
year: "2026-2027"
version: 2026.11.30.1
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

Somewhere between 1 and 100 is a secret number. How would you find
it if the only clues you received were "higher" and "lower"?

The first cell chooses a number and starts the game. The second
contains a guess. Each time we change that guess and run the second
cell, we learn something about the same secret.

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

How many guesses did you need? Starting again with the first cell
would give us another secret and a chance to try a different
strategy.

One possibility is to guess the middle of the range still available
to us. Each answer then rules out a large group of numbers. This
suggests something interesting about searching: the information
we have about a collection can change how we search it.

## Linear search: the straightforward approach

Imagine a guest list in no particular order. We want to find the
position of a particular name. Looking at the first name tells us
whether we have found the person, but tells us little about the
remaining names. We can examine the list one entry at a time until
we find the name or reach the end. This is *linear search*.

Here is a description of the algorithm for a collection of items.

```
FOR each index i in the list:
    IF items[i] equals the target:
        RETURN i
RETURN -1, because the target is not there
```

### Your turn

We can develop that *pseudocode*{.term} into a function,
`linear_search(items, target)`. The result should be the
*index*{.term} of the first matching *element*{.term}, or
`-1` when no match exists.

The next cell includes several inputs. Notice the difference between
finding an element at index 0 and finding no element at all. In
Python, an index of -1 can also retrieve the last element of a
non-empty list, so a caller needs to recognise our special result
before using it as an index.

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

A list containing the same name twice would be a useful additional
test. Does the function return the position of its first appearance?

### How much work is linear search?

A search of 10 items might examine all 10. A search of a million
might examine a million. We can compare the algorithms we write
by counting operations rather than measuring how long a particular
computer takes.

The worst-case number of inspections in linear search is the length
of the list, $n$. We describe that growth as $O(n)$ (big O of n):
doubling the number of items doubles the worst-case count. The
first item, in contrast, can always be found with one inspection.

### Your turn

The following example lets us investigate the relationship between
the position of a match and the amount of work involved. The variable
`looks` counts inspections, including the one that finds the target.
For this experiment, we know that the collection contains a match.

<div class="dl-world" data-world="secret-messages">

Somewhere in this coded message is the letter Q. We start with the
first character, at position 0. What needs to change each time
we discover that the current character is not Q?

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

The row below contains 24 brightness values, including some fully
lit pixels (255). Our search should stop at the first fully lit
pixel. Would moving a second lit pixel to the start change the
number of inspections?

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

Our earlier `linear_search` function also supports an absent target.
The counting loop in this experiment assumes that a match exists.
How could we adapt it so that it reports the correct number of
inspections even when there is no match, or when the collection
is empty?

## Binary search: the power of sorted data

Now imagine a paper dictionary. Opening it near the middle reveals
more than whether we have found the word: the alphabetical order
tells us which part of the book could still contain it.

*Binary search* uses that idea. Our version works on data
*sorted* in ascending order, with the same comparison rule we use
when searching. At each step we maintain an interval of possible
positions:

1. The indexes `low` and `high` mark the ends of the interval.
2. We inspect the middle element, at `mid`.
3. If it matches, we have found the target.
4. If the target is smaller, only the part before `mid` can
   contain it: `high = mid - 1`.
5. If the target is larger, only the part after `mid` can
   contain it: `low = mid + 1`.
6. The process continues until we find a match or the interval
   is empty.

![Four passes over a fifteen-item sorted list, searching for 3. The
range still to search shrinks from fifteen cells to seven, then three, then one, with low,
mid and high marked under it each time.](range-collapsing.svg)

The diagram shows the search for 3. Every new interval retains
any possible match and contains fewer elements than the previous
one. Both properties are important: one gives us a reason to trust
the result, and the other gives us a reason to expect the
*loop*{.term} to finish.

Imagine that just one element remains. What would happen if we
used `high = mid` instead of `high = mid - 1` when the target
was smaller?

### Your turn

The pseudocode below leaves three operations for us to fill in.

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

The function `binary_search(items, target)` should return the
index of a matching value or -1. Unlike our earlier search, it
does not promise to find the first occurrence of a repeated
value. We can trace the interval for a target of 20, which falls
between two of the supplied numbers but does not appear in the
list.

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

Now we have a tool we can use in another program. We can place
our implementation of `binary_search` at the top of the next
cell. A working version is also available below.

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

A coded word arrives with no information about its Caesar shift.
One approach is to try each of the 26 possible shifts and compare
the resulting word against an alphabetical list of English words.

The provided `decode(word, shift)` function handles the first
operation. Python's ordering of uppercase English strings agrees
with alphabetical order, so our search can handle the second.
We want `found` to contain every shift that produces a word
in the list.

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

A larger vocabulary might reveal several plausible decodings.
Could our program present the words themselves alongside their
shifts? What additional evidence would help a codebreaker choose
between them?

</div>

<div class="dl-world" data-world="pixel-art">

What if we stored only the lit pixels of a mostly dark picture?
For a picture 100 pixels wide, each valid row and column can be
represented by the number `row * 100 + column`. The sorted
collection `lit` describes a diagonal line in a 100 × 100 image.

Our task is to determine whether each coordinate in `points`
belongs to the line, producing a list of Boolean values called
`answers`.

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

A different shape could use the same search function. For a
picture editor, though, coordinates outside the image need
their own validation: a column of 100 would otherwise have
the same number as column 0 of the next row.

</div>

### How much work is binary search?

Every unsuccessful inspection leaves at most half the candidates,
rounded down. Starting with a million elements, we can calculate
an upper bound on the number still to examine.

| After | Items left to search |
|---|---|
| 1 step | 500,000 |
| 2 steps | 250,000 |
| 10 steps | 976 |
| 19 steps | 1 |
| 20 steps | 0 |

At most 20 inspections are needed, compared with up to a million
for linear search. For a non-empty list of length $n$, the maximum
is $\lfloor\log_2 n\rfloor + 1$. We describe this growth as
$O(\log n)$: doubling the length adds at most one inspection.

Our count is the number of elements inspected, rather than the
number of individual equality or ordering operations in Python.

There is a cost to obtaining sorted data in the first place.
If the data is unsorted and we need to search just once, linear
search might be a better choice. Repeated searches over the same
data can make sorting worthwhile.

### Your turn

Can we investigate the upper bound rather than simply accept it?
The function `count_looks(items, target)` follows the same search
algorithm and counts the inspected elements instead of returning
an index. By searching for every item in a collection, we can
find the greatest count, stored as `most`.

<div class="dl-world" data-world="secret-messages">

Our collection is the alphabetical vocabulary from the cipher
experiment. Each word becomes a target in turn.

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

Our collection is the sorted list of lit pixels from the diagonal
image. Each pixel number becomes a target in turn.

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

We could extend either experiment to include targets that do not
occur. Can an unsuccessful search require more inspections than
every successful search in the same list? What evidence would
convince us?

## Divide and conquer

In binary search, we split the problem into two smaller parts
and discard one of them. This is a strategy for designing
*algorithms*{.term}. It is sometimes described more precisely as
*decrease and conquer*, because only one of the smaller problems
needs solving. Other algorithms, such as merge sort, work on both
parts and combine their results.

Returning to our opening game, what is the greatest number of
guesses we could need if we always choose the middle of the
remaining range?

<details class="dl-answer"><summary>answer</summary>

Seven guesses are sufficient. After each unsuccessful guess,
at most 50, 25, 12, 6, 3 and then 1 candidate remains. The
seventh guess checks the last candidate. Six guesses can cover
at most $2^6 - 1 = 63$ possible secrets, and seven can cover
$2^7 - 1 = 127$.

</details>

## Putting it together

The two functions in the next cell make it possible to compare
both searches using the same data. The list contains the 334
multiples of 3 from 0 to 999. We want to find 600.

The variable called `comparisons` counts inspections. Before
running the cell, can we work out the position of 600 and
trace the middle values visited by binary search?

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

The linear search examines 201 elements and the binary search
examines 8. For this collection, no binary search needs more
than 9 inspections. Yet there are cases in which linear
search does less work.

We can investigate the first element, the middle element,
the final element and a target that is absent. Perhaps we
could find a case where both counts are equal.

## Looking back

What difference does the order of the data make to the
information available during a search? For an application
that performs many lookups, we might also ask how often the
data changes, and what work would be involved in maintaining
its order.

Our opening game offers one more investigation. Suppose each
secret from 1 to 100 is equally likely and we always guess
the middle. We know the worst case, but what is the average
number of guesses? The starter below gives us a place to write
a function that plays for any secret. Once we have that tool,
we can use it for all 100 possibilities and examine the
distribution of the results.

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
explores how data becomes sorted and what it costs to arrange it.

## Where to read more

Pound, M. (Computerphile) (2023). *Binary Search Algorithm*.
<https://www.youtube.com/watch?v=hDn8iOc30Tk>. Another worked
example of narrowing the candidate range.

Computerphile (2013). *Getting Sorted & Big O Notation*.
<https://www.youtube.com/watch?v=kgBjXUE_Nwc>. An introduction to
describing the growth of the work involved in searching and sorting.
