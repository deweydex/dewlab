---
title: "Sorting a list: bubble, insertion and selection sort — Practice"
practice_for: putting-things-in-order
year: "2026-2027"
version: 2026.10.09.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Sorting a list: bubble, insertion and selection sort — Practice

These problems compare sorting algorithms and the decisions that go
into implementing them. To *trace* an algorithm is to follow its
operations, recording intermediate states. We can compare a trace with
what the program actually does, and check that the resulting list is
ordered and contains the same elements as the original.

## 1. One pass

Could we trace one full pass of *bubble sort*{.term} over `[5, 1, 4, 2, 8]`?
What is the list after the pass? The cell prints the list after each
*swap*{.term}. How many comparisons did the pass make, including the
one that did not lead to a swap?

```python exec
id: one-pass-1
items = [5, 1, 4, 2, 8]
for i in range(len(items) - 1):
    if items[i] > items[i + 1]:
        items[i], items[i + 1] = items[i + 1], items[i]
        print(items)
```

<details class="dl-answer"><summary>answer</summary>

The list is `[1, 4, 2, 5, 8]`. 5 is swapped with 1, then 4, then 2, and stops at 8.
The 5 moved right past three smaller values. A left-to-right pass
ensures that a maximum value reaches the final position, but it does
not necessarily put every other value in its final place.

</details>

## 2. How many passes

After how many passes is `[5, 1, 4, 2, 8]` *sorted*{.term}? How many
passes does the plain implementation carry out? How could the program
recognise that there is no further work to do?

<details class="dl-answer"><summary>answer</summary>

Two passes sort it. After the second, it is `[1, 2, 4, 5, 8]`. A plain
bubble sort still does all four, because it never checks whether the list
is sorted. Problem 6 fixes that.

</details>

## 3. Insertion, traced

Could we trace *insertion sort*{.term} over `[3, 1, 4, 1, 5]`, recording
the sorted prefix after each *element*{.term} is placed? We could label
the two occurrences of 1 differently to track their relative order.

<details class="dl-answer"><summary>answer</summary>

Start with `[3]`: one element is always sorted. Insert 1: `[1, 3]`. Insert
4: `[1, 3, 4]`. Insert 1: `[1, 1, 3, 4]`. Insert 5: `[1, 1, 3, 4, 5]`.

The second 1 landed *after* the first. Equal elements keep the order they
started in, and a sort that does that is *stable*. It matters when data is
sorted twice, by two different things, as in problem 12.

</details>

## 4. Selection, traced

Could we trace *selection sort*{.term} over `[64, 25, 12, 22, 11]`?
At the start of each pass, which part of the list is already in its
final order?

<details class="dl-answer"><summary>answer</summary>

1. The smallest is 11. Swap it into place 0: `[11, 25, 12, 22, 64]`.
2. The smallest of the rest is 12: `[11, 12, 25, 22, 64]`.
3. Then 22: `[11, 12, 22, 25, 64]`.
4. Then 25, already in place. The list is sorted.

There is at most one swap for each place. Selection sort needs at most $n-1$ swaps of distinct positions, even
on a reversed list. This can be useful when moving elements is costly.
Insertion sort, in our implementation, shifts elements instead of
swapping pairs, so comparisons and movements are separate measures.

</details>

## 5. Counting comparisons

```python exec
id: counting-comparisons-1
def bubble_counted(items):
    items = items[:]
    comparisons = 0
    for pass_number in range(len(items) - 1):
        for i in range(len(items) - 1 - pass_number):
            comparisons = comparisons + 1
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
    return comparisons

for size in [10, 20, 40, 80]:
    backwards = list(range(size, 0, -1))
    in_order = list(range(1, size + 1))
    print(size, "items:", bubble_counted(backwards), "reversed,",
          bubble_counted(in_order), "in order")
```

How many comparisons does bubble sort make on 10 items? On 20? Does it
matter whether they start in order?

<details class="dl-answer"><summary>answer</summary>

It makes 45 and 190, in order or not. It is always n(n − 1)/2. The loops
run the same number of times whatever they find, and only the swaps
depend on the data. If you double n, it makes about four times the
comparisons.

</details>

## 6. Stop when it is sorted

Could we change `bubble_counted` so that it stops after a pass with
no swaps, while still returning the number of comparisons? Why is
that sufficient to establish that the list is sorted? How many
comparisons should an empty or single-element list require?

