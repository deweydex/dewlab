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

These problems explore *lists*{.term} through indexing, slicing, building
sequences and searching them, with three connections to earlier pages.
We can use the cells to investigate our predictions, especially what
happens at the beginning and end of a list.

## 1. Which element

```python exec
id: which-element-1
xs = [10, 20, 30, 40, 50]
print(xs[-2])
```

```predict
type: number

What will it print?
```

What would each expression give for the same `xs`? We can compare our
predictions with the results in the cell.

- (a) `xs[0]`
- (b) `xs[2]`
- (c) `xs[-1]`
- (d) `xs[5]`
- (e) `len(xs)`

<details class="dl-answer"><summary>answer</summary>

(a) 10. (b) 30. (c) 50. (d) An `IndexError`: `list index out of range`.
(e) 5.

A list of 5 *elements*{.term} has indexes 0 to 4, so its last non-negative index is
`len(xs) - 1`. There is no index 5, so asking for it is an error.

</details>

## 2. Slices

With `xs = [10, 20, 30, 40, 50]`, what would each *slice*{.term} give? Could we predict the number of
elements as well as their values?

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

(a) `[20, 30]`. (b) `[10, 20]`. (c) `[40, 50]`. (d) the whole list, as a
new list. (e) `[10, 30, 50]`. (f) `[50, 40, 30, 20, 10]`.

A third number in a slice is the *step*. `::2` takes every second element,
and `::-1` walks backwards through the whole list.

</details>

## 3. Past the end

```python exec
id: past-the-end-1
xs = [10, 20, 30, 40, 50]
print(xs[3:100])
```

```predict
What will it print?

- [40, 50]
  - A slice stops at the end of the list, however far its number goes.
- An error
  - There is no index 100, so the slice fails, like `xs[100]` would.
```

<details class="dl-answer"><summary>why</summary>

`[40, 50]`, with no error. Python adjusts slice boundaries that extend beyond the list, whereas
an out-of-range index raises an error. A slice can therefore produce
fewer elements than requested. What would `xs[100:200]` return?

</details>

## 4. MOON from NOON

A string cannot be changed, but a new one can be built from pieces of it.
Could we build `new_word` as `"MOON"` using part of `word`? How could
we check that the original word remains unchanged?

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

## 5. Ten squares

Could we build `squares`, the squares of the integers 1 through 10,
with a *loop*{.term}? What should its length and last element be?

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

## 6. Fibonacci

The Fibonacci sequence starts 1, 1. After that, each term is the sum of
the two before it: 1, 1, 2, 3, 5, 8, 13, and so on. Could we build `fibs`, the first fifteen terms? We already
have two terms. How many more are needed, and how can we locate the
last two after each new term is appended?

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
The `while` loop says what it is waiting for: fifteen terms. Negative
indexes find the last two terms, so no sum with the length is needed.
```

## 7. The golden ratio

Divide each Fibonacci number by the one before it: 1/1, 2/1, 3/2, 5/3, and
so on. What happens to the answers?

```python exec
id: the-golden-ratio-1
fibs = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610]
for index in range(1, len(fibs)):
    print(fibs[index] / fibs[index - 1])
```

<details class="dl-answer"><summary>answer</summary>

They get closer to 1.6180339887…, the *golden ratio*, which is exactly
(1 + √5)/2. The ratios alternate below and above this value, getting closer to it.
The finite list illustrates a limit; establishing it mathematically
requires an argument about the whole sequence. This connects to
[Limits: getting closer without arriving](tutorial:approaching-a-limit).

The loop goes by index because each step needs two elements: this one, and
the one before it.

</details>

## 8. Backwards

Could we build `result`, a new list containing the elements of `xs` in
reverse order, without `reverse()` or `[::-1]`? What should happen with
an empty list?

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
`range` counts down from the last index to 0. Its stop is -1 because a
range stops *before* its stop, so -1 is what lets it reach 0.
```

```solution
title: a shorter way you'll meet later
xs = [10, 20, 30, 40, 50]
result = xs[::-1]
print(result)
---
A slice with a step of -1 walks backwards through the whole list.
```

## 9. The longest word

Could we set `longest` to a longest word in this non-empty list? If two
words have the same maximum length, could our rule keep the first one?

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

## 10. Above the average

How many of these numbers are strictly above their arithmetic mean?
Could we calculate `above` for this non-empty list, then try a list
whose elements are all equal?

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
The average is 18, and two numbers are above it. This approach makes two passes: the first calculates the mean, and the
second compares each number with it. The comparison uses the final
mean, not the running mean as each number is visited.
```

## 11. Most often

Could we set `most` to the most frequent number in this non-empty list,
keeping the first occurrence if several numbers tie? What examples
would distinguish the most frequent value from the largest value?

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

## 12. Once each

Could we build `once`, a new list containing each distinct value in
the order it first appears? What would the result be if every element
were identical? What if we applied the same operation twice?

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
`[3, 7, 9, 1]`. `once` does two jobs: it is the answer, and it is the
record of what the loop has already seen. `number not in once` is `True`
when `number` is not in the list yet.
```

## 13. Next door

<div class="dl-world" data-world="secret-messages">

Doubled letters are a clue when breaking a code. In English, EE, LL, SS and
OO are common. Can you build `doubles`, a list of the *index*{.term} of every
letter that is the same as the one after it? In `"EEE"`, should the
result identify one matching pair or two overlapping pairs?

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
The loop needs each letter and the one after it, so loop by index. The
last letter has nothing after it: where should the range stop?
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

</div>

<div class="dl-world" data-world="pixel-art">

For this exercise, an edge is a transition from a pixel below 128 to
one at or above 128 on its right. Could we build `edges`, a list of the
*index*{.term} of each such pixel? The values 127 and 128 would help us
check the boundary.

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
The loop needs each pixel and the one after it, so loop by index. The last
pixel has nothing after it: where should the range stop?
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

</div>

## 14. From earlier: a condition that is always true

From *Making decisions with if, elif and else*. This is meant to say
whether a letter is a vowel. Why does it say `vowel` for every letter?

```python exec
id: from-earlier-always-true-1
letter = "T"
if letter == "A" or "E" or "I" or "O" or "U":
    print("vowel")
else:
    print("not a vowel")
```

<details class="dl-answer"><summary>answer</summary>

`or` evaluates its operands in order, and `"E"` on its own is not a
comparison. Python treats a non-empty string as truthy, so this
condition always selects the first branch. Each part needs its own comparison:
`letter == "A" or letter == "E" or ...`. Or, for a single character, `letter in "AEIOU"`.

</details>

## 15. From earlier: how many times round

From *Repeating steps with loops*.

```python exec
id: from-earlier-how-many-times-1
count = 0
for number in range(2, 20, 3):
    count = count + 1
print(count)
```

```predict
type: number

What will it print?
```

<details class="dl-answer"><summary>why</summary>

6. The range gives 2, 5, 8, 11, 14 and 17. The next would be 20, and a
range stops before its stop.

</details>

## 16. From earlier: print or return

From *Writing your own functions*.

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

`8`, then `None`. `double` prints 8, and then ends without a `return`, so
it returns `None`, and `result` holds that. With
`return n * 2` in place of the `print`, it would print 8 once.

</details>
