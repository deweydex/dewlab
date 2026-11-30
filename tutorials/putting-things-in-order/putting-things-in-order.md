---
title: "Sorting a list: bubble, insertion and selection sort"
year: "2026-2027"
version: 2026.10.10.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  bubble-sort-let-things-rise:
    covers: [MIT-6.8]
  insertion-sort-sort-like-you-sort-cards:
    covers: [MIT-6.8]
  selection-sort-find-the-smallest:
    covers: [MIT-6.8]
  comparing-our-sorts:
    covers: [MIT-6.8, CMPS-LO5]
---

# Sorting a list: bubble, insertion and selection sort

Python can sort a list in one line, with `sorted()`. Here it sorts three
numbers, and then the same three written as strings. What will the last
line print?

```python exec
id: sorted-in-one-line-1
print(sorted([10, 9, 100]))
print(sorted(["10", "9", "100"]))
```

```predict
What will the last line print?

- ['9', '10', '100']
  - They are the same numbers, so they sort the same way.
- ['10', '100', '9']
  - Strings are compared character by character, from the first.
```

The numbers are compared by their numeric value, while the strings are
compared character by character. `"10"` and `"100"` both start with `1`,
which precedes `9`. If we used that same rule on filenames, `file10`
would precede `file9`, although some file browsers use a different rule.
What should determine the order in a program that sorts numbered files?

Python provides efficient sorting tools for our *programs*{.term}.
By building bubble sort, insertion sort and selection sort ourselves,
we can investigate how different algorithms solve the same problem,
what work they do, and how to check the results. Sorting also gives us
the *sorted*{.term} data that binary search needs, as we saw in
[Searching a list](tutorial:finding-things).

A successful sort has two properties: the elements are in the requested
order, and the result contains exactly the original elements, including
any repeats. Merely producing an ascending list is not enough.

## The swap

Bubble sort and selection sort move *elements*{.term} by *swapping* two
of them. Insertion sort, as we'll write it, shifts elements along to make
room for another. Python allows us to exchange two elements in a single
assignment. Which positions will have different values after the next
cell runs?

```python exec
id: the-swap-1
numbers = [10, 20, 30, 40, 50]
numbers[1], numbers[3] = numbers[3], numbers[1]
print(numbers)
```

`a, b = b, a` works because Python calculates the whole right-hand side
first, and only then gives the values to the names on the left. Many other
languages need a spare *variable*{.term}: `spare = a`, then `a = b`, then
`b = spare`.

## Bubble sort: let things rise

*Bubble sort* compares each pair of neighbours, from the start of the list
to the end, and swaps any pair that is in the wrong order. After one full
pass, the largest element has bubbled up to the end. Then it repeats.

In this list, 90 is already at the end. 64, the next largest, starts at the
front. Where will it be after one pass?

```python exec
id: bubble-sort-let-things-rise-1
data = [64, 34, 25, 12, 22, 11, 90]
print("Start:", data)
for i in range(len(data) - 1):
    if data[i] > data[i + 1]:
        data[i], data[i + 1] = data[i + 1], data[i]
        print("  Swapped", i, "and", i + 1, ":", data)
    else:
        print("  No swap at", i, ":", data)
print("After one pass:", data)
```

64 moves to the right until it meets 90. In each pass, the largest value
in the part still being sorted reaches the end of that part. After $k$
passes, the last $k$ elements are in their final positions. This gives
us a reason to stop the inner loop a little earlier on each pass.

The next cell shows the whole sort. A bar, `|`, separates the part still
being processed from the elements known to be in their final positions.

```python exec
id: bubble-sort-let-things-rise-2
data = [64, 34, 25, 12, 22, 11, 90]
comparisons = 0
print("Start:", data)

for pass_number in range(len(data) - 1):
    still_to_check = len(data) - pass_number
    swaps = 0
    for i in range(still_to_check - 1):
        comparisons = comparisons + 1
        if data[i] > data[i + 1]:
            data[i], data[i + 1] = data[i + 1], data[i]
            swaps = swaps + 1
    print("Pass", pass_number + 1, ":", data[:still_to_check - 1], "|",
          data[still_to_check - 1:], "  swapped:", swaps)

print("Comparisons in total:", comparisons)
```

The bar moves one place left per pass, and the next pass makes one fewer
comparison. With this implementation, a pass that makes no swaps does
not stop the outer loop. Could we use the `swaps` count to finish early?

We can compare an ascending list with a descending list of the same
length. Which counts change: comparisons, swaps, or both?

