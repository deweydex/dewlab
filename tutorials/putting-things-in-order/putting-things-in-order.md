---
title: "Sorting a list: bubble, insertion and selection sort"
year: "2026-2027"
version: 2026.12.16.1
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

Imagine a folder of photographs named `1.jpg`, `2.jpg`, and
so on. In what order would you expect to see them? The answer
depends on how the program compares their names.

Python can sort a collection using `sorted()`. The next cell calls the
function first with three integers, then with strings containing the
same digits.
Will both calls arrange the values in the same order?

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

Numbers are compared by their numeric value. Strings are compared
character by character, beginning with the first: both "10" and
"100" start with a character that comes before "9". Our photographs
might therefore appear in a different order depending on whether
we compare the names themselves or interpret the numeric parts.

Sorting involves more than arranging things from smallest to largest.
We need to decide what the order means and ensure that every original
element, including repeated values, appears in the result. We will
investigate three ways of solving that problem, and then explore how
Python's sorting tools let us choose the order ourselves.

In [Searching a list](tutorial:finding-things), we saw why sorted
collections can be useful: their order allows binary search to rule
out parts of the collection.

## The swap

Our first two algorithms will exchange the positions of pairs of
*elements*{.term}. Python provides a convenient way to make that
exchange in a single assignment.

```python exec
id: the-swap-1
numbers = [10, 20, 30, 40, 50]
numbers[1], numbers[3] = numbers[3], numbers[1]
print(numbers)
```

The values on the right-hand side are evaluated before the assignments
to the positions on the left. With a pair of names, `a, b = b, a`
works in the same way.

We could also use a temporary *variable*{.term}: store the original
value of `a` in `spare`, replace `a` with `b`, then replace
`b` with `spare`. Why would the last step give a different result
if we had not stored the original value first?

## Bubble sort: let things rise

Suppose we can compare only two neighbouring elements at a time.
If those two are in the wrong order, we can exchange them. Beginning
at the left, we repeat this operation for each adjacent pair.

That is one pass of *bubble sort*. In our next example, 90 is
already at the right-hand end and 64 starts at the left. Where
will 64 be after the pass?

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

At every comparison, the larger of the two values ends up on the
right. As we travel across the list, that lets a maximum value
reach the end. On a second pass we can leave the maximum value at the end of the list,
since that position is already settled.

The cell below repeats the passes. A bar in the output separates
the part still being processed from the positions that have
settled.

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

Notice how the bar moves one position to the left on each pass.
After $k$ passes, the last $k$ elements are in their final
positions. This gives us a reason to compare one fewer pair
on the next pass.

The output also records the number of swaps. What would a pass
with no swaps tell us about the list? We could use that information
to finish early, rather than continue through all the remaining
passes.

### Your turn

The lines of `bubble_sort(items)` are in the starter cell, but
their order has been mixed up. Reconstructing the function gives us
an opportunity to express the two levels of repetition and the
condition for a swap.

The finished function should modify the supplied list and return the
sorted list. How could our tests check both the ordering and the
preservation of every occurrence, including duplicates?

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

There is another way of organising a hand of cards. We can pick up
the cards one by one, inserting each into the appropriate position
among those already in our hand.

*Insertion sort* maintains a sorted part at the beginning of a
list. With `[5, 2, 9, 1]`, that part begins as `[5]`. The
next two cards extend it to `[2, 5]` and then `[2, 5, 9]`.
Finally, inserting 1 puts the whole list in order.

Rather than repeatedly swapping neighbours, the following algorithm
holds the current element separately and moves larger elements to
the right. Once a gap appears in the right place, we can put the
current element back.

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

The next cell gives us the pieces of `insertion_sort(items)`.
One way to decide their order is to trace the insertion of 1 into
the sorted prefix of our example. Which values must move, and
what happens to the position of the gap as `j` decreases?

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

We could compare two lists containing the same elements in very
different orders. An ascending list requires no rightward shifts;
a descending list requires many. This difference will be useful
when we compare the costs of sorting.

## Selection sort: find the smallest

Our third algorithm approaches the card problem differently.
Imagine choosing the smallest card from the whole hand and laying
it on the table. We can then find the smallest card of those
remaining and place it beside the first.

*Selection sort* maintains a sorted prefix by searching the
unsorted part for its minimum and exchanging that element with
the first one in the unsorted part.

### Your turn

The following implementation of selection sort produces the intended
result for some lists, but the inner loop does not always identify the
smallest element.

The three cases give us evidence to investigate. In the inner
loop, what is the meaning of `smallest` supposed to be?
A trace of a list with just three values may reveal the problem
more clearly than a long one.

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
A trace of `[3, 1, 2]` may help. When `j` reaches 2, which two elements
does the condition compare? Which pair would we want to compare?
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
unsorted part, and not with the smallest found so far. The loop therefore selected the *last* element smaller than the first,
which need not be the minimum. The descending list `[5, 4, 3, 2, 1]`
happened to produce a correct result, whereas `[3, 1, 2]` became
`[2, 1, 3]`. Those two inputs investigate different behaviour.
```

After repairing the function, we can compare the results with
Python's `sorted()` on examples of our own. Could we find a
list where selection sort makes fewer movements than bubble sort,
even though both examine the same number of pairs?

## Sorting with a key

In the photograph example at the beginning, we wanted to compare
one property of each name rather than the whole string. The
`key=` argument to `sorted()` lets us supply a
*function*{.term} that computes the value to compare.

Here we have a list of words and three different possible
orderings.

```python exec
id: sorting-with-a-key-1
words = ["OTTER", "OWL", "HEDGEHOG", "BAT", "HARE"]
print(sorted(words))
print(sorted(words, key=len))