```python exec
id: stop-when-it-is-sorted-1
def bubble_counted(items):
    items = items[:]
    comparisons = 0
    for pass_number in range(len(items) - 1):
        for i in range(len(items) - 1 - pass_number):
            comparisons = comparisons + 1
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
    return comparisons
```

```inputs
guess: yes
bubble_counted(list(range(10)))          # already in order
bubble_counted(list(range(10, 0, -1)))   # reversed
bubble_counted([5, 1, 4, 2, 8])
```

```hint
After a pass that swaps nothing, is there anything left for the next pass
to do? How could the function remember whether the pass it just made
swapped anything?
```

```hint
after: 12 errors
title: some steps
A variable that records whether something has happened is a *flag*.

1. Set `swapped = False` at the start of each pass.
2. Set `swapped = True` when a swap happens.
3. After the pass, if `swapped` is still `False`, use `break` to leave the
   loop.
```

```solution
def bubble_counted(items):
    items = items[:]
    comparisons = 0
    for pass_number in range(len(items) - 1):
        swapped = False
        for i in range(len(items) - 1 - pass_number):
            comparisons = comparisons + 1
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True
        if not swapped:
            break
    return comparisons
---
Ten items in order now cost one pass, 9 comparisons, not 45. Reversed,
nothing changes: every pass swaps something. On data that becomes sorted after a small number of passes, the flag
can save work. A list that is almost sorted is worth investigating:
would `[2, 3, 4, 5, 1]` need the same number of passes as
`[5, 1, 2, 3, 4]`?
```

## 7. Best and worst on sorted data

Which of the three sorts does best on a list that is already sorted? Which
gains nothing?

<details class="dl-answer"><summary>answer</summary>

Insertion sort does best. Each element is already in place, so it makes
n − 1 comparisons and moves nothing. Fast sorts in real software often
hand small pieces of the job to insertion sort for that reason.

Selection sort gains nothing. It searches the whole rest of the list for
the smallest every time, whatever the order. Bubble sort with the flag
from problem 6 matches insertion sort. Without it, it matches selection
sort.

</details>

## 8. A million items

For a million items, how many comparisons does the fixed-pass bubble
sort make? If we assume a rate of ten million comparisons a second,
how long would that take? Could we compare that estimate with an
algorithm making approximately $n\log_2 n$ comparisons?

<details class="dl-answer"><summary>answer</summary>

About n(n − 1)/2, which is 500,000,000,000: five hundred billion. At ten
million a second, that is 50,000 seconds, about fourteen hours. A hypothetical sort making approximately $n\log_2 n$ comparisons
would make around twenty million, or two seconds at that rate. These
are illustrative estimates, not measured execution times. A faster computer does not help
much with a difference that large.

</details>

## 9. Selection sort from nothing

Could we implement `selection_sort(items)` independently? Its contract
is to return a new sorted list while leaving `items` unchanged. We can
check the order, preservation of repeated values and the original
list after calling the function.

```python exec
id: selection-sort-from-nothing-1
def selection_sort(items):
    return items
```

```inputs
guess: yes
selection_sort([64, 25, 12, 22, 11])
selection_sort([3, 1, 2])
selection_sort([])
```

```solution
def selection_sort(items):
    items = items[:]
    for i in range(len(items) - 1):
        smallest = i
        for j in range(i + 1, len(items)):
            if items[j] < items[smallest]:
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]
    return items
---
It keeps the *index* of the smallest, not its value. With only the value,
it could not do the swap, because it would not know where the value came
from. `items[:]` makes the copy, so the caller's list is left alone.
```

## 10. The guard goes first

In insertion sort, the `while` line is
`while j >= 0 and items[j] > current:`. Why does `j >= 0` come first?

<details class="dl-answer"><summary>answer</summary>

It is a guard. It stops the loop before it goes past the front of the
list. Python checks an `and` from left to right, and stops as soon as one
side is `False`. With the sides swapped, when `j` reaches −1, Python reads
`items[-1]`, the last element, before the guard is checked. In Python the
loop still stops, because the guard then fails. But the code has read something it never meant to, and in many other languages that is
a crash.

</details>

## 11. Why copy

What would change if `bubble_counted` and `selection_sort` omitted
`items = items[:]`? How could we construct a test that detects an
unintended mutation of the caller's list?

<details class="dl-answer"><summary>answer</summary>

They sort a copy, so that they leave the caller's list as it was. Without
it, `in_order = selection_sort(data)` would sort `data` too, because there
would be two names for one list, as in
[Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids).
Python offers both: `sorted(x)` returns a new list, and `x.sort()` changes
`x` itself.

