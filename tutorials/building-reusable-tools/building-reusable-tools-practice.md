---
title: "Designing and testing good functions — Practice"
practice_for: building-reusable-tools
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Designing and testing good functions — Practice

These problems explore *docstrings*{.term}, *edge cases*{.term} and
*tests*{.term}. A function's contract describes the behaviour we expect;
tests help us investigate whether its implementation meets that
contract. Where a problem includes a test cell, we can extend it with
our own examples and run them against our function and a solution.

## 1. A docstring for f

What does this function calculate? Could we choose a name and a
docstring that explain its purpose to someone using it?

```python
def f(a, b):
    return (a + b) / 2
```

<details class="dl-answer"><summary>one answer</summary>

```python
def midpoint(a, b):
    """Give back the number halfway between a and b."""
    return (a + b) / 2
```

The name `midpoint` identifies the operation, and the docstring explains
its result. We might also specify that the two inputs are real numbers.

</details>

## 2. What a docstring says

A docstring is for someone about to use the function. What three things
should it tell them?

<details class="dl-answer"><summary>answer</summary>

It should say what the function does, what it expects as input, and what
it returns, including what it does when the input is not what it expects. For example, "Raises ValueError for an empty list" gives the caller
information needed to handle that case. Any side effects, such as
modifying an input list, also belong in the contract.

</details>

## 3. A docstring that is not true

What is wrong with this function's docstring?

```python
def average(numbers):
    """Give back the mean of a list of numbers, or 0 if it is empty."""
    return sum(numbers) / len(numbers)
```

<details class="dl-answer"><summary>answer</summary>

On an empty list it stops with a `ZeroDivisionError`. The docstring
promises something the code does not do. The implementation and the contract disagree. We could implement the
specified behaviour, or revise the contract. Which would make sense
for a program calculating a student's mean mark when no marks have
been entered?

</details>

## 4. The middle value

The *median* is the middle value of a list once it is *sorted*{.term}. With an even
number of values, it is the mean of the two in the middle. Could we implement
`median(numbers)` for a non-empty list of numbers? The test cell is a
place to explore odd and even lengths, repeated values and negative
numbers. Can we also check that the input list is unchanged?

```python exec
id: the-middle-value-1
def median(numbers):
    """Give back the middle value of a non-empty list of numbers."""
    return 0
```

```inputs
guess: yes
median([3, 1, 2])
median([4, 1, 3, 2])
median([7])
```

```python exec
id: the-middle-value-1-tests
tests: the-middle-value-1
assert median([5, 1, 9]) == 5
```

```hint
Sort a copy with `sorted()`. The middle index is `len(ordered) // 2`. When
the length is even, which two indexes are either side of the middle?
```

```solution
def median(numbers):
    """Give back the middle value of a non-empty list of numbers."""
    ordered = sorted(numbers)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2
---
`sorted()`, not `.sort()`, on purpose: asking for the median must not
change the order of the caller's list. `[4, 1, 3, 2]` gives 2.5.
```

## 5. What breaks them

Could we find inputs outside the supported domains of `mean`, `median`
from problem 4, and Python's own `max`? Which errors occur, and which
assumptions about the input differ among the three functions?

<details class="dl-answer"><summary>answer</summary>

An empty list breaks all three: `mean` divides by zero, `median` asks for
an *element*{.term} of an empty list, and `max([])` raises a `ValueError`. `mean`
also breaks on a list holding a string, and `max` does not:
`max(["b", "a"])` is `"b"`. So it is worth being clear which of your
assumptions is "numbers" and which is "not empty".

</details>

## 6. Three ways

A function can meet bad input by returning `None`, by raising an error, or
by returning a default value. When is each one right?

<details class="dl-answer"><summary>answer</summary>

**Raise** when the input violates a contract that the caller expects
to hold. For example, an empty list could be invalid for a function
whose contract requires a non-empty list.

**Return `None`** when "no answer" is a normal result the caller should deal
with, such as a search for something that may not be there.

**Return a default** when it has a defined meaning in the application.
The sum of an empty collection is 0, but its arithmetic mean is
undefined. A default mean of 0 would need to be an explicit application
policy, not a mathematical result.

</details>

## 7. The mean of True and False

```python exec
id: the-mean-of-true-and-false-1
answers = [True, True, False]
print(sum(answers) / len(answers))
```

```predict
type: number
tolerance: 0.01

