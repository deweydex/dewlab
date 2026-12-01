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

Imagine using a function that someone else has written. We would want
to understand the supported inputs, the meaning of the result and the
assumptions behind the implementation.

These problems explore how we can describe those expectations
and investigate them. The separate test cells allow us to compare
our own implementations with a suggested solution using examples
we have chosen ourselves.

## 1. A docstring for f

Here is a short calculation inside a function. What
does its result represent?

```python
def f(a, b):
    return (a + b) / 2
```

What name and explanation might help someone decide
whether to use it?

<details class="dl-answer"><summary>one answer</summary>

```python
def midpoint(a, b):
    """Give back the number halfway between a and b."""
    return (a + b) / 2
```

The name identifies the operation. The *docstring*{.term}
describes the relationship between the two arguments
and the result. For a function intended to work with
ordinary real numbers, we could also state that
assumption.

</details>

## 2. What a docstring says

Suppose we need to use a function without reading its
implementation. Which information would help us do that?

<details class="dl-answer"><summary>answer</summary>

A useful description can tell us:

- the purpose of the function;
- the kinds of input it accepts;
- what its result means, including exceptional cases.

If the function changes an input list or performs
another side effect, that may also be important to
its caller. Together these expectations form the
function's contract.

</details>

## 3. A docstring that is not true

The following function makes a particular promise about
an empty list. How could we investigate whether the
implementation keeps that promise?

```python
def average(numbers):
    """Give back the mean of a list of numbers, or 0 if it is empty."""
    return sum(numbers) / len(numbers)
```

<details class="dl-answer"><summary>answer</summary>

The call `average([])` raises a `ZeroDivisionError`.
The implementation and its contract disagree.

We could implement the specified default or revise
the description. Which would suit a report of a
student's mean mark when no marks have yet been
recorded?

</details>

## 4. The middle value

We want a function, `median(numbers)`, that returns
the median of a non-empty list of numbers without
changing the list.

For an odd number of observations, the median is the middle value in
*sorted*{.term} order. For an even number of observations, we take the
mean of the two middle values.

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

Can we use the test cell to investigate both kinds
of list? A useful additional test would check the
contents of the argument after the call.

## 5. What breaks them

Consider the mean, the median from problem 4
and Python's built-in `max()`.

Which assumptions do these calculations make
about their inputs? We could try a collection
outside each function's supported domain and
examine the exception it produces.

<details class="dl-answer"><summary>answer</summary>

All three need a non-empty collection. The
unguarded mean from problem 3 divides by zero
for an empty list. The median implementation
tries to retrieve an *element*{.term} from an
empty list, and `max([])` raises a
`ValueError`.

The mean needs values that support its arithmetic
operations. By contrast, `max(["b", "a"])`
returns "b". The maximum operation can also use
ordered non-numeric data.

</details>

## 6. Three ways

A function that cannot calculate its usual result
might return `None`, raise an exception or return
a default value.

Consider a search for a word that may be absent, a
statistic whose input must contain observations,
and the sum of an empty collection. What response
would make sense in each situation?

<details class="dl-answer"><summary>answer</summary>

Returning `None` can represent a normal absence
of a result, such as a word that is not found.

An exception can communicate a violation of the
contract, such as an empty collection supplied
to a function requiring at least one observation.

A default is useful when it has a defined meaning.
For instance, zero is the sum of an empty
collection. A mean of zero for that collection
would instead be a policy chosen by the application.

</details>

## 7. The mean of True and False

Suppose a survey records its answers as Boolean
values. What quantity would the following
calculation describe?

```python exec
id: the-mean-of-true-and-false-1
answers = [True, True, False]
print(sum(answers) / len(answers))
```

```predict
type: number
tolerance: 0.01

What output do you expect?
```

<details class="dl-answer"><summary>why</summary>

The result is approximately 0.667. In Python,
`True` and `False` participate in arithmetic
as 1 and 0 respectively.

The sum therefore counts the affirmative responses,
and dividing by the number of responses gives their
proportion. An empty set of responses would give us
another decision to make about the contract.

</details>

## 8. A test that fails a good function

In decimal arithmetic, the mean of 0.1 and
0.2 is exactly 0.15. What happens when we express
that expectation as a Python assertion?

```python exec
id: a-test-that-fails-a-good-function-1
def mean(numbers):
    return sum(numbers) / len(numbers)

assert mean([0.1, 0.2]) == 0.15
print("passed")
```

```predict
What do you expect when the cell runs?

- Print passed
  - The mean of 0.1 and 0.2 is 0.15.
- Stop with an AssertionError
  - A float is often not stored exactly.
```

<details class="dl-answer"><summary>why</summary>

The assertion fails. With these *floats*{.term},
the computed result is `0.15000000000000002`
because the operands and the arithmetic result
use finite binary approximations.

When our contract permits an approximate result,
we might express that expectation using a
tolerance, such as
`assert abs(mean([0.1, 0.2]) - 0.15) < 1e-9`.

The appropriate comparison depends on the accuracy
the application requires.

</details>

## 9. A test that passes at once

