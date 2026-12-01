---
title: "Lists and looping over them — Practice"
practice_for: lists-and-sequences
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Lists and looping over them — Practice

A list lets us work with several values as one collection.
We can examine their positions, construct new sequences and
look for relationships between neighbouring elements.

These problems begin with the ways we retrieve elements and
move towards calculations involving a whole collection.

## 1. Which element

We have a list of five numbers. Which one does the following
index identify?

```python exec
id: which-element-1
xs = [10, 20, 30, 40, 50]
print(xs[-2])
```

```predict
type: number

What output do you expect?
```

For the same list, we can also investigate:

- (a) `xs[0]`
- (b) `xs[2]`
- (c) `xs[-1]`
- (d) `xs[5]`
- (e) `len(xs)`

<details class="dl-answer"><summary>answer</summary>

The results of (a), (b) and (c) are 10, 30 and 50.
The length in (e) is 5, but that is not a valid index:
(d) raises an `IndexError`.

For a list of five *elements*{.term}, the non-negative
indexes run from 0 through 4. Negative indexes let us
express positions relative to the other end.

</details>

## 2. Slices

A *slice*{.term} retrieves a collection of elements.
Using the same five numbers, what would we expect from
each of these expressions?

- (a) `xs[1:3]`
- (b) `xs[:2]`
- (c) `xs[3:]`
- (d) `xs[:]`
- (e) `xs[::2]`
- (f) `xs[::-1]`

```python exec
id: slices-1
xs = [10, 20, 30, 40, 50]
print(xs[1:3])
```

<details class="dl-answer"><summary>answer</summary>

The results are:

- (a) `[20, 30]`
- (b) `[10, 20]`
- (c) `[40, 50]`
- (d) `[10, 20, 30, 40, 50]`, as a new list
- (e) `[10, 30, 50]`
- (f) `[50, 40, 30, 20, 10]`

A third value in a slice specifies its step. A step
of 2 selects alternate elements, while a step of −1
with omitted boundaries traverses the list backwards.

</details>

## 3. Past the end

An index outside the list raises an exception. What
happens when the boundary of a slice extends beyond
the list?

```python exec
id: past-the-end-1
xs = [10, 20, 30, 40, 50]
print(xs[3:100])
```

```predict
What output do you expect?

- [40, 50]
  - A slice stops at the end of the list, however far its number goes.
- An error
  - There is no index 100, so the slice fails, like `xs[100]` would.
```

<details class="dl-answer"><summary>why</summary>

The result is `[40, 50]`. Python adjusts the
boundaries of a slice to the available positions.
A slice may therefore return fewer elements than
we were expecting, including none at all.

What would a slice beginning at index 100 produce?

</details>

## 4. MOON from NOON

A string is immutable, but we can use its contents
to construct another string. We want `new_word` to
contain "MOON", using part of the original "NOON".

```python exec
id: moon-from-noon-1
word = "NOON"

print(new_word)
```

```inputs
new_word
```

```solution
word = "NOON"
new_word = "M" + word[1:]
print(new_word)
---
`word[1:]` is `"OON"`, everything from index 1 to the end. `word` itself
is still `"NOON"`.
```

What would we see if we displayed both names after
the calculation?

## 5. Ten squares

We want a list named `squares` containing the
squares of the integers 1 through 10, in order.

```python exec
id: ten-squares-1
squares = []

print(squares)
```

```inputs
squares
```

```solution
squares = []
for number in range(1, 11):
    squares.append(number ** 2)
print(squares)
---
`[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]`. `range(1, 11)` starts at 1, and
stops before 11.
```

Could we change the range to construct a list of
squares beginning at a different integer?

## 6. Fibonacci

The Fibonacci sequence begins 1, 1. Each successive
term is the sum of the previous two.

We already have a list containing the first two
terms. Our challenge is to extend `fibs` until
it contains the first fifteen terms.

```python exec
id: fibonacci-1
fibs = [1, 1]

print(fibs)
```

```inputs
fibs
```

```hint
`fibs[-1]` is the last term so far, and `fibs[-2]` the one before it. How
many times does the loop need to add a term, if two are there already?
```

```solution
title: with what you've met so far
fibs = [1, 1]
for count in range(13):
    fibs.append(fibs[-1] + fibs[-2])
print(fibs)
```

```solution
title: another way
fibs = [1, 1]
while len(fibs) < 15:
    fibs.append(fibs[-1] + fibs[-2])
print(fibs)
---
The `while` condition describes the stopping point in terms of the
list's length: fifteen terms. Negative indexes retrieve the last two
terms without calculating their positions from the length.
```

