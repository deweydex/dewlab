---
title: "Designing and testing good functions"
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  what-makes-a-good-function:
    covers: [PDP-LO8, PDP-LO11]
  testing-as-a-habit:
    covers: [PDP-LO10]
  functions-calling-functions:
    covers: [PDP-LO8]
  handling-edge-cases:
    covers: [PDP-LO7]
  variable-scope-revisited:
    covers: [PDP-LO8]
---

# Designing and testing good functions

Suppose we are writing a program to summarise the measurements
recorded by a weather station each day. We have a function that
calculates the arithmetic mean. What would happen on a day when
the station recorded no measurements?

```python exec
id: a-mean-that-works-1
def mean(numbers):
    return sum(numbers) / len(numbers)

print(mean([10, 20, 30]))
print(mean([]))
```

```predict
What will the last line do?

- Print 0
  - There are no numbers, so the average is nothing.
- Print None
  - A function gives back None when it has no answer.
- Stop with an error
  - An empty list has length 0, so the calculation divides by zero.
```

The first result is 20.0. The second call raises a
`ZeroDivisionError`: the arithmetic mean of an empty collection
is undefined. What would we want the rest of the weather program
to know about that day?

The empty-list example raises a question about function design as well
as arithmetic. We will explore ways to describe a function's intended
behaviour, investigate that behaviour through tests and combine functions
to build larger calculations.

## What makes a good function?

Imagine that a classmate has written a function for calculating a mean,
and our own program needs that calculation. The description at the
beginning of the next function helps us understand its requirements.

```python exec
id: what-makes-a-good-function-1
def mean(numbers):
    """Give back the arithmetic mean of a list of numbers.

    numbers: a list of numbers, which must not be empty.
    Gives back: the mean, as a float.
    """
    total = 0
    for value in numbers:
        total = total + value
    return total / len(numbers)

print(mean([10, 20, 30]))
print(mean([1, 2, 3, 4, 5]))
```

The string in triple quotes is a *docstring*. In this example, the
docstring explains the calculation, the supported arguments and the
meaning of the return value. Together these describe its
*contract*.

A single sentence may describe a simple operation. For a more involved
function, the docstring might also explain possible changes to the input,
behaviour outside the supported range and the rule for choosing between
several possible results.

We can make some of those decisions before writing the body
of the function. For example, a contract for this mean says
that the list must contain at least one number.

## Testing as a habit

How would we establish that our function calculates the result
described in its docstring? A *test* compares its actual behaviour
with something we expect.

Python gives us the statement `assert`. If the expression
after it is true, execution continues. If the expression is
false, Python raises an `AssertionError`, which stops the
*program*{.term} unless the exception is handled.

The three tests below examine different inputs. What kinds of
behaviour does each one help us investigate?

```python exec
id: testing-as-a-habit-1
assert mean([10, 20, 30]) == 20
assert mean([42]) == 42
assert mean([-10, 10]) == 0
print("All three tests passed.")
```

A list of one number checks whether that number can be returned
as the mean. The last case checks a collection whose positive
and negative values cancel. The first is a more general example.

We can change one of the expected results and see what an
assertion failure looks like. The failure tells us that the
result and expectation disagree; we still need to decide
whether the function, the test or our interpretation of the
contract is responsible.

### Which one is right?

Here are four different implementations of the mean. Imagine
that we are reviewing them and want to discover which calculations
they actually perform.

The function `try_all(numbers, expected)` runs the same test
against all four. Before adding any new tests, we might predict
the result for each version, tracing how it accumulates the
numbers and calculates the final value.