A new test passes on its first run. What have we
learned? How could we investigate whether that
test would detect a particular defect in the
function?

<details class="dl-answer"><summary>answer</summary>

We might compare the test's behaviour on the
intended implementation and on one in which we
deliberately introduce a mistake. The alternative
mean implementations in the tutorial offer
examples to explore.

A test that distinguishes those implementations
provides information about the particular
behaviour it examines. Further tests or reasoning
would be needed to establish other properties.

</details>

## 10. A test that checks for an error

Suppose our contract says that calling `mean([])`
should raise a `ValueError`. We want a test that
recognises that exception as the expected outcome.

<details class="dl-answer"><summary>answer</summary>

Python's `try` and `except` allow us to handle
a particular exception. The optional `else` branch
runs if no exception is raised in the `try` block.

```python
try:
    mean([])
except ValueError:
    print("raised, as the docstring promises")
else:
    print("did not raise: the check is missing")
```

In an automated test, we could make the
`else` branch raise an assertion failure.
That would help ensure that both the result
and the promised exception form part of the
tested contract.

</details>

## 11. Reads the same both ways

<div class="dl-world" data-world="secret-messages">

A *palindrome* is a piece of text that reads the
same forwards and backwards. We want
`is_palindrome(text)` to return a Boolean,
ignoring ordinary spaces and letter case.
For instance, "Never odd or even" should qualify.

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
We can construct a version of the text with no spaces and all letters
in capitals. Would that string equal its reversal? A loop or a slice
with `[::-1]` could help us make the comparison.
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
The empty string equals its own reversal, so the specified contract
classifies the empty string as a palindrome. We could include that case in the tests. What would change
if we also wanted to ignore punctuation?
```

Which examples would distinguish a function
that ignores spaces from one that ignores
case? Our test cell gives us a place to
record both kinds of evidence.

</div>

<div class="dl-world" data-world="pixel-art">

Our picture consists of rows of brightness
values. For this investigation, a row is
symmetric when each pair of corresponding
reflected pixels differs by less than 10.

The function `is_symmetric(picture)` should
return true when every row meets that rule.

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
An empty picture has no row that breaks the rule, so the function
returns `True`. The mathematical statement about every row is true in
that case. A pair differing by exactly 10 fails our chosen rule. Both
examples are useful tests of the contract.
```

Pairs differing by exactly 9 and exactly 10
provide useful tests of our boundary. Could
we also construct a picture with several rows,
only one of which fails the condition?

</div>

## 12. The longest word

We are developing `longest_word(sentence)`
using the tokens produced by `sentence.split()`.

We need to choose what happens when two tokens
share the greatest length and when there are
no tokens. How could we describe our decisions
in the docstring and express them in tests?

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

A different application might remove punctuation
before comparing lengths. How would that change
our definition of the function?

## 13. The most frequent

A *mode* is a value whose frequency is as great
as that of any other value in the collection.

Our function `mode(numbers)` should return
one mode of a non-empty list of numbers.
We can choose a rule for ties and investigate
it through our tests.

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

What if a statistical report needed to show
every mode rather than select one? We might
then change the contract to return a collection
of values.

## 14. From earlier: sorting a string

We have used `sorted()` to arrange lists. What result would the same
function produce for a string?

```python exec
id: from-earlier-sorting-a-string-1
print(sorted("CAB"))
```

```predict
What output do you expect?

- ABC
  - `sorted()` puts the letters of a string in order.
- ['A', 'B', 'C']
  - `sorted()` always gives back a list.
- An error
  - Only a list can be sorted.
```

<details class="dl-answer"><summary>why</summary>

The result is a list: `['A', 'B', 'C']`.
A string is iterable, so Python can sort its
characters. The expression
`"".join(sorted("CAB"))` joins those characters
into a new string.

</details>

## 15. From earlier: minus one as an index

The search function below uses -1 to represent
a missing target. Its caller then uses the
returned number as an *index*{.term}.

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
What output do you expect?

- HERON
  - -1 is a real index: the last element.
- An error
  - FOX is not there, so there is nothing to print.
- -1
  - The search gives -1 for "not there".
```

<details class="dl-answer"><summary>why</summary>

The output is "HERON". The search has returned
-1, which Python interprets as the last index
of the non-empty list.

A caller needs to recognise the absence signal
before trying to retrieve an element. The
search's contract could also use `None` or
raise an exception; the calling code would
then need to handle that convention instead.

</details>

## 16. From earlier: a key that is not there

Our dictionary contains the stock count for apples. We look up the
count of pears without specifying a default.

```python exec
id: from-earlier-a-key-that-is-not-there-1
counts = {"apples": 9}
print(counts.get("pears"))
```

```predict
What output do you expect?

- 0
  - A missing count is zero.
- None
  - `.get()` with no default gives None.
- An error
  - "pears" is not a key.
```

<details class="dl-answer"><summary>why</summary>

The result is `None`. The method `.get()`
returns its default when a key is absent,
using `None` if we have not supplied one.

If an absent entry means that we have no pears in stock, zero is a
meaningful default. If the stock count is unknown, `None` may better
represent that situation.

</details>
