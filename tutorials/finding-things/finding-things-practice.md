---
title: "Searching a list: linear and binary search — Practice"
practice_for: finding-things
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Searching a list: linear and binary search — Practice

We can search for the position of an item, determine whether a match
exists, or find a suitable insertion position in an ordered collection.
Each question offers different information and may require different work.

We can investigate these possibilities by tracing
searches, comparing their results and counting the
elements they examine.

## 1. Why -1

Our linear search returns -1 when the target is absent. What difficulty
would the caller encounter if the function returned 0 instead?

<details class="dl-answer"><summary>answer</summary>

Zero is the *index*{.term} of the first element.
Returning zero for an absent target would make
absence indistinguishable from a match at that
position.

Since our search returns non-negative indexes
for matches, -1 can represent absence. In Python,
however, -1 also works as an index for the last
element of a non-empty list. The caller needs
to check the result before using it as an index.

</details>

## 2. Counting looks

Imagine a collection of 100 items. How many
*elements*{.term} would a linear search inspect
if the only match occurred at the first position,
the last position, or nowhere?

If there is exactly one match, equally likely to
be at any position, what is the mean number of
inspections?

<details class="dl-answer"><summary>answer</summary>

The first three counts are 1, 100 and 100.

The mean for a single equally likely match is

$$\frac{1+2+\dots+100}{100}=50.5.$$

A search with no match needs to examine every
element before returning its result.

</details>

## 3. The last one

Our earlier search returned the first matching
position. We now want `last_index(items, target)`
to return the last matching position, or -1
if no match exists.

```python exec
id: the-last-one-1
def last_index(items, target):
    return -1
```

```inputs
guess: yes
last_index([4, 2, 4, 4, 1], 4)
last_index([4, 2, 4, 4, 1], 1)
last_index([4, 2, 4, 4, 1], 9)
```

```solution
title: with what you've met so far
def last_index(items, target):
    found = -1
    for index in range(len(items)):
        if items[index] == target:
            found = index
    return found
---
This one keeps going to the end, and remembers the latest match.
```

```solution
title: another way
def last_index(items, target):
    for index in range(len(items) - 1, -1, -1):
        if items[index] == target:
            return index
    return -1
---
When searching backwards, the first match encountered is the last
occurrence in the list. We can stop as soon as we find that match.
```

The two implementations search in different
directions. Can we choose an example where the
second examines far fewer elements? What happens
when no element matches?

## 4. A trace

We want to find 72 in this ascending list:

`[3, 7, 11, 15, 19, 23, 27, 31, 35, 40, 42, 55, 68, 72, 89]`

Which positions will *binary search*{.term} examine?
At each step we can record the interval described
by `low` and `high`, along with its middle index.

<details class="dl-answer"><summary>answer</summary>

| low | high | mid | Value |
|---:|---:|---:|---:|
| 0 | 14 | 7 | 31 |
| 8 | 14 | 11 | 55 |
| 12 | 14 | 13 | 72 |

The target is larger than each of the first
two examined values. In an ascending list we
can therefore discard the positions up to
and including those midpoints.

The third inspection finds the target.

</details>

## 5. Not sorted

What happens to our reasoning about the
remaining interval when the collection is
not sorted?

```python exec
id: not-sorted-1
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

print(binary_search([5, 1, 9, 3, 7], 3))
```

```predict
What output do you expect?

- 3
  - 3 is at index 3, and binary search finds it.
- -1
  - Binary search throws half away, and 3 might be in that half.
- An error
  - Binary search cannot run on a list that is not sorted.
```

<details class="dl-answer"><summary>why</summary>

The result is -1. The first midpoint holds 9,
so the algorithm discards the right-hand part
of the list. That part contains the target.

The implementation does not check whether its
input is sorted. Its reasoning about which
positions can contain the target depends on
that assumption.

Could we find a target for which this same
unsorted list happens to produce a correct
answer?

</details>

## 6. Why //

The expression `(low + high) // 2` calculates
an index for the midpoint. What would change
if we used `/` instead?

<details class="dl-answer"><summary>answer</summary>

For integer operands, division with `/` produces a *float*{.term}.
Even a value such as 7.0 cannot serve as a list index.

Integer division with `//` gives an integer,
rounding down when the exact quotient is between
two integers. That makes its result suitable for
selecting the lower of two middle positions.

</details>

## 7. At most

Suppose our binary search examines at most one
midpoint per iteration. What is the greatest
number of inspections needed for a list of
1,000 items? What about a million?

