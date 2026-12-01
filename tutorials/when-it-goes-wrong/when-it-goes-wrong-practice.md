---
title: "Finding bugs in bigger programs — Practice"
practice_for: when-it-goes-wrong
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Finding bugs in bigger programs — Practice

An exception may reveal a problem whose cause lies much earlier in
the program's execution.

These examples offer a way to investigate that distinction.
We can trace values through a program, test individual functions
and compare actual results with the behaviour we intended.

## 1. Which error

Consider the positions of the letters in the following word.
What will happen when the program tries to retrieve position 5?

```python exec
id: which-error-1
word = "OTTER"
print(word[5])
```

```predict
What do you expect when the cell runs?

- Print R
  - The fifth letter of OTTER is R.
- Stop with an IndexError
  - Five letters have positions 0 to 4.
- Print nothing
  - There is nothing at position 5.
```

<details class="dl-answer"><summary>why</summary>

Python raises an `IndexError`: the five letters have
non-negative indexes from 0 through 4.

We could use the length of the string to calculate its
last index. What assumption would that calculation
make about the string?

</details>

## 2. A count that starts from nothing

Our dictionary begins without any entries. We want
to record the first occurrence of a fig.

```python exec
id: a-count-that-starts-from-nothing-1
counts = {}
counts["fig"] = counts["fig"] + 1
print(counts)
```

```predict
What do you expect when the cell runs?

- Print {'fig': 1}
  - A new count starts at 0, and 0 + 1 is 1.
- Stop with a KeyError
  - Python reads `counts["fig"]` before there is one.
```

<details class="dl-answer"><summary>why</summary>

The calculation on the right-hand side tries to
retrieve a *key*{.term} that does not exist.
Python raises a `KeyError` before making the
assignment.

If an absent entry represents a count of zero,
`counts.get("fig", 0) + 1` expresses that rule.

</details>

## 3. A name that was a function

The following program intends to construct a list
of the letters in "AB". We can trace what the name
`list` refers to at each stage.

```python exec
id: a-name-that-was-a-function-1
list = [1, 2]
letters = list("AB")
print(letters)
```

<details class="dl-answer"><summary>answer</summary>

The first assignment associates the name `list`
with a list object. The next line attempts to call
that object, raising a `TypeError`.

The name of the original collection could instead
be `numbers`. That would leave the built-in
`list()` available.

If we already made the original assignment in
an interactive session, restarting Python or
removing the shadowing name with `del list`
at the top level can restore access to the
built-in function.

</details>

## 4. Two things to find

Imagine calculating the individual prices of
items in a basket. One function retrieves a
price, and another uses it for each item.

What would we expect from each of the calls in
this example?

```python exec
id: two-things-to-find-1
def price_of(item, prices):
    return prices[item]


def basket_prices(basket, prices):
    found = []
    for item in basket:
        found.append(price_of(item, prices))
    return found


prices = {"fig": 2, "plum": 3}
print(basket_prices(["fig", "plum", "fig"], prices))
print(basket_prices(["fig", "pear"], prices))
```

<details class="dl-answer"><summary>answer</summary>

The first call displays `[2, 3, 2]`. The second
raises a `KeyError` when `price_of` evaluates
`prices[item]` for "pear".

We can trace the pear back through the calls to
the second basket. What ought a checkout program
do when one of the prices is unavailable? Its
purpose will help us choose how to handle the
missing entry.

</details>

## 5. The whole chain

Why might a *traceback*{.term} contain several
function calls when only one operation raised
the exception?

<details class="dl-answer"><summary>answer</summary>

The failing operation may belong to a function
called by another function, which was itself
called from elsewhere.

The traceback records that active chain, giving us places to investigate
how a value reached the operation. Earlier calls that had already
finished are absent from this record.

</details>

## 6. The same name twice

Our next program should display each group's
number alongside its total after four rounds.
The two loops both use the same name.