</details>

## 12. Length, then letters

Could we construct `ordered` by sorting these uppercase names by
length, with alphabetical order breaking ties? What would change
if we reversed the order of the two stable sorting operations?

```python exec
id: length-then-letters-1
names = ["OTTER", "OWL", "HEDGEHOG", "BAT", "HARE", "WREN"]
ordered = []

print(ordered)
```

```inputs
ordered
```

```hint
Python's sort is stable: elements that tie keep the order they came in.
What if the list were already in alphabetical order when you sorted it by
length?
```

```solution
title: with what you've met so far
names = ["OTTER", "OWL", "HEDGEHOG", "BAT", "HARE", "WREN"]
ordered = sorted(sorted(names), key=len)
print(ordered)
---
Sort alphabetically first, then by length. The second sort keeps the
alphabetical order among names of the same length, because it is stable.
```

```solution
title: a shorter way you'll meet later
names = ["OTTER", "OWL", "HEDGEHOG", "BAT", "HARE", "WREN"]
ordered = sorted(names, key=lambda name: (len(name), name))
print(ordered)
---
`lambda name: (len(name), name)` is a function with no name, written where
it is used. It gives each name a pair: its length, then the name. Pairs
sort by their first value, and use the second only to break a tie.
```

## 13. The best first

<div class="dl-world" data-world="secret-messages">

A codebreaker tries every shift and ranks the decodings using a
heuristic: the number of occurrences of E, T, A, O, I or N. This is a
rough measure, not a guarantee of English text. The cell
already holds `decode`, and the loop that makes `decodings`, the 26 ways to
decode `message`. Can you write `score(text)`, which gives that count? Then
can you set `best` to the decoding with the highest score?

```python exec
id: the-best-first-1--secret-messages
def decode(message, shift):
    plain = ""
    for character in message:
        if character.isupper():
            plain = plain + chr((ord(character) - ord("A") - shift) % 26 + ord("A"))
        else:
            plain = plain + character
    return plain

def score(text):
    return 0

message = "WKH HQHPB LV DW WKH EULGJH"
decodings = []
for shift in range(26):
    decodings.append(decode(message, shift))
best = ""
print(best)
```

```inputs
guess: yes
score("THE ENEMY")
score("XYZ")
best
```

```hint
`letter in "ETAOIN"` is `True` for those six letters. Count the letters of
`text` for which it is `True`. Then sort the decodings with `key=score`,
largest first, and take the first one.
```

```solution
def decode(message, shift):
    plain = ""
    for character in message:
        if character.isupper():
            plain = plain + chr((ord(character) - ord("A") - shift) % 26 + ord("A"))
        else:
            plain = plain + character
    return plain

def score(text):
    count = 0
    for letter in text:
        if letter in "ETAOIN":
            count = count + 1
    return count

message = "WKH HQHPB LV DW WKH EULGJH"
decodings = []
for shift in range(26):
    decodings.append(decode(message, shift))
best = sorted(decodings, key=score, reverse=True)[0]
print(best)
---
THE ENEMY IS AT THE BRIDGE, with 12. The runner-up scores 10. A high score does not establish that the decoding is correct; even
nonsense could receive a high score. We could inspect the leading
candidates, or investigate how a different scoring rule changes the
ranking.
```

</div>

<div class="dl-world" data-world="pixel-art">

In `picture`, each row is a string of pixels: `#` is lit and `.` is dark.
Could we write `lit(row)` to count the `#` characters, then construct
`busiest_first` from most lit to least? What happens when two rows
have equal scores, and how could we check that neither disappears?

```python exec
id: the-best-first-1--pixel-art
picture = ["#..#", "####", "....", "#.#."]

def lit(row):
    return 0

busiest_first = []
print(busiest_first)
```

```inputs
guess: yes
lit("#..#")
lit("....")
busiest_first
```

```hint
Count the `#` characters with a loop. Then sort the rows with `key=lit`,
largest first.
```

```solution
picture = ["#..#", "####", "....", "#.#."]

def lit(row):
    count = 0
    for pixel in row:
        if pixel == "#":
            count = count + 1
    return count