<details class="dl-answer"><summary>answer</summary>

Ten inspections suffice for 1,000 items, and
twenty for 1,000,000.

With $k$ inspections, the search can cover up
to $2^k-1$ elements. Each unsuccessful inspection
reduces the remaining interval to at most half
its previous length, rounded down.

What happens to the maximum count when the
length increases from $2^k-1$ to $2^k$?

</details>

## 8. Where it would go

Imagine inserting a new value into an ascending
*sorted*{.term} list. We want
`where_it_goes(items, target)` to return the
position where the value belongs, before any
equal elements.

The result may be anywhere from zero through
the length of the list, including a position
after its last element.

```python exec
id: where-it-would-go-1
sorted_numbers = [3, 7, 11, 15, 19, 23, 27, 31, 35, 40, 42, 55, 68, 72, 89]

def where_it_goes(items, target):
    return 0
```

```inputs
guess: yes
where_it_goes(sorted_numbers, 20)
where_it_goes(sorted_numbers, 31)
where_it_goes(sorted_numbers, 1)
where_it_goes(sorted_numbers, 100)
where_it_goes([], 5)
```

```hint
Keep `low` and `high` as before, but let `high` start at `len(items)`,
one past the end, since the target might go there. While `low < high`,
examine the middle element. A value smaller than the target places the
insertion point to the right of that midpoint. Otherwise, the insertion
point is at the midpoint or to its left.
```

```solution
sorted_numbers = [3, 7, 11, 15, 19, 23, 27, 31, 35, 40, 42, 55, 68, 72, 89]

def where_it_goes(items, target):
    low = 0
    high = len(items)
    while low < high:
        mid = (low + high) // 2
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low
---
20 would go at index 5, between 19 and 23. When `low` and `high` meet,
that is the place. We can check that all elements before the returned
position are smaller than the target, and all elements from that
position onwards are at least as large. Python has this in its standard library, as
`bisect.bisect_left`.
```

The solution uses a slightly different interval
from our original binary search. We can test it
by inserting a value into a copy of the collection
and checking whether the result remains sorted.

## 9. Every place

Suppose we want to find every occurrence of a
value, rather than a single occurrence.
The list `places` should contain the indexes
of all the 4s in `numbers`, in ascending order.

```python exec
id: every-place-1
numbers = [4, 2, 4, 4, 1]
places = []

print(places)
```

```inputs
places
```

```solution
title: with what you've met so far
numbers = [4, 2, 4, 4, 1]
places = []
for index in range(len(numbers)):
    if numbers[index] == 4:
        places.append(index)
print(places)
```

```solution
title: a shorter way
numbers = [4, 2, 4, 4, 1]
places = [index for index, number in enumerate(numbers) if number == 4]
print(places)
---
`[0, 2, 3]`. For an unsorted list, finding every match can require inspecting every
element. Both implementations here are linear. For a sorted list, we
could find the two boundaries of the matching block instead.
```

Would our approach need to examine every element
if the list were already sorted? Perhaps we could
find where a block of equal values begins and ends.

## 10. The first one past a line

<div class="dl-world" data-world="secret-messages">

Imagine building a word-finding tool for a puzzle.
Our collection contains uppercase English words in
alphabetical order.

We want `start` to identify the insertion position
of "M". That position is the beginning of the
block of words starting with M, if there are any.
The function from problem 8 offers one approach.

```python exec
id: the-first-one-past-a-line-1--secret-messages
words = ["AND", "ARE", "BIRD", "BRIDGE", "CODE", "DOOR", "EAST", "FROM",
         "HELLO", "HOUSE", "KEY", "LETTER", "MEET", "NIGHT", "NOON",
         "OTTER", "SPY", "THE", "TREE", "WEST"]
start = 0

print(start, words[start])
```

```inputs
start
```

```solution
def where_it_goes(items, target):
    low = 0
    high = len(items)
    while low < high:
        mid = (low + high) // 2
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low

words = ["AND", "ARE", "BIRD", "BRIDGE", "CODE", "DOOR", "EAST", "FROM",
         "HELLO", "HOUSE", "KEY", "LETTER", "MEET", "NIGHT", "NOON",
         "OTTER", "SPY", "THE", "TREE", "WEST"]
start = where_it_goes(words, "M")
print(start, words[start])
---
12, where MEET is. For this uppercase A–Z word list, the words beginning
with M occupy the slice ending just before `where_it_goes(words, "N")`,
which is 13. For a letter no word starts
with, both are the same place, and the range is empty.
```