```python exec
id: the-same-name-twice-1
for i in range(3):
    total = 0
    for i in range(4):
        total = total + 1
    print(i, total)
```

```predict
What will the first line print?

- 0 4
  - The outer loop is on its first group, group 0.
- 3 4
  - The inner loop used `i` too, and left it at 3.
```

<details class="dl-answer"><summary>why</summary>

The program displays `3 4` three times.
The inner loop successively associates `i` with the values 0 through 3,
leaving the name bound to 3. The final statement
of each outer iteration therefore displays
the last round number rather than the group number.

We could choose separate names that describe
the two roles. How would the output then change?

</details>

## 7. Counting in the wrong thing

<div class="dl-world" data-world="secret-messages">

The function `count_e(word)` is intended to
return the number of uppercase E characters
in a word.

We have an implementation and a few test cases.
Which inputs reveal a difference between the
result we intend and the one we observe?

```python exec
id: counting-in-the-wrong-thing-1--secret-messages
def count_e(word):
    """Give back how many times E appears in word."""
    count = 0
    for letter in range(len(word)):
        if letter == "E":
            count = count + 1
    return count
```

```inputs
guess: yes
count_e("TREE")
count_e("SKY")
count_e("")
```

```python exec
id: counting-in-the-wrong-thing-1-tests--secret-messages
tests: counting-in-the-wrong-thing-1--secret-messages
assert count_e("EYE") == 2
```

```hint
after: 3 runs
Add `print(letter)` inside the loop. What is `letter`, each time round?
```

```solution
def count_e(word):
    """Give back how many times E appears in word."""
    count = 0
    for letter in word:
        if letter == "E":
            count = count + 1
    return count
---
`range(len(word))` gives the positions, 0, 1, 2 and 3, so `letter` was a
number, never equal to `"E"`. A word with no E gives 0 either way, which
is why a test on `"SKY"` passes the bug.
```

Could we construct a smaller input that exposes the same bug? That
example might become another test to keep alongside our repair.

</div>

<div class="dl-world" data-world="pixel-art">

The function `column(picture, c)` should return
the values in column `c` from top to bottom,
for a rectangular picture and a valid column
index.

The implementation does not always return
the intended values. The test cell offers a
place to investigate which examples reveal
the problem.

```python exec
id: counting-in-the-wrong-thing-1--pixel-art
def column(picture, c):
    """Give back column c of picture, from the top row down."""
    values = []
    for row in range(len(picture)):
        values.append(picture[c][row])
    return values
```

```inputs
guess: yes
column([[1, 2], [3, 4]], 0)
column([[1, 2, 3], [4, 5, 6]], 0)
column([[1, 2, 3], [4, 5, 6]], 2)
```

```python exec
id: counting-in-the-wrong-thing-1-tests--pixel-art
tests: counting-in-the-wrong-thing-1--pixel-art
assert column([[7], [8]], 0) == [7, 8]
```

```hint
after: 3 runs
A picture is `picture[row][column]`: the row first. Which index is the
row here, and which the column?
```

```solution
def column(picture, c):
    """Give back column c of picture, from the top row down."""
    values = []
    for row in range(len(picture)):
        values.append(picture[row][c])
    return values
---
The swapped indexes caused the function to return values from row `c`
rather than column `c`. On a 2 × 2 picture, the result can still contain
two numbers without raising an exception. On a picture wider than tall,
a column index beyond the last row index raises an `IndexError`. A rectangular grid
with distinct values lets us investigate both incorrect results and
invalid indexing.
```

What does a rectangular picture tell us that a
square picture might conceal? Could we choose
a grid on which each pixel has a distinct value?

</div>

## 8. Where it stops being right

We want a function that counts the tokens of
a sentence that contain more than four
characters. The tokens are separated by
whitespace.

The example sentence contains two such words.
Our program returns a different result.
How could we inspect the values being examined
during the *loop*{.term}?

```python exec
id: where-it-stops-being-right-1
def long_words(sentence):
    count = 0
    for word in sentence:
        if len(word) > 4:
            count = count + 1
    return count

print(long_words("we walked to the harbour"))
```