What will it print?
```

<details class="dl-answer"><summary>why</summary>

The answer is about 0.667. In Python, `True` counts as 1 and `False` as 0,
so the sum is 2. Is that a bug? It depends on what you meant. The mean of a
list of
yes-or-no answers is the fraction that said yes, which is often the
number you wanted.

</details>

## 8. A test that fails a good function

```python exec
id: a-test-that-fails-a-good-function-1
def mean(numbers):
    return sum(numbers) / len(numbers)

assert mean([0.1, 0.2]) == 0.15
print("passed")
```

```predict
What will it do?

- Print passed
  - The mean of 0.1 and 0.2 is 0.15.
- Stop with an AssertionError
  - A float is often not stored exactly.
```

<details class="dl-answer"><summary>why</summary>

It stops with an `AssertionError`, though the function is fine.
`(0.1 + 0.2) / 2` is `0.15000000000000002`: most decimals cannot be
stored exactly. Exact equality can be appropriate for some *floats*{.term}, but here
rounding changes the representation of the result. If the contract
allows an approximation, we can test an appropriate tolerance instead: `assert abs(mean([0.1, 0.2]) - 0.15) < 1e-9`.

</details>

## 9. A test that passes at once

You write a test, and it passes the first time. What should you check?

<details class="dl-answer"><summary>answer</summary>

We could temporarily make a small change to the function, such as
replacing `<` with `>`, and see whether the test detects it. A passing
test does not establish that all possible implementations are correct.
The bug hunt on the tutorial page gives us three alternative
implementations to investigate.

</details>

## 10. A test that checks for an error

How can a test check that `mean([])` raises a `ValueError`, when an error
stops the *program*{.term}?

<details class="dl-answer"><summary>answer</summary>

It can use `try`, which is new here. The `try` part runs the call. The `except`
part runs only if that kind of error is raised. The `else` part runs only
if nothing was raised.

```python
try:
    mean([])
except ValueError:
    print("raised, as the docstring promises")
else:
    print("did not raise: the check is missing")
```

This checks the promised behaviour for an invalid input. In an automated
test we could use an assertion or raise an error in the `else` block,
so that a missing exception registers as a test failure.

</details>

## 11. Reads the same both ways

<div class="dl-world" data-world="secret-messages">

A *palindrome* reads the same forwards and backwards, like NOON. Can you
write `is_palindrome(text)`, which ignores ordinary spaces and differences in letter case, so that
`"Never odd or even"` counts? Could we design examples that distinguish
ignoring case, ignoring spaces and reversing the text?

```python exec
id: reads-the-same-both-ways-1--secret-messages
def is_palindrome(text):
    """Give back True if text reads the same both ways, ignoring spaces and case."""
    return False
```

```inputs
guess: yes
is_palindrome("Never odd or even")
is_palindrome("MEET ME")
is_palindrome("")
```

```python exec
id: reads-the-same-both-ways-1-tests--secret-messages
tests: reads-the-same-both-ways-1--secret-messages
assert is_palindrome("NOON")
```

```hint
First build a copy of the text with no spaces, all in capitals. Then compare
it with itself backwards: a loop can build the backwards copy, or
`[::-1]` can.
```

```solution
def is_palindrome(text):
    """Give back True if text reads the same both ways, ignoring spaces and case."""
    letters = ""
    for character in text.upper():
        if character != " ":
            letters = letters + character
    return letters == letters[::-1]
---
The empty string equals its own reversal, so it counts under this
contract. We could include that case in the tests. What would change
if we also wanted to ignore punctuation?
```

</div>

<div class="dl-world" data-world="pixel-art">

A row of pixels is a list of brightness numbers, from 0 for dark up to 255
for bright. For this exercise, a row is *symmetric* if each pair of reflected
brightness values differs by less than 10. Could we implement
`is_symmetric(picture)` to return `True` when every row meets that
rule? Values that differ by 9 and 10 would give us useful boundary
tests.

```python exec
id: reads-the-same-both-ways-1--pixel-art
def is_symmetric(picture):
    """Give back True if every row of picture looks the same mirrored."""
    return False
```

```inputs
guess: yes
is_symmetric([[0, 255, 4], [255, 0, 255]])
is_symmetric([[0, 200], [5, 5]])
is_symmetric([])
```

```python exec
id: reads-the-same-both-ways-1-tests--pixel-art
tests: reads-the-same-both-ways-1--pixel-art
assert is_symmetric([[100, 0, 105]])
```

```hint
Check the rows one at a time. `row[::-1]` is the row backwards, so pixel
`i` of the row goes with pixel `i` of the backwards row. How far apart are
the two? `abs(a - b)` gives the distance between two numbers. As soon as
one pair is 10 or more apart, the answer is `False`.
```

```solution
def is_symmetric(picture):
    """Give back True if every row of picture looks the same mirrored."""
    for row in picture:
        mirrored = row[::-1]
        for i in range(len(row)):
            if abs(row[i] - mirrored[i]) >= 10:
                return False
    return True