### Your turn

The starter cell contains the lines of `bubble_sort(items)`, with their
indentation intact. Could we reconstruct the algorithm from the two
loops and the swap? It should modify the supplied list and return it
in ascending order. How would we test both the order and the preservation
of duplicate values?

```python exec
id: your-turn-1
            items[i], items[i + 1] = items[i + 1], items[i]
    return items
        for i in range(len(items) - 1 - pass_number):
def bubble_sort(items):
            if items[i] > items[i + 1]:
    for pass_number in range(len(items) - 1):
```

```inputs
guess: yes
bubble_sort([5, 2, 9, 1])
bubble_sort([1, 2, 3])        # already sorted
bubble_sort([7])              # one element
bubble_sort([])               # an empty list
```

```hint
The indentation tells you which line belongs inside which. Which line has
no indentation at all? Which two lines are a loop inside a loop?
```

```solution
def bubble_sort(items):
    for pass_number in range(len(items) - 1):
        for i in range(len(items) - 1 - pass_number):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
    return items
---
The inner loop stops `pass_number` places earlier each time, because that
many elements have settled at the end. With one element or none,
`range(len(items) - 1)` is empty, and the list comes back as it went in.
```

## Insertion sort: sort like you sort cards

Imagine building an ordered hand of cards one card at a time. Each new
card can be inserted into its place among the cards already in order.
*Insertion sort* uses this idea: the part at the start of the list stays
sorted as we take the next element, shift larger elements one place to
the right, and insert it into the resulting gap.

For `[5, 2, 9, 1]`, the sorted prefix starts as `[5]`, grows to `[2, 5]`,
then `[2, 5, 9]`, and finally contains the entire list.

```
FOR each index i from 1 to the end:
    SET current = items[i]
    SET j = i - 1
    WHILE j >= 0 AND items[j] > current:
        MOVE items[j] one place to the right
        DECREASE j by 1
    PUT current at position j + 1
RETURN items
```

### Your turn

Could we reconstruct `insertion_sort(items)` from the lines below and
the pseudocode? Notice the role of `current`: why must we save it before
moving other elements into its place?

```python exec
id: your-turn-2
        items[j + 1] = current
            j = j - 1
def insertion_sort(items):
        current = items[i]
    return items
        while j >= 0 and items[j] > current:
    for i in range(1, len(items)):
            items[j + 1] = items[j]
        j = i - 1
```

```inputs
guess: yes
insertion_sort([5, 2, 9, 1])
insertion_sort([1, 2, 3])
insertion_sort([3, 3, 1])     # two the same
insertion_sort([])
```

```hint
Follow the pseudocode above, one line at a time. `current` has to be
taken out before anything moves into its place.
```

```solution
def insertion_sort(items):
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1
        while j >= 0 and items[j] > current:
            items[j + 1] = items[j]
            j = j - 1
        items[j + 1] = current
    return items
---
The `while` stops at the first element that is not larger than `current`,
so an already sorted list of $n$ elements needs only $n-1$ element
comparisons and no rightward shifts. Equal elements also need no shift.
This is one reason insertion sort works well on nearly sorted data.
```

## Selection sort: find the smallest

*Selection sort* finds the smallest element in the part of the list not yet
sorted, and swaps it to the front of that part. Then it finds the next
smallest, and so on. With a hand of cards, you would search all of them
for the lowest, put it first, and then search the rest.

### Your turn

The selection sort in the cell below has a subtle bug. Our task is to
find evidence of it, explain why it happens, and repair the algorithm.
We can begin with the supplied test cases. What should `smallest` refer
to at each point in the inner loop? Can we construct the smallest possible
counterexample to the current implementation?

```python exec
id: your-turn-3
def selection_sort(items):
    for i in range(len(items) - 1):
        smallest = i
        for j in range(i + 1, len(items)):
            if items[j] < items[i]:
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]
    return items
```

```inputs
guess: yes
selection_sort([5, 4, 3, 2, 1])
selection_sort([3, 1, 2])
selection_sort([4, 1, 3, 2])
```

```hint
Trace `[3, 1, 2]` by hand. When `j` reaches 2, which element is it being
compared with, and which should it be compared with?
```

```solution
def selection_sort(items):
    for i in range(len(items) - 1):
        smallest = i
        for j in range(i + 1, len(items)):
            if items[j] < items[smallest]:
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]
    return items
---
The broken version compared each element with `items[i]`, the first of the
unsorted part, and not with the smallest found so far. So it found the
*last* element smaller than the first, which is not always the smallest.
It sorted `[5, 4, 3, 2, 1]` anyway, and gave `[2, 1, 3]` for `[3, 1, 2]`.
A reversed list is a good test, and not enough on its own.
```