<details class="dl-answer"><summary>answer</summary>

A labelled diagnostic such as
`print("word:", word)` reveals individual
characters: "w", "e", a space, and so on.

Each value has length 1. Iterating over
`sentence.split()` instead would let us
examine the tokens. In the example, "walked"
and "harbour" meet the length condition.

We could keep a test containing several spaces
between words to investigate the repaired
implementation.

</details>

## 9. Test the pieces

The following program converts Celsius values
into Fahrenheit. We want to establish which
part of its calculation produces an unexpected
result.

```python exec
id: test-the-pieces-1
def to_fahrenheit(celsius):
    return celsius * 5 / 9 + 32


def convert_all(temperatures):
    results = []
    for celsius in temperatures:
        results.append(to_fahrenheit(celsius))
    return results


print(convert_all([0, 100]))
```

<details class="dl-answer"><summary>answer</summary>

We can investigate `to_fahrenheit(100)`
independently of the list-processing function.
The result is approximately 87.6, although
100°C corresponds to 212°F.

The multiplier should be 9/5 rather than
5/9. A test using zero alone would not have
detected that difference, since both versions
produce 32 for zero.

We could compare the repaired function with
another known conversion, then rerun the test
of the complete list-processing operation.

</details>

## 10. Explain it to a duck

Some programmers explain a difficult piece of
code to a rubber duck. What might that add to
an investigation they have already been working
on by themselves?

<details class="dl-answer"><summary>answer</summary>

Describing the individual operations can
make our assumptions explicit. We might,
for example, discover that we described a loop
as visiting words even though the expression
it iterates over is a string.

A partner, a written trace or an explanation
to an inanimate object can all give us a
different way of examining the program.

</details>

## 11. From earlier: raise on purpose

A function's contract can include an exception
for an unsupported input. Consider the rule
in this version of `half()`.

```python exec
id: from-earlier-raise-on-purpose-1
def half(n):
    if n % 2 == 1:
        raise ValueError("half() needs an even number")
    return n // 2

print(half(8))
print(half(7))
```

```predict
What will the last line do?

- Print 3
  - 7 // 2 is 3.
- Stop with a ValueError
  - 7 is odd, so the function raises before it divides.
```

<details class="dl-answer"><summary>why</summary>

The first call displays 4. For the second call, the function raises the
specified `ValueError` before performing the division.

We could test that exception as part of
the function's intended behaviour.

</details>

## 12. From earlier: nearly in order

Imagine a list that is already *sorted*{.term}
except that the final *element*{.term} belongs
somewhere earlier.

How much work would our three sorting
algorithms do? Does the answer depend on the
position where that final element belongs?

<details class="dl-answer"><summary>answer</summary>

Our *insertion sort*{.term} performs one element
comparison for each earlier insertion, then
moves the final value into its position in
the sorted prefix. The number of shifts depends
on where it belongs.

*Selection sort*{.term} still examines the
remaining unsorted portion on each pass.
Our fixed-pass *bubble sort*{.term} also makes
its usual number of comparisons.

The amount of movement and the number of
comparisons offer separate measures of cost.

</details>

## 13. From earlier: a number and a letter

The following loop receives both a position
and a character on each iteration. We would
like to display them together.

```python exec
id: from-earlier-a-number-and-a-letter-1
for index, letter in enumerate("AB"):
    print(index + letter)
```

```predict
What do you expect when the cell runs?

- Print 0A, then 1B
  - `+` joins the index and the letter.
- Stop with a TypeError
  - The index is a number, and the letter a string.
```

<details class="dl-answer"><summary>why</summary>

The addition raises a `TypeError`, since
the position is an integer and the character
is a string.

The expression `str(index) + letter`
would join their textual representations.
Passing both as arguments to `print()`
would display them with a space between.

Which representation would suit a report
that somebody else needs to read?

</details>