---
An empty picture has no row that breaks the rule, so it gives `True`.
That is how "every" works in mathematics too, and it is still worth a
test, so that nobody changes it by accident. A pair that differs by exactly 10 fails our chosen rule. That is
another case we can record in the tests.
```

</div>

## 12. The longest word

`sentence.split()` separates the text at runs of whitespace. Could we
write `longest_word(sentence)` to find a longest resulting token?
We need a rule for ties and for a sentence that contains no words.
How could our tests express those decisions?

```python exec
id: the-longest-word-1
def longest_word(sentence):
    """Give back the longest word in sentence."""
    return ""
```

```inputs
guess: yes
longest_word("the quick brown fox")
longest_word("a bb cc")
longest_word("")
```

```python exec
id: the-longest-word-1-tests
tests: the-longest-word-1
assert longest_word("hi there") == "there"
```

```solution
def longest_word(sentence):
    """Give back the longest word in sentence.

    The first one wins a tie. An empty sentence gives an empty string.
    """
    best = ""
    for word in sentence.split():
        if len(word) > len(best):
            best = word
    return best
---
"quick", not "brown": both have five letters, and `>` keeps the first.
The docstring now says so, and says what an empty sentence gives.
```

## 13. The most frequent

A *mode* is a value of maximum frequency. Could we implement
`mode(numbers)` for a non-empty list of numbers, returning a single
mode? We can record how the function resolves ties in its docstring
and design a test where that choice matters.

```python exec
id: the-most-frequent-1
def mode(numbers):
    """Give back the most common value in a non-empty list."""
    return 0
```

```inputs
guess: yes
mode([3, 7, 3, 9, 7, 3, 1])
mode([5])
mode([2, 1, 1, 2])
```

```python exec
id: the-most-frequent-1-tests
tests: the-most-frequent-1
assert mode([4, 4, 1]) == 4
```

```solution
def mode(numbers):
    """Give back the most common value in a non-empty list.

    With a tie, the value that appears first in the list wins.
    """
    counts = {}
    for number in numbers:
        counts[number] = counts.get(number, 0) + 1
    best = numbers[0]
    for number, count in counts.items():
        if count > counts[best]:
            best = number
    return best
---
`[2, 1, 1, 2]` gives 2, because 2 comes first. A documented tie rule lets us distinguish intended behaviour from
an implementation detail.
```

## 14. From earlier: sorting a string

From *Sorting a list: bubble, insertion and selection sort*.

```python exec
id: from-earlier-sorting-a-string-1
print(sorted("CAB"))
```

```predict
What will it print?

- ABC
  - `sorted()` puts the letters of a string in order.
- ['A', 'B', 'C']
  - `sorted()` always gives back a list.
- An error
  - Only a list can be sorted.
```

<details class="dl-answer"><summary>why</summary>

The answer is `['A', 'B', 'C']`. `sorted()` takes anything a *loop*{.term} can use,
and always returns a list. `"".join(sorted("CAB"))` makes it a string
again.

</details>

## 15. From earlier: minus one as an index

From *Searching a list: linear and binary search*.

```python exec
id: from-earlier-minus-one-as-an-index-1
def linear_search(items, target):
    for index in range(len(items)):
        if items[index] == target:
            return index
    return -1

names = ["OTTER", "HERON"]
print(names[linear_search(names, "FOX")])
```

```predict
What will it print?

- HERON
  - -1 is a real index: the last element.
- An error
  - FOX is not there, so there is nothing to print.
- -1
  - The search gives -1 for "not there".
```

<details class="dl-answer"><summary>why</summary>

The answer is `HERON`, with no error. The search said "not there" with
−1, and the caller used it as an *index*{.term}, which picks the last element. A
caller must check for −1 before using the answer. A search that raises an exception instead would report the failure
before indexing. Both conventions require the caller to understand
the contract.

</details>

## 16. From earlier: a key that is not there

From *Dictionaries: looking things up by name*.

```python exec
id: from-earlier-a-key-that-is-not-there-1
counts = {"apples": 9}
print(counts.get("pears"))
```

```predict
What will it print?

- 0
  - A missing count is zero.
- None
  - `.get()` with no default gives None.
- An error
  - "pears" is not a key.
```

<details class="dl-answer"><summary>why</summary>

The answer is `None`. For an absent key, `.get()` returns the default instead of raising a
`KeyError`. With no explicit default, it returns `None`. `counts.get("pears", 0)` gives 0.

</details>