## Sorting with a key

The order we need is not always the natural numeric or text order of
the elements themselves. `sorted()` accepts a *function*{.term} as its
`key=` argument, using the comparable values that function returns.
With `reverse=True`, it sorts those keys in descending order.

```python exec
id: sorting-with-a-key-1
words = ["OTTER", "OWL", "HEDGEHOG", "BAT", "HARE"]
print(sorted(words))
print(sorted(words, key=len))

def last_letter(word):
    return word[-1]

print(sorted(words, key=last_letter))
```

`key=len` sorts by length, and `key=last_letter` by the last letter. The
function is passed without brackets, as `generate_sequence` was given a
rule in [Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids).
`sorted()` calls it on each element. Words with the same length keep the
order they came in, so `"OWL"` stays before `"BAT"`. A sort with that
property is called *stable*. Could we find a way to sort these words by
length first, with alphabetical order breaking ties?

A list also has a `.sort()` method, which sorts that list in place. What
will this print?

```python exec
id: sorting-with-a-key-2
numbers = [3, 1, 2]
result = numbers.sort()
print(result)
```

```predict
What will it print?

- [1, 2, 3]
  - `.sort()` sorts the list, and gives it back.
- None
  - `.sort()` changes the list it belongs to, and gives nothing back.
- [3, 1, 2]
  - `result` holds the list from before it was sorted.
```

The result displayed is `None`. Like `append()`, `.sort()` modifies
`numbers` in place. By contrast, `sorted()` returns a new list and does
not reorder the original. The difference is the one from
[Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids):
change the list you were given, or return a new one.

### Your turn

<div class="dl-world" data-world="secret-messages">

The dictionary `counts` holds the frequency of each coded letter. Could
we use `how_often` as a sorting key to obtain `by_count`, from most to
least frequent? E and T are often among the most frequent English
letters. What shift would each of the top two suggest? How could we
check those hypotheses against a decoded message?

```python exec
id: your-turn-4--secret-messages
counts = {"W": 6, "K": 3, "H": 9, "Q": 2, "P": 2, "B": 1, "L": 3,
          "V": 1, "J": 2, "D": 2, "E": 1, "U": 2, "G": 1}

def how_often(letter):
    return counts[letter]

by_count = []
print(by_count)
```

```inputs
by_count[:3]
```

```hint
`sorted(counts)` sorts the keys. Which `key=` sorts them by their count,
and what puts the largest first?
```

```solution
counts = {"W": 6, "K": 3, "H": 9, "Q": 2, "P": 2, "B": 1, "L": 3,
          "V": 1, "J": 2, "D": 2, "E": 1, "U": 2, "G": 1}

def how_often(letter):
    return counts[letter]

by_count = sorted(counts, key=how_often, reverse=True)
print(by_count)
---
H, then W. If H is a coded E and W a coded T, both are three letters on,
so a shift of 3 is a plausible hypothesis. The two frequencies agree
with that hypothesis, but checking whether the decoded message is
meaningful remains important.
```

</div>

<div class="dl-world" data-world="pixel-art">

Each colour in `colours` has three components, red, green and blue, from
0 to 255. Our `brightness` function computes the weighted grayscale
estimate from [Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids).
Could we sort the colours by that estimate, largest first, and store
the result as `brightest_first`? How does the order differ from sorting
the three-component lists directly?

```python exec
id: your-turn-4--pixel-art
colours = [[255, 0, 0], [0, 255, 0], [0, 0, 255], [255, 255, 0], [128, 128, 128]]

def brightness(colour):
    return 0.299 * colour[0] + 0.587 * colour[1] + 0.114 * colour[2]

brightest_first = []
print(brightest_first)
```

```inputs
brightest_first
```

```hint
`sorted(colours)` compares the lists as they are. Which `key=` makes it
compare the brightness of each colour, and what puts the largest first?
```

```solution
colours = [[255, 0, 0], [0, 255, 0], [0, 0, 255], [255, 255, 0], [128, 128, 128]]

def brightness(colour):
    return 0.299 * colour[0] + 0.587 * colour[1] + 0.114 * colour[2]

brightest_first = sorted(colours, key=brightness, reverse=True)
print(brightest_first)
---
Yellow, green, grey, red, blue. The weighted estimate ranks pure green
above mid-grey and pure blue below pure red. Without `key=`, `sorted()`
would compare the RGB lists lexicographically, starting with red, rather
than using our grayscale estimate.
```

