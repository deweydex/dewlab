---
title: "Sorting a list: bubble, insertion and selection sort — Practice"
practice_for: putting-things-in-order
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Sorting a list: bubble, insertion and selection sort — Practice

We have several algorithms that can produce the same ordered
collection. We can examine the decisions that each algorithm
makes and compare how much work those decisions involve.

Some problems ask us to trace a sort, recording its intermediate
states. Others investigate the code or design a different way of
ordering the same data.

## 1. One pass

The list `[5, 1, 4, 2, 8]` is about to undergo one
left-to-right pass of *bubble sort*{.term}. Before running the cell, we can trace the comparisons between
neighbouring elements and predict the list after each *swap*{.term}.

```python exec
id: one-pass-1
items = [5, 1, 4, 2, 8]
for i in range(len(items) - 1):
    if items[i] > items[i + 1]:
        items[i], items[i + 1] = items[i + 1], items[i]
        print(items)
```

<details class="dl-answer"><summary>answer</summary>

The three swaps give these successive lists:

- `[1, 5, 4, 2, 8]`
- `[1, 4, 5, 2, 8]`
- `[1, 4, 2, 5, 8]`

There are four comparisons altogether. The last compares 5
with 8, which are already in order.

The greatest value is now at the final position, although
other parts of the list may still need work.

</details>

## 2. How many passes

After which pass does the list first become *sorted*{.term}? What
evidence could tell our implementation that no further passes are needed?

<details class="dl-answer"><summary>answer</summary>

After the second pass, the list is `[1, 2, 4, 5, 8]`.
The fixed-pass implementation still completes all four
passes.

The third pass makes no swaps. That is information we
could use to decide whether another pass is necessary.

</details>

## 3. Insertion, traced

Imagine arranging `[3, 1, 4, 1, 5]` using
*insertion sort*{.term}. We can record the sorted prefix
after inserting each *element*{.term}.

What happens to the relative positions of the two
occurrences of 1?

<details class="dl-answer"><summary>answer</summary>

The sorted prefix develops as follows:

`[3]`, `[1, 3]`, `[1, 3, 4]`, `[1, 1, 3, 4]`,
`[1, 1, 3, 4, 5]`.

The second 1 is inserted after the first. Our insertion
sort moves elements only when they are strictly greater
than the value being inserted. Equal elements retain
their relative order: the algorithm is *stable*.

We will see a use for that property when we sort the
same collection by two different criteria.

</details>

## 4. Selection, traced

Our next list is `[64, 25, 12, 22, 11]`.
How would *selection sort*{.term} arrange it?
At the beginning of each pass, which positions can
we regard as settled?

<details class="dl-answer"><summary>answer</summary>

The first minimum is 11, which we exchange with 64.
The list becomes `[11, 25, 12, 22, 64]`.

The next two passes move 12 and 22 into their final
positions, giving `[11, 12, 22, 25, 64]`. On the
last pass the minimum of the remaining part, 25, is
already where it belongs.

There are at most $n-1$ exchanges of distinct positions.
If moving an element is expensive, we might want to
consider that count separately from the number of
comparisons.

</details>

## 5. Counting comparisons

We can compare the amount of work done by our
fixed-pass bubble sort on two very different inputs:
an ascending list and a descending list.

The cell counts element comparisons for several
different list lengths. What pattern do we expect
to see?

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

<details class="dl-answer"><summary>answer</summary>

The count is 45 for 10 elements and 190 for 20 elements.
The initial order does not affect the count for this
implementation.

The successive passes compare $n-1$, $n-2$, and so
on down to one pair of elements. Their sum is
$n(n-1)/2$. The decision about whether to swap depends
on the values, but the decision about whether to keep
making passes does not.

</details>

## 6. Stop when it is sorted

Could we use the information from one pass to make
a decision about the next?

Our function `bubble_counted(items)` should still
return the number of element comparisons and leave
the original list unchanged. The new stopping condition is a pass
that makes no swaps.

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
What can we establish about the list after a pass with no swaps? How
could the function record whether any swaps occurred during a pass?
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

Why does a pass with no swaps establish that the
remaining part is sorted? We could also investigate
the number of comparisons for an empty list and a
single-element list.