```python exec
id: testing-as-a-habit-2
def mean_a(numbers):
    total = 0
    for value in numbers:
        total = total + value
    return total / len(numbers)

def mean_b(numbers):
    total = 0
    for value in numbers[1:]:
        total = total + value
    return total / len(numbers)

def mean_c(numbers):
    total = 0
    for value in numbers:
        total = total + value
    return total // len(numbers)

def mean_d(numbers):
    total = 0
    for value in numbers:
        total = value
    return total / len(numbers)

def try_all(numbers, expected):
    versions = {"a": mean_a, "b": mean_b, "c": mean_c, "d": mean_d}
    for name, version in versions.items():
        answer = version(numbers)
        if answer == expected:
            print(name, "agrees")
        else:
            print(name, "gives", answer)

try_all([10, 20, 30], 20)
```

Can we design a case that distinguishes version c from version a?
What about one that distinguishes all four? Our aim is to find
a small collection of tests that exposes the differences between
these particular implementations.

<details class="dl-answer"><summary>comparing the implementations</summary>

For the supplied input, versions a and c both give 20.
Version b leaves out the first value, while version d replaces
the accumulator on every iteration.

With the list `[1, 2]`, the mean is 1.5. All three alternative
implementations return 1, each for a different reason. That
single test distinguishes version a from the other three,
although it does not distinguish the three incorrect versions
from one another.

We have evidence that a implements the desired operation on
these inputs. For greater confidence, we can also reason about
the loop: does the accumulator include every element exactly
once?

</details>

## Functions calling functions

We can use the mean on its own or as part of another calculation. The *standard deviation* describes the
spread of a collection of numbers around its mean.

For the population standard deviation, we treat the supplied
collection as the whole group we want to describe. The calculation has four stages:

1. Find the mean of the values.
2. Find the squared difference between each value and the mean.
3. Calculate the mean of the squared differences.
4. Take its square root.

We already have a function for the first stage. Where else
can we use it?

```python exec
id: functions-calling-functions-1
def std_dev(numbers):
    """Give back the standard deviation of a non-empty list of numbers."""
    average = mean(numbers)
    squares = []
    for value in numbers:
        squares.append((value - average) ** 2)
    return mean(squares) ** 0.5

print(std_dev([10, 20, 30]))
```

The function calls `mean()` first on the original list, then
on the list of squared differences. We can investigate each
of these calculations separately and see how their results
combine.

Even without working out the precise standard deviation of a long list,
we can identify properties that the result should satisfy.
Identical numbers have zero spread. Adding 100 to every
number changes the mean but leaves the spread unchanged.
These properties offer ways to test a calculation for which
we may not have an independently worked-out numeric answer.

Floating-point results can differ slightly through rounding.
When that is relevant, we can compare the difference against
a suitable tolerance.

### Your turn

Another measure of spread is the statistical *range*: the
difference between the largest and smallest values. This
is distinct from Python's `range()` function, which produces
a sequence of integers.

The function `data_range(numbers)` should calculate this
measure for a non-empty list. The first cell provides space to develop the function and explore the
supplied examples. The second is for tests of our own design.

```python exec
id: your-turn-1
def data_range(numbers):
    """Give back the difference between the largest and smallest values."""
    return 0
```

```inputs
guess: yes
data_range([3, 9, 4])
data_range([-5, 5])
data_range([7])
```

```python exec
id: your-turn-1-tests
tests: your-turn-1
assert data_range([1, 5, 3]) == 4
```

```hint
`max(numbers)` is the largest value, and `min(numbers)` the smallest.
What is one taken from the other?
```

```solution
def data_range(numbers):
    """Give back the difference between the largest and smallest values."""
    return max(numbers) - min(numbers)
---
Your tests run against your function and against this one. A test that
fails on this one too is a question about the test: was the expected
answer right? With one value, the range is 0. With no values, `max()`
stops with a `ValueError`, which the next section is about.
```

What property would we expect if we added a constant to all
the numbers? Could our tests check that property as well as
the results for particular lists?

## Handling edge cases

A collection containing no elements is one example of an
*edge case*: a situation at the boundary of the inputs or
behaviour we expect.

Our weather station can have a day with no measurements.
Suppose the function handles that case by displaying a
message. What happens when another part of the program
tries to use the result?