</div>

## Comparing our sorts

All three algorithms should produce the same ascending values. How much
work does each need? We can count comparisons between elements as one
measure of cost. The next cell measures bubble sort on reversed lists
of 10, 50, 100 and 200 elements. What happens to the count when the size
doubles?

```python exec
id: comparing-our-sorts-1
def bubble_sort_counted(items):
    items = items[:]
    comparisons = 0
    for pass_number in range(len(items) - 1):
        for i in range(len(items) - 1 - pass_number):
            comparisons = comparisons + 1
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
    return comparisons

for size in [10, 50, 100, 200]:
    backwards = list(range(size, 0, -1))
    print("Size", size, ":", bubble_sort_counted(backwards), "comparisons")
```

When the size doubles, the comparisons go up about four times: 4,950 for
100 items, 19,900 for 200. Each of the three sorts makes about
$\frac{n(n-1)}{2}$ comparisons in its worst case, and that grows in
proportion to $n^2$, written $O(n^2)$.

| Items | Worst-case element comparisons |
|---|---:|
| 10 | 45 |
| 1,000 | 499,500 |
| 1,000,000 | 499,999,500,000 |

An actual running time depends on the computer, the comparison operation
and the implementation. Counting operations lets us compare the growth
without relying on a particular machine.

Faster algorithms exist. Merge sort has worst-case time complexity
$O(n \log n)$, and Python's built-in sorting uses an adaptive, stable
sorting algorithm based on merging ordered runs.

Could we design a fair experiment using the cell below? We can count
element comparisons in each of our three sorts on ascending, descending
and shuffled lists of the same size. Each algorithm should receive its
own copy of the same input so that an earlier sort cannot change the
next experiment. Which algorithm's comparison count depends on the
original order? What other operations might be worth counting?

```python exec
id: comparing-our-sorts-2
# Your experiments: three sorts, three kinds of list.
```

## Looking back

Insertion sort can take advantage of nearly sorted data. Our basic
bubble sort and selection sort implementations make the same number
of element comparisons regardless of the initial order. What would you
want to know about the data, the required output and the cost of moving
items before choosing an algorithm?

A challenge: *Shell sort* extends insertion sort by first sorting
subsequences of elements separated by a gap, such as 4, then reducing
the gap until it reaches 1. The final pass is ordinary insertion sort,
which may then have less work to do. Could we adapt our insertion sort
using the starter below? We can test that the result matches `sorted()`
for several inputs, then compare its element-comparison counts with
ordinary insertion sort. Do different gap sequences change the result
of the experiment?

```python challenge
# Shell sort: insertion sort on elements `gap` apart, for smaller and smaller gaps.
def shell_sort(items):
    gap = len(items) // 2
    while gap > 0:
        # An insertion sort, where "the element before" is `gap` places back.
        gap = gap // 2
    return items

print(shell_sort([64, 34, 25, 12, 22, 11, 90]))
```

The next page,
[Designing and testing good functions](tutorial:building-reusable-tools),
turns the testing you did here, with lists chosen to find a sort's
mistakes, into tests a program runs for you.

## Where to read more

These resources explore the behaviour, implementation and cost of sorting
algorithms.

Bingmann, T. (2013). *15 Sorting Algorithms in 6 Minutes*.
<https://www.youtube.com/watch?v=kPRA0W1kECg>. It shows sorting as sound
and as pictures at once. The difference between the $n^2$ sorts and the
$n \log n$ ones is plain here in a way no table of numbers manages.

Computerphile (2013). *Getting Sorted & Big O Notation*.
<https://www.youtube.com/watch?v=kgBjXUE_Nwc>. It explains why the growth
rate matters more than the constant factor. That is the main argument of
the comparison section.

Python Software Foundation. *Sorting Techniques*.
<https://docs.python.org/3/howto/sorting.html>. It explains how `sorted()`
and `key=` work, including why Python's sort is stable, and when that matters.

Polylog (2022). *The Simplest Sorting Algorithm (You've Never Heard Of).*
<https://www.youtube.com/watch?v=_W0yUJlscRA>. The *algorithm*{.term} has two *loops*{.term}
and one swap. It looks wrong, but it sorts. Polylog shows why it works.
The video is four minutes long. Compare it with the three sorts on this
page. Which one is it closest to?