def last_letter(word):
    return word[-1]

print(sorted(words, key=last_letter))
```

The first result is alphabetical; the second is in order of length,
and the third uses the final letter of each word. Notice that
`len` and `last_letter` are passed without parentheses. We
are supplying the functions themselves, just as
`generate_sequence` received a rule in
[Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids).
Python calls the key function for each element.

OWL and BAT have the same length. When we sort by length, they
remain in their original relative order. This property is called
*stability*. What would we get if we sorted alphabetically first,
then sorted that result by length?

A list also offers a method, `.sort()`. The following example
investigates how `.sort()` differs from `sorted()`.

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

The printed result is `None`. The method has changed the
contents of `numbers` rather than returning a sorted list.
We can see the effect by displaying `numbers` itself. In
contrast, `sorted(numbers)` creates a new list.

Our choice depends on what we want to preserve, as in
[Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids).

### Your turn

<div class="dl-world" data-world="secret-messages">

The codebreaker from our dictionaries tutorial has counts for
each letter in an encrypted message. Rather than examining only
the most frequent letter, we can rank all the letters. The
function `how_often` already tells us the frequency for one
letter. We want `by_count` to contain the letters from most
frequent to least frequent.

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
H comes first with 9 occurrences, then W with 6. K and L each occur
3 times. Python keeps tied letters in their original order, so K is
third here. What would change if L came before K in the dictionary?

If E became H and T became W, both moved three places. We could try
shifting the message back three places and see whether it makes sense.
```

A frequency ranking gives us a set of clues. What if the most
frequent letters of the message do not correspond to E and T?
We might compare several proposed shifts by looking at the
resulting text.

</div>

<div class="dl-world" data-world="pixel-art">

An RGB colour is represented by three values. Comparing those
lists directly starts with the red component, but what if we want
to order the colours by a grayscale estimate instead?

The `brightness` function calculates the weighted value we
explored in [Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids).
Our task is to arrange the original colours in `brightest_first`
according to that value, beginning with the largest.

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
`sorted(colours)` compares the lists element by element. Which key
function would compare colours by brightness, and how could we reverse
the resulting order?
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

A palette editor might let somebody choose between several
orderings of the same colours. What other properties would you
want to sort them by?

</div>

## Comparing our sorts

All three of our sorting functions should produce the same
ascending values, but they reach that result in different ways.
We can begin measuring their work by counting comparisons between
elements.

The next cell makes reversed lists of four different sizes and
counts the comparisons made by our fixed-pass bubble sort. What
relationship do you expect between the list length and the count?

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

A hundred elements require 4,950 comparisons; two hundred require
19,900. The count is $\frac{n(n-1)}{2}$, the sum of the lengths
of the successive passes. All three of our algorithms have this
worst-case comparison count. Its growth is proportional to $n^2$,
described as $O(n^2)$.

| Items | Worst-case element comparisons |
|---|---:|
| 10 | 45 |
| 1,000 | 499,500 |
| 1,000,000 | 499,999,500,000 |

Other approaches can require much less work. Merge sort, for
example, has worst-case time complexity $O(n\log n)$.
Python's built-in sorting uses an adaptive, stable algorithm
that takes advantage of ordered runs in the data.

For the three sorts we have written, how does the initial order
affect the work? We have a place to design an experiment below.
One useful starting point would be to compare ascending,
descending and shuffled lists of equal length.

```python exec
id: comparing-our-sorts-2
# Your experiments: three sorts, three kinds of list.
```

Each function needs its own copy of the input so that one
experiment does not change the next. We could record the
number of element comparisons and the number of movements
separately. How might those results affect our choice of
algorithm if moving an element were especially expensive?

## Looking back

What could we establish about the processed part of the list after each
pass of an algorithm? Those properties help us understand correctness
as well as the amount of work involved.

*Shell sort* offers a chance to develop a new algorithm from
one we already know. Each pass sorts subsequences of elements separated
by a gap, such as 4. Successive passes reduce the gap until the final
gap is 1.
The final pass is ordinary insertion sort, but by that point
many elements may already be close to their final positions.

The starter below provides the changing gap. Can we adapt our
insertion sort to work with elements that far apart? Once the
results agree with Python's `sorted()`, we can explore how
different gap sequences affect the number of comparisons.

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
develops our experiments into tests that can check a function's
behaviour automatically.

## Where to read more

Bingmann, T. (2013). *15 Sorting Algorithms in 6 Minutes*.
<https://www.youtube.com/watch?v=kPRA0W1kECg>. Sorting algorithms
represented through moving bars and sound, offering another way
to compare their behaviour.

Computerphile (2013). *Getting Sorted & Big O Notation*.
<https://www.youtube.com/watch?v=kgBjXUE_Nwc>. An explanation of
how we describe the growth of the work involved in algorithms.

Python Software Foundation. *Sorting Techniques*.
<https://docs.python.org/3/howto/sorting.html>. Examples of
custom keys and stable sorting.

Polylog (2022). *The Simplest Sorting Algorithm (You've Never Heard Of).*
<https://www.youtube.com/watch?v=_W0yUJlscRA>. A fourth sorting
algorithm with two *loops*{.term} and a swap. Which of the
three algorithms on this page is it closest to, and why?