How could we also find the end of that block?
If there were no words beginning with M, what
relationship would we expect between the two
positions?

</div>

<div class="dl-world" data-world="pixel-art">

Our collection contains the brightness values of
a picture, sorted in ascending order. We want
`start` to identify the position where the values
of at least 128 begin.

We can use the insertion-position function from
problem 8.

```python exec
id: the-first-one-past-a-line-1--pixel-art
brightnesses = [12, 30, 45, 90, 127, 128, 200, 255]
start = 0

print(start, brightnesses[start])
```

```inputs
start
```

```solution
def where_it_goes(items, target):
    low = 0
    high = len(items)
    while low < high:
        mid = (low + high) // 2
        if items[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low

brightnesses = [12, 30, 45, 90, 127, 128, 200, 255]
start = where_it_goes(brightnesses, 128)
print(start, brightnesses[start])
---
5, where 128 is. Everything from there on is bright, so
`len(brightnesses) - start`, 3, counts the bright pixels without looking
at them one by one. What should the count be when every pixel is below
128? In that case, `start` equals the length of the list, so we would
need to avoid indexing at `start`.
```

The sorted representation lets us count the bright
pixels from the boundary position and the length
of the list. How should the calculation behave
if no pixel is bright enough?

</div>

## 11. What is missing

A program may need to look up many values in
the same collection. Our binary search returns
-1 when a target is absent. We can use that
result to construct a list of missing values.
Problem 5 contains the search function.

<div class="dl-world" data-world="secret-messages">

A codebreaker has a vocabulary of known words
and a proposed decoding of a message. We want
`missing` to contain the words from the message
that are not in the vocabulary, in the order
they appear, including repeats.

```python exec
id: what-is-missing-1--secret-messages
words = ["AND", "ARE", "BIRD", "BRIDGE", "CODE", "DOOR", "EAST", "FROM",
         "HELLO", "HOUSE", "KEY", "LETTER", "MEET", "NIGHT", "NOON",
         "OTTER", "SPY", "THE", "TREE", "WEST"]
message = ["MEET", "ME", "AT", "THE", "OTTER", "BRIDGE", "NOON"]
missing = []

print(missing)
```

```inputs
missing
```

```hint
For each word in `message`, we can call `binary_search(words, word)`.
Which return value indicates an absent word, and where should that word
appear in our result?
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

words = ["AND", "ARE", "BIRD", "BRIDGE", "CODE", "DOOR", "EAST", "FROM",
         "HELLO", "HOUSE", "KEY", "LETTER", "MEET", "NIGHT", "NOON",
         "OTTER", "SPY", "THE", "TREE", "WEST"]
message = ["MEET", "ME", "AT", "THE", "OTTER", "BRIDGE", "NOON"]
missing = []
for word in message:
    if binary_search(words, word) == -1:
        missing.append(word)
print(missing)
---
`['ME', 'AT']`. Seven words are searched, and each search takes at most 5
looks.
```

If we expanded the vocabulary, would the number
of missing words necessarily increase or
decrease? What could we learn by comparing
the results for two different vocabularies?

</div>

<div class="dl-world" data-world="pixel-art">

The sorted list `lit` contains the positions of
the lit pixels of a picture. We have another
list, `wanted`, describing positions we would
like to examine.

We want `missing` to contain the requested
positions that are not in `lit`, preserving
their order and any repeats.

```python exec
id: what-is-missing-1--pixel-art
lit = [row * 100 + row for row in range(100)]
wanted = [0, 101, 150, 202, 303, 404, 500]
missing = []

print(missing)
```

```inputs
missing
```

```hint
For each number in `wanted`, we can call `binary_search(lit, number)`.
Which return value indicates an absent number, and where should that
number appear in our result?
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
wanted = [0, 101, 150, 202, 303, 404, 500]
missing = []
for number in wanted:
    if binary_search(lit, number) == -1:
        missing.append(number)
print(missing)
---
`[150, 500]`. Seven numbers are searched, and each search takes at most 7
looks.
```

Could this operation help us investigate whether
a particular shape appears in a picture? What
other information might we need?

</div>

## 12. Searching with a limit

So far, our searches have mostly looked for
an exact match. We can also look for the first
position where a condition holds.

<div class="dl-world" data-world="secret-messages">