busiest_first = sorted(picture, key=lit, reverse=True)
print(busiest_first)
---
`['####', '#..#', '#.#.', '....']`. The two rows with 2 lit pixels keep
the order they had, because the sort is stable.
```

</div>

## 14. A function that calls itself

*Binary search*{.term} can be written so that it calls itself on a smaller range,
in place of a *loop*{.term}. A *function*{.term} that calls itself uses *recursion*. What
conditions allow this recursive search to stop? Could we trace the
arguments of its successive calls for a missing target?

```python exec
id: a-function-that-calls-itself-1
def binary_search(items, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if target < items[mid]:
        return binary_search(items, target, low, mid - 1)
    return binary_search(items, target, mid + 1, high)

numbers = [3, 7, 11, 15, 19, 23, 27, 31, 35, 40, 42, 55, 68, 72, 89]
print(binary_search(numbers, 72, 0, len(numbers) - 1))
```

<details class="dl-answer"><summary>answer</summary>

It needs two things. The first is a case that returns without calling
itself again. Here, that is an empty range, `low > high`, or the target
found. The second is a call that always moves closer to that case. Here,
each call has a smaller range. If the recursive calls never reach a terminating case, Python will
eventually raise a `RecursionError`. The shrinking interval gives us
a reason to expect termination for this algorithm.

</details>

## 15. Better than n log n

Can a comparison-based sorting algorithm guarantee fewer than order
$n\log n$ comparisons in the worst case, for arbitrary inputs?

<details class="dl-answer"><summary>answer</summary>

No sort that works by comparing can do it, and that has been proved. For $n$ distinct elements there are $n!$ possible orders. A binary
comparison distinguishes at most two outcomes, so a decision tree of
height $k$ can distinguish at most $2^k$ orders. It must therefore have
height at least $\lceil\log_2(n!)\rceil$, which grows on the order of
$n\log n$. Sorts that do not compare,
such as counting sort, can beat it, but only when something is known about
the data, such as that it is whole numbers in a small range.

</details>

## 16. One more item

You have a sorted list of a million items, and one new item to add. What
is the cheapest way to keep it sorted?

<details class="dl-answer"><summary>answer</summary>

Find its place with binary search, about 20 comparisons, and insert it
there. A general-purpose sort has a worst-case cost on the order of $n\log n$,
although an adaptive sort may exploit the existing order. There
is still a cost. When you insert into the middle of a list, every element
after it moves one place along, and that grows with n.

</details>

## 17. Same answers, different speed

Two students submit sorts that give the same sorted lists. One makes 45
comparisons on ten items, and the other 90. When does that difference
matter?

<details class="dl-answer"><summary>answer</summary>

It depends on the size. The comparison counts alone do not tell us the elapsed time or how
cost grows with input size. We could compare several list lengths and
orders, using fresh copies of the same inputs. That evidence can help
us decide whether the difference matters for the intended application,
alongside readability and other costs.

</details>

## 18. From earlier: at most how many looks

From *Searching a list: linear and binary search*. What is the largest
number of midpoint inspections binary search can need on a sorted list
of 64 items?

```python exec
id: from-earlier-at-most-how-many-looks-1
looks = 0
left = 64
while left > 0:
    left = left // 2
    looks = looks + 1
print(looks)
```

```predict
type: number

What will it print?
```

<details class="dl-answer"><summary>why</summary>

It can need 7. Each look halves what is left, 64, 32, 16, 8, 4, 2, 1, and
then there is nothing left. That makes seven looks. Six halvings of 64 leave one item, which still has to be looked at.

</details>

## 19. From earlier: what a loop over a dictionary gives

From *Dictionaries: looking things up by name*.

```python exec
id: from-earlier-a-loop-over-a-dictionary-1
stock = {"apple": 3, "pear": 5}
for fruit in stock:
    print(fruit)
```

```predict
What will the last line print?

- pear
  - A loop over a dictionary gives its keys.
- 5
  - A loop over a dictionary gives its values.
- pear 5
  - A loop over a dictionary gives each pair.
```

<details class="dl-answer"><summary>why</summary>

The answer is `pear`. A loop over a *dictionary*{.term} gives its *keys*{.term}, in the order they were
added. `stock.items()` gives the pairs.

</details>

## 20. From earlier: nothing back

From *Lists and looping over them*.

```python exec
id: from-earlier-nothing-back-1
row = [1, 2]
result = row.append(3)
print(result)
```

```predict
What will it print?

- [1, 2, 3]
  - `append()` adds 3, and gives back the list.
- None
  - `append()` changes the list, and gives nothing back.
```

<details class="dl-answer"><summary>why</summary>

The answer is `None`, the same as `.sort()`. These two list methods mutate the list and return `None`, so `row` is `[1, 2, 3]` and `result` is `None`.

</details>