The two solutions express the stopping point
differently. What would each need to change
if the starting list already contained five terms?

## 7. The golden ratio

Our Fibonacci list allows us to investigate another
sequence: the ratios of successive terms.

```python exec
id: the-golden-ratio-1
fibs = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
for index in range(1, len(fibs)):
    print(fibs[index] / fibs[index - 1])
```

<details class="dl-answer"><summary>answer</summary>

The ratios approach approximately 1.6180339887,
the *golden ratio*, whose exact value is
$(1 + \sqrt{5})/2$. They alternate below and above
that value.

Our computation illustrates convergence. A mathematical
argument would establish the behaviour of the infinite
sequence. We explore this distinction further in
[Limits: getting closer without arriving](tutorial:approaching-a-limit).

Here the index is useful because the calculation involves
two neighbouring terms.

</details>

## 8. Backwards

Suppose we want to traverse a list from its other end.
Can we construct `result`, a new list containing the
elements of `xs` in reverse order, without using a
reversal method or a slice?

```python exec
id: backwards-1
xs = [10, 20, 30, 40, 50]
result = []

print(result)
```

```inputs
result
```

```hint
The last index is `len(xs) - 1`, and the first is 0. Can a `range` count
down between them?
```

```solution
title: with what you've met so far
xs = [10, 20, 30, 40, 50]
result = []
for index in range(len(xs) - 1, -1, -1):
    result.append(xs[index])
print(result)
---
The range counts down from the last index to 0. Since the stopping
value is excluded, we use -1 to include index 0.
```

```solution
title: a shorter way you'll meet later
xs = [10, 20, 30, 40, 50]
result = xs[::-1]
print(result)
---
A slice with a step of -1 walks backwards through the whole list.
```

How would we check that the original list remains
unchanged? An empty list offers another case to examine.

## 9. The longest word

Imagine examining words in a collection and keeping
the longest seen so far. The variable `longest`
should contain the first word of maximum length
in the non-empty list.

```python exec
id: the-longest-word-1
words = ["OTTER", "OWL", "HEDGEHOG", "BAT"]

print(longest)
```

```inputs
longest
```

```solution
title: with what you've met so far
words = ["OTTER", "OWL", "HEDGEHOG", "BAT"]
longest = words[0]
for word in words:
    if len(word) > len(longest):
        longest = word
print(longest)
```

```solution
title: a shorter way you'll meet later
words = ["OTTER", "OWL", "HEDGEHOG", "BAT"]
longest = max(words, key=len)
print(longest)
---
`key=len` tells `max()` to compare the words by their length. Both approaches keep the first word of maximum length. A pair of words
of equal length would let us test that behaviour.
```

Can we invent a list on which changing a strict
comparison to an inclusive comparison would produce
a different result?

## 10. Above the average

A report on a non-empty collection of numbers
needs to tell us how many are strictly above its
arithmetic mean. The answer will be stored in
`above`.

```python exec
id: above-the-average-1
numbers = [4, 8, 15, 16, 23, 42]

print(above)
```

```inputs
above
```

```solution
numbers = [4, 8, 15, 16, 23, 42]
total = 0
for number in numbers:
    total = total + number
average = total / len(numbers)

above = 0
for number in numbers:
    if number > average:
        above = above + 1
print(above)
---
The average is 18, with two values above the mean. This approach makes
two passes: the first calculates the mean and the second compares each
number with that result. The comparison uses the final
mean, not the running mean as each number is visited.
```

A list whose entries are all equal would let us
investigate the word "strictly" in that description.

## 11. Most often

We want to identify the value occurring most
frequently in a non-empty list. If several values
have the same greatest frequency, `most` should
contain the one that occurs first.

```python exec
id: most-often-1
numbers = [3, 7, 3, 9, 7, 3, 1]

print(most)
```

```inputs
most
```

```hint
`numbers.count(number)` says how many times `number` appears. Keep the best number
so far, and how many times it appears.
```

```solution
numbers = [3, 7, 3, 9, 7, 3, 1]
most = numbers[0]
for number in numbers:
    if numbers.count(number) > numbers.count(most):
        most = number
print(most)
---
3, three times. `numbers.count()` walks the whole list, inside a loop that
walks the whole list too, so the work grows with the square of the length.
For a list twice as long, this approach does roughly four times the
work. Later, dictionaries will give us another way to count frequencies.
The strict comparison keeps the first occurrence when counts tie.
```

What might happen to the amount of work done
by this program if the collection grew to several
thousand elements? We will explore another way of
representing frequencies when we meet dictionaries.

## 12. Once each