The function `first_after(letters, limit)`
should return the index of the first uppercase
English letter that comes strictly after the
limit in alphabetical order, or -1 if no
letter qualifies.

The letters in the message need not be sorted.

```python exec
id: searching-with-a-limit-1--secret-messages
def first_after(letters, limit):
    return -1
```

```inputs
guess: yes
first_after("DHCAKXBE", "M")
first_after("DHCAKXBE", "Z")      # no letter comes after Z
first_after("DHCAKXBE", "A")      # the first letter already does
first_after("", "M")              # an empty message
```

```hint
`for index in range(len(letters)):` visits every index. Which comparison
asks whether `letters[index]` comes after `limit`? Where does `return -1`
go?
```

```solution
def first_after(letters, limit):
    for index in range(len(letters)):
        if letters[index] > limit:
            return index
    return -1
---
`first_after("DHCAKXBE", "M")` gives 5, because D, H, C, A and K all come
before M, and X does not. The algorithm uses the same traversal as `linear_search`, replacing
the equality comparison with `>`.
```

</div>

<div class="dl-world" data-world="pixel-art">

Our function `first_brighter(values, limit)`
should return the index of the first brightness
strictly greater than the limit, or -1 if
none qualifies. The values need not be in
brightness order.

```python exec
id: searching-with-a-limit-1--pixel-art
def first_brighter(values, limit):
    return -1
```

```inputs
guess: yes
first_brighter([12, 90, 45, 30, 127, 200, 60, 255], 127)
first_brighter([12, 90, 45, 30, 127, 200, 60, 255], 255)   # nothing is brighter than 255
first_brighter([12, 90, 45, 30, 127, 200, 60, 255], 0)     # the first one already is
first_brighter([], 127)                                    # an empty row
```

```hint
`for index in range(len(values)):` visits every index. Which comparison
asks whether `values[index]` is above `limit`? Where does `return -1` go?
```

```solution
def first_brighter(values, limit):
    for index in range(len(values)):
        if values[index] > limit:
            return index
    return -1
---
`first_brighter([12, 90, 45, 30, 127, 200, 60, 255], 127)` gives 5, because
200 is the first brightness above 127. The algorithm uses the same traversal as `linear_search`, replacing
the equality comparison with `>`.
```

</div>

How would the algorithms change if the search
were for the first value greater than *or equal
to* the limit? A value equal to the limit offers
a way to distinguish the two rules.

## 13. From earlier: the last three

Negative indexes give us positions relative to
the end of a collection. What does the following
slice select?

```python exec
id: from-earlier-the-last-three-1
word = "ALGORITHMS"
print(word[-3:])
```

```predict
What output do you expect?

- HMS
  - A negative cut counts from the end, and no second number means to the
    end.
- MS
  - -3 is the third from the end, and the slice stops before it.
- THM
  - The slice goes from -3 up to -1.
```

<details class="dl-answer"><summary>why</summary>

The result is "HMS". The start at -3 is three
positions from the end. With no stopping value,
the *slice*{.term} continues to the end of the
string.

</details>

## 14. From earlier: counting with a generator

A condition can select values for a generator
expression. What does the following sum count?

```python exec
id: from-earlier-counting-with-a-generator-1
print(sum(1 for letter in "MISSISSIPPI" if letter == "S"))
```

```predict
type: number

What output do you expect?
```

<details class="dl-answer"><summary>why</summary>

There are four occurrences of S. The generator
produces a 1 for each of those occurrences,
which the sum adds together.

The string method `.count("S")` provides
another way of checking our result.

</details>

## 15. From earlier: a count that starts itself

A dictionary can keep a separate count for each
value a program encounters. How does the
following loop create and update those counts?

```python exec
id: from-earlier-a-count-that-starts-itself-1
counts = {}
for letter in "BANANA":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)
```

```predict
What output do you expect?

- {'B': 1, 'A': 3, 'N': 2}
  - Each letter is counted, in the order it first turns up.
- {'A': 3, 'B': 1, 'N': 2}
  - A dictionary keeps its keys in alphabetical order.
- An error
  - B is not in `counts` when the loop starts.
```

<details class="dl-answer"><summary>why</summary>

The dictionary is `{'B': 1, 'A': 3, 'N': 2}`.
The default in `.get(letter, 0)` supplies an
initial count of zero for a letter whose entry
does not yet exist.

The *keys*{.term} remain in insertion order,
so they appear in the order in which the letters
were first encountered.

</details>