```python exec
id: handling-edge-cases-1
def mean(numbers):
    if len(numbers) == 0:
        print("Cannot take the mean of nothing")
    else:
        return sum(numbers) / len(numbers)

result = mean([])
print(result + 1)
```

```predict
What happens?

- It prints the message, and stops.
  - The message tells the person what went wrong.
- It prints the message, then stops with an error.
  - The function returns `None`, which becomes an operand of the next calculation.
- It prints the message, then 1.
  - With nothing to add, the mean counts as 0.
```

The message appears, but then the addition raises a
`TypeError`. When the empty-input branch finishes without
a return value, the call evaluates to `None`, as we saw in
[Writing your own functions](tutorial:writing-your-own-functions).
The person watching saw the explanation, but the code that
called the function did not receive a number.

Here are two contracts that communicate the absence of a
mean explicitly.

```python exec
id: handling-edge-cases-2
def mean_or_none(numbers):
    """Give back the mean, or None for an empty list."""
    if len(numbers) == 0:
        return None
    return sum(numbers) / len(numbers)

def mean(numbers):
    """Give back the mean of a list of numbers, which must not be empty."""
    if len(numbers) == 0:
        raise ValueError("mean() needs at least one number")
    return sum(numbers) / len(numbers)

print(mean_or_none([]))
print(mean([]))
```

The first returns `None`. A caller can recognise that
result with `if result is None`. The second raises a `ValueError` upon detecting an input outside the
supported domain.

Consider two different programs. One summarises a weather
station's measurements, where a day with no observations
is a possibility. Another calculates a statistic from a
dataset that must have at least one observation. Which
contract would you choose for each program, and why?

### Your turn

<div class="dl-world" data-world="secret-messages">

In [Dictionaries: looking things up by name](tutorial:looking-things-up-by-name),
we wrote code to find a letter of maximum frequency. That
operation could become a reusable part of a cipher analysis
program.

We will develop `most_common(text)` to return an uppercase
character of maximum frequency, using Python's `.isupper()`
to identify those characters. If there are none, the function
raises a `ValueError`.

The examples and test cell give us a place to investigate its
contract. We might want to know what happens when several
letters have the same maximum frequency.

```python exec
id: your-turn-2--secret-messages
def most_common(text):
    """Give back the most common capital letter in text.

    Raises ValueError if text has no capital letters.
    """
    return ""
```

```inputs
guess: yes
most_common("BANANA")
most_common("MEET ME")
most_common("no capitals")
```

```python exec
id: your-turn-2-tests--secret-messages
tests: your-turn-2--secret-messages
assert most_common("AAB") == "A"
```

```hint
Count the capitals into a dictionary, as
[Dictionaries: looking things up by name](tutorial:looking-things-up-by-name)
did. If the dictionary is still empty after the loop, there were none:
raise. If not, keep the letter with the biggest count.
```

```solution
def most_common(text):
    """Give back the most common capital letter in text.

    Raises ValueError if text has no capital letters.
    """
    counts = {}
    for character in text:
        if character.isupper():
            counts[character] = counts.get(character, 0) + 1
    if len(counts) == 0:
        raise ValueError("most_common() needs at least one capital letter")
    best = ""
    for letter, count in counts.items():
        if count > counts.get(best, 0):
            best = letter
    return best
---
The docstring describes the exception for an input with no uppercase
letters. What does `most_common("ABAB")` return when two letters tie?
A tie-breaking rule could become another part of the function's contract.
```

</div>

<div class="dl-world" data-world="pixel-art">

A picture editor might use the most frequently occurring
brightness to describe a row of pixels. We can turn our
dictionary-based counting operation into a function.

The contract of `most_common_brightness(row)` is to return
a brightness of maximum frequency, or raise a `ValueError`
if the row is empty. A row containing 0 is particularly
interesting: zero is a valid brightness, not a missing value.

The test cell is a place to explore that distinction, as
well as the behaviour when two brightnesses tie.