Imagine creating an index of all the different
values that appear in a collection. We want
`once` to contain each value exactly once,
in the order of its first appearance.

```python exec
id: once-each-1
numbers = [3, 7, 3, 9, 7, 3, 1]
once = []

print(once)
```

```inputs
once
```

```solution
numbers = [3, 7, 3, 9, 7, 3, 1]
once = []
for number in numbers:
    if number not in once:
        once.append(number)
print(once)
---
`[3, 7, 9, 1]`. The list `once` serves as both the result and a record
of the values already encountered. `number not in once` is `True`
when `number` is not in the list yet.
```

Could we check our result by applying the same
operation again? Would a list containing no
duplicates change at all?

## 13. Next door

<div class="dl-world" data-world="secret-messages">

Repeated letters can provide clues about an
encoded message. We want `doubles` to contain
the index of each letter that is identical to
the letter immediately after it.

```python exec
id: next-door-1--secret-messages
message = "MEET ME BY THE OLD TREE"
doubles = []

print(doubles)
```

```inputs
doubles
```

```hint
Using indexes lets us retrieve both members of each adjacent pair.
Which final index has a following letter?
```

```solution
message = "MEET ME BY THE OLD TREE"
doubles = []
for index in range(len(message) - 1):
    if message[index] == message[index + 1]:
        doubles.append(index)
print(doubles)
---
`[1, 21]`, the EE in MEET and the EE in TREE. `range(len(message) - 1)`
stops one early, so `index + 1` never runs off the end.
```

What should the result be for "EEE"? The two
overlapping pairs give us an interesting case
to investigate.

</div>

<div class="dl-world" data-world="pixel-art">

We will describe one kind of edge in a picture
as a transition from a brightness below 128 to
one at least 128 immediately to its right.
The list `edges` should contain the indexes
of the darker pixels at those transitions.

```python exec
id: next-door-1--pixel-art
row = [20, 30, 200, 210, 40, 250, 240, 10]
edges = []

print(edges)
```

```inputs
edges
```

```hint
Using indexes lets us retrieve both members of each adjacent pair.
Which final index has a neighbouring pixel to its right?
```

```solution
row = [20, 30, 200, 210, 40, 250, 240, 10]
edges = []
for index in range(len(row) - 1):
    if row[index] < 128 and row[index + 1] >= 128:
        edges.append(index)
print(edges)
---
`[1, 4]`. `range(len(row) - 1)` stops one early, so `index + 1` never runs
off the end. This is a simple threshold-based transition detector. More general
image edge detectors can consider changes in several directions and
the magnitude of those changes.
```

What would happen if we reversed the row?
How might we develop a detector that recognised
transitions in both directions?

</div>

## 14. From earlier: a condition that is always true

The following program is intended to identify an
uppercase vowel. We can investigate its condition
using a letter that is not a vowel.

```python exec
id: from-earlier-always-true-1
letter = "T"
if letter == "A" or "E" or "I" or "O" or "U":
    print("vowel")
else:
    print("not a vowel")
```

<details class="dl-answer"><summary>answer</summary>

The first operand compares `letter` with "A".
The remaining operands are non-empty strings,
which are truthy in Python.

To express the intended rule using comparisons,
we need a comparison for each letter:
`letter == "A" or letter == "E" or ...`.

For a single uppercase character, the expression
`letter in "AEIOU"` expresses the same rule.

</details>

## 15. From earlier: how many times round

What sequence of values does this loop visit?
The counter provides a way to check our prediction.

```python exec
id: from-earlier-how-many-times-1
count = 0
for number in range(2, 20, 3):
    count = count + 1
print(count)
```

```predict
type: number

What output do you expect?
```

<details class="dl-answer"><summary>why</summary>

The range produces 2, 5, 8, 11, 14 and 17, excluding the stopping value
20. The count is therefore 6.

</details>

## 16. From earlier: print or return

A function can calculate a value and display it.
Its caller may also want to use that value in
another calculation.

What result does the call below actually give
its caller?

```python exec
id: from-earlier-print-or-return-1
def double(n):
    print(n * 2)

result = double(4)
print(result)
```

```predict
What will the last line print?

- 8
  - `result` holds what `double` calculated.
- None
  - `double` prints its answer, and gives nothing back.
- An error
  - A function with no `return` cannot be used after an `=`.
```

<details class="dl-answer"><summary>why</summary>

The first output is 8, displayed from inside
the function. The second is `None`, the result
of calling a function whose execution reaches
the end without returning a value.

If the function instead used `return n * 2`,
the caller would receive the number 8 and
display it once.

</details>