## 7. Best and worst on sorted data

Consider our three sorting algorithms when all
the elements are already in ascending order.
Which ones use that information to reduce their
work?

<details class="dl-answer"><summary>answer</summary>

Insertion sort needs $n-1$ element comparisons
for a non-empty ascending list, with no rightward
shifts.

Selection sort still examines every pair of
positions involved in its searches for minima.
The fixed-pass bubble sort also makes its usual
number of comparisons.

The early-stopping version of bubble sort needs
only $n-1$ comparisons on ascending data. Its
first pass establishes that no further swaps
are needed.

</details>

## 8. A million items

Imagine a list containing a million values.
How many element comparisons would the fixed-pass
bubble sort make?

Suppose a computer could perform ten million such
comparisons per second. We can use that hypothetical
rate to compare the cost with an algorithm making
approximately $n\log_2 n$ comparisons.

<details class="dl-answer"><summary>answer</summary>

The fixed-pass algorithm makes 499,999,500,000
comparisons. At the assumed rate that takes about
50,000 seconds, or nearly fourteen hours.

A million multiplied by its base-2 logarithm is
approximately twenty million. That number of
comparisons would take about two seconds at
the same rate.

These calculations illustrate a difference in
growth rates, not a measured running time. Real
programs also spend time doing other operations.

</details>

## 9. Selection sort from nothing

We have traced selection sort and examined its
decisions. Our next task is to develop the function
`selection_sort(items)` independently.

The function should return a new ascending list containing every
original occurrence, while leaving its argument unchanged.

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
The algorithm records the *index* of the smallest element. Knowing only
the minimum value would leave us without the position needed for the
swap. The slice `items[:]` creates a separate list to sort, preserving
the caller's original collection.
```

What tests would allow us to investigate all
three of those properties?

## 10. The guard goes first

In insertion sort, we used this condition:

`while j >= 0 and items[j] > current:`

How would reversing the two operands affect evaluation of the condition?

<details class="dl-answer"><summary>answer</summary>

With the original order, Python first checks
whether the index is still in the part of the list
we intend to examine.

If the conditions are reversed, Python may look
up `items[-1]` before checking that the index is
negative. That retrieves the last element, not
an element of the sorted prefix.

For these ordinary lists the reversed condition
still stops the loop. The original order more
directly expresses which positions we intend to
visit and prevents the unnecessary lookup.

</details>

## 11. Why copy

Both `bubble_counted` and `selection_sort` begin
with `items = items[:]`.

How could we design a test to detect the effect
of omitting that line?

<details class="dl-answer"><summary>answer</summary>

A slice creates a separate outer list. Without it,
the parameter would still refer to the caller's
list, and the algorithm's swaps would change that
list.

We could keep a copy of the input and compare its
contents with the argument after calling the
function. The built-in operations `sorted()` and
`.sort()` offer two examples of these different
contracts.

</details>

## 12. Length, then letters

A word-finding tool displays its results by word
length, with alphabetical order breaking ties.
We want `ordered` to contain the names in the
cell arranged according to that rule.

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
The first sort establishes alphabetical order. The stable second sort
preserves that order among names of equal length.
```

```solution
title: a shorter way you'll meet later
names = ["OTTER", "OWL", "HEDGEHOG", "BAT", "HARE", "WREN"]
ordered = sorted(names, key=lambda name: (len(name), name))
print(ordered)
---
The expression `lambda name: (len(name), name)` defines an anonymous
function. For each name, the function returns a pair containing its
length and the name itself. Pairs
sort by their first value, and use the second only to break a tie.
```

The first solution applies two stable sorts.
Could we find a collection of words for which
reversing the order of those sorts changes the
result?

## 13. The best first

<div class="dl-world" data-world="secret-messages">

Our codebreaker generates the 26 possible decodings
of an uppercase Caesar cipher. We would like to
rank them using a rough clue about English text.

The function `score(text)` should count the
occurrences of E, T, A, O, I and N. We want
`best` to contain a decoding with the highest
score.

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
The expression `letter in "ETAOIN"` identifies the six letters we want
to count. Once `score()` calculates that count, how could we use the
function as a sorting key to obtain the highest-scoring decoding?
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