```python exec
id: your-turn-2--pixel-art
def most_common_brightness(row):
    """Give back the brightness that appears most often in row.

    Raises ValueError if row has no pixels.
    """
    return 0
```

```inputs
guess: yes
most_common_brightness([0, 255, 255, 40])
most_common_brightness([90])
most_common_brightness([])
```

```python exec
id: your-turn-2-tests--pixel-art
tests: your-turn-2--pixel-art
assert most_common_brightness([5, 9, 9]) == 9
```

```hint
Count the brightness values into a dictionary, as
[Dictionaries: looking things up by name](tutorial:looking-things-up-by-name)
did. If the dictionary is still empty after the loop, there were none:
raise. If not, keep the value with the biggest count.
```

```solution
def most_common_brightness(row):
    """Give back the brightness that appears most often in row.

    Raises ValueError if row has no pixels.
    """
    counts = {}
    for brightness in row:
        counts[brightness] = counts.get(brightness, 0) + 1
    if len(counts) == 0:
        raise ValueError("most_common_brightness() needs at least one pixel")
    best = None
    for brightness, count in counts.items():
        if count > counts.get(best, 0):
            best = brightness
    return best
---
The docstring describes the exception for an empty row. What does
`most_common_brightness([10, 20, 10, 20])` return when two values tie?
A tie-breaking rule could become another part of the function's contract.
```

</div>

## Variable scope revisited

Combining several functions gives us a reason to revisit *scope*{.term}. Imagine two functions both using a
*variable*{.term} named `line`. Does each one need to know
about the other's choice of name?

The following function creates a title and an underline.
Its caller receives the combined string.

```python exec
id: variable-scope-revisited-1
def underlined(title):
    line = "=" * len(title)
    return title + "\n" + line

print(underlined("Monthly report"))

# What happens if this line runs? Delete the # at its start to find out.
# print(line)
```

In a fresh session, uncommenting the final statement raises
a `NameError`: `line` is a local name in the function call.
Other functions can have local names of their own.

We can design a function to communicate through its
*parameters*{.term} and return value. Some functions also read
global names or modify objects shared with their caller.
As we saw with lists, those dependencies can matter when
combining and testing code. Knowing about them helps us
understand a function's behaviour in a larger program.

## Looking back

What would give you confidence in a function you did not
write? We have explored several sources of evidence: a
contract that describes its purpose, examples that distinguish
possible implementations, properties that should hold for
whole groups of inputs, and a trace of the algorithm itself.

Our challenge brings these ideas together with
[Sorting a list](tutorial:putting-things-in-order). The code
below compares the result of *bubble sort*{.term} with Python's
`sorted()` for 100 randomly generated lists. Since bubble
sort changes its argument, the test supplies a copy.

```python challenge
import random

def bubble_sort(items):
    for pass_number in range(len(items) - 1):
        for i in range(len(items) - 1 - pass_number):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
    return items

for trial in range(100):
    items = [random.randint(0, 9) for _ in range(random.randint(0, 8))]
    assert bubble_sort(items[:]) == sorted(items), items
print("100 random lists, all sorted the same way as sorted().")
```

We could substitute a different implementation or deliberately
introduce a small bug. Would the same tests detect it? A fixed
random seed would let us repeat an experiment, and changing
the kinds of lists generated could explore a wider range
of behaviour. If an assertion fails, we might try to find
the smallest list that reproduces the failure.

The next page, [Finding bugs in bigger programs](tutorial:when-it-goes-wrong),
develops this idea of using evidence to investigate a problem
across several functions.

## Where to read more

Schafer, C. (2017). *Python Tutorial: Unit Testing Your Code with the
unittest Module*. <https://www.youtube.com/watch?v=6tNS--WetLI>.
An introduction to Python's tools for organising and running
groups of tests.

Python Software Foundation. *The Python Tutorial*, section 4.9, "More on
Defining Functions".
<https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions>.
A reference for docstrings, default arguments and other aspects
of function definitions.