What would a different score tell us about these
same candidates? We could compare several scoring
rules or present the leading candidates to a
person who can interpret them.

</div>

<div class="dl-world" data-world="pixel-art">

Our picture consists of rows of lit and dark
pixels. We would like to compare the rows by the
number of lit pixels in each.

The function `lit(row)` should count the
occurrences of #, and `busiest_first` should
contain the rows in descending order of that count.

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

How could we investigate whether equal counts
preserve the rows' relative order? What other
properties might a picture editor use to rank
its rows?

</div>

## 14. A function that calls itself

We can express binary search as a series of
smaller search problems. The following
implementation uses *recursion*: a function
calls itself with different arguments.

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

What are the cases in which the function returns
without another call? We can also trace the
intervals supplied to successive calls when the
target is absent.

<details class="dl-answer"><summary>answer</summary>

An empty interval and a matching midpoint are
both terminating cases.

Each recursive call describes a strictly smaller
interval. That gives us a reason to expect the
function to reach a terminating case for a finite
list. A recursive function that keeps making calls
without reaching such a case will eventually
encounter Python's recursion limit.

</details>

## 15. Better than n log n

How much information must a sorting algorithm
obtain about its input? Can a sort that relies
on comparisons guarantee fewer than order
$n\log n$ comparisons in the worst case?

<details class="dl-answer"><summary>answer</summary>

For $n$ distinct values there are $n!$ possible
input orderings. A comparison between distinct
values distinguishes two outcomes.

An algorithm using at most $k$ such comparisons
can distinguish at most $2^k$ possible orderings.
The worst-case comparison count must therefore be at least $\lceil\log_2(n!)\rceil$,
which grows on the order of $n\log n$.

An algorithm that knows something else about the
values may use other operations. Counting sort,
for example, can take advantage of integers in a
small known range.

</details>

## 16. One more item

A collection of a million elements is already
sorted. One new element arrives. How could we
incorporate it without sorting the whole
collection from the beginning?

<details class="dl-answer"><summary>answer</summary>

We could find its insertion position using a
binary search like the one in our searching
practice. That takes at most about twenty
midpoint inspections.

Inserting into a Python list can still require
moving all the elements after that position.
The cost of locating the position and the cost
of making room for the new element are different.

</details>

## 17. Same answers, different speed

Two sorting functions produce the same correct
results in our tests. One makes 45 comparisons
on ten elements, the other 90.

What more would we want to know before deciding
which function to use?

<details class="dl-answer"><summary>answer</summary>

We could compare their behaviour on different
input lengths and arrangements, using separate
copies of the same original data. We might also
count movements and measure elapsed time.

A choice between implementations can depend on
these results, their memory requirements and
how readily we can understand and maintain them.

</details>

## 18. From earlier: at most how many looks

A binary search on 64 elements repeatedly
reduces the number of remaining candidates.
The next cell models the maximum size of the
remaining interval after each unsuccessful
inspection.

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

What output do you expect?
```

<details class="dl-answer"><summary>why</summary>

The count is seven. Six reductions leave one
candidate, which still needs an inspection.
We can compare this with the count for a list
containing 63 elements.

</details>

## 19. From earlier: what a loop over a dictionary gives

Our stock record associates each kind of fruit
with a quantity. Which part of each entry does
the loop visit?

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

The final output is "pear". Iteration over a
*dictionary*{.term} visits its keys in insertion
order. We could instead use `.items()` to
visit the pairs.

</details>

## 20. From earlier: nothing back

A list method may change an object rather than
return a new one. What result does this call
assign to `result`?

```python exec
id: from-earlier-nothing-back-1
row = [1, 2]
result = row.append(3)
print(result)
```

```predict
What output do you expect?

- [1, 2, 3]
  - `append()` adds 3, and gives back the list.
- None
  - `append()` changes the list, and gives nothing back.
```

<details class="dl-answer"><summary>why</summary>

The result is `None`. The list has become
`[1, 2, 3]`, but `.append()` does not return
that list.

The method `.sort()` behaves similarly. Both
modify the existing object and return `None`.

</details>
