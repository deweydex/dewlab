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

The function below calculates the arithmetic mean of a list of numbers.
The two calls use different kinds of input. What does the expression
`sum(numbers) / len(numbers)` evaluate to in each case?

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
  - An empty list has length 0, and it divides by 0.
```

The first call displays `20.0`; the second raises a `ZeroDivisionError`.
The arithmetic mean of an empty collection is undefined. Rather than
inventing an answer, we can decide what our function promises to its
caller and how it communicates a problem with the input.

We'll use that idea to design functions, test their behaviour and build
larger tools from smaller ones.

## What makes a good function?

A function with a clear responsibility gives other parts of a program
something they can rely on. What would somebody need to know about
`mean()` in order to call it without reading the whole implementation?
Consider the information in the text beneath `def` in this next cell.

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

The string in triple quotes at the beginning of the function is its
*docstring*. It communicates the function's purpose and its *contract*:
which inputs it accepts and what behaviour callers can expect. Here the
input must be a non-empty list of numbers, and the result is their mean.

A docstring can be just one sentence when the contract is simple. More
complicated functions might need examples or a description of errors.
A contract describes intended behaviour; tests help us check whether
the implementation actually provides it.

## Testing as a habit

A *test* can compare the actual result of a function call with a result
we have worked out independently. Python's `assert` statement checks
an expression that should be true. If the check fails, it raises an
`AssertionError`, stopping the *program*{.term} unless the error is
handled.

The three tests below exercise different inputs. What behaviour would
the second and third tests check that the first alone would not?

```python exec
id: testing-as-a-habit-1
assert mean([10, 20, 30]) == 20
assert mean([42]) == 42
assert mean([-10, 10]) == 0
print("All three tests passed.")
```

We can explore the mechanics of testing by changing an expected value
in the cell. What does the resulting error tell us? An assertion failure
indicates a disagreement between actual and expected behaviour. The
mistake may be in the function, the test, or our understanding of the
contract. Assertions are useful for tests; for validating user inputs
we'll see how to raise errors explicitly.

### Which one is right?

Four implementations of `mean()` appear in the cell below. They differ
in just a few lines. Could we design inputs that distinguish the four
versions? A test is especially useful here if an incorrect version
would produce a different result from the expected one.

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

Each call to `try_all(numbers, expected)` tests all four implementations
against a result we supply. Could we add a call whose expected answer
is a fraction, or one where the first element is especially important?
What is the smallest set of inputs that leaves only one version agreeing
with every expected result? Could a single test distinguish all four?

<details class="dl-answer"><summary>one way it goes</summary>

`[10, 20, 30]` catches b, which leaves out the first number, and d, which
keeps only the last. It does not catch c: the mean is an integer, so
`//` and `/` produce numerically equal results. The list `[1, 2]` has
a mean of 1.5 and distinguishes a from all three alternatives in one
call. Which outputs do b, c and d each produce for this input?

Passing these tests is evidence for version a, rather than a proof that
it works for every possible input. Testing different properties and
boundary cases gives us more evidence. We can also reason about the
algorithm: does the accumulator include every element exactly once?

</details>

## Functions calling functions

Small, tested functions can be combined into larger ones. The *standard
deviation* measures how spread out numbers are around their mean. Here
we calculate the population standard deviation, treating the supplied
list as the whole collection we want to describe:

1. Find the mean.
2. For each value, take its difference from the mean, and square it.
3. Find the mean of those squares.
4. Take the square root.

How many times does this function call `mean()`?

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

The function calls `mean()` twice: once on the original numbers and
once on the squared differences. We can test the averaging operation
separately, and then test how `std_dev()` uses its results. This is one
advantage of modular design.

What standard deviation should a list of identical numbers have? What
would happen if we added 100 to every value of a list? These are useful
ways to test a calculation whose exact answer may be difficult to
work out by hand. For non-integer results, comparing with a small
tolerance can account for floating-point rounding.

### Your turn

In statistics, the *range* is the difference between the largest and
smallest values. It is another measure of spread, distinct from Python's
`range()` function. Could we implement `data_range(numbers)` using
`max()` and `min()` for a non-empty list?

The first cell is for the function and its docstring; the second is for
tests of your own design. Lists with repeated values, negative numbers
and a single element could reveal different kinds of mistakes.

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

## Handling edge cases

An empty list is an *edge case*: it is at the boundary of the inputs we
have considered. Some operations have a meaningful result on an empty
list, while others, such as the mean, do not. In the next cell, the
function's response to an empty list is to display a message. What
value will the caller actually receive?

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
  - The function still gives back something, and it is None.
- It prints the message, then 1.
  - With nothing to add, the mean counts as 0.
```

The message appears, followed by a `TypeError` when the caller tries
to calculate `result + 1`. The empty-input branch reaches the end of
the function without a `return`, so the call evaluates to `None`, as
in [Writing your own functions](tutorial:writing-your-own-functions).
Displaying a message has not given the caller a usable numeric result.

The next cell compares two explicit ways of communicating that the
mean is undefined.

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

`return None` supplies a value that the caller can check with
`if result is None`. `raise` interrupts the function with an exception
describing the problem. A caller can handle that exception, or allow
Python to report it.

Which contract would suit a program summarising daily measurements,
where some days contain no observations? What if every day were
required to have a measurement? The choice depends on what an empty
input means to the rest of the program.

### Your turn

<div class="dl-world" data-world="secret-messages">

Could we turn the frequency analysis from the dictionaries tutorial into
`most_common(text)`? Its contract is to return a capital letter with
the highest frequency (as identified by `.isupper()`), or raise a
`ValueError` if there are no capital letters. The test cell is a place
to investigate ordinary inputs and decide what should happen when
several letters share the highest frequency.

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
The docstring says what happens at the edge, so a caller knows to expect
it. What does it give for `"ABAB"`, where two letters tie? Is that written
down anywhere? It could be.
```

</div>

<div class="dl-world" data-world="pixel-art">

Could we use our frequency-counting tools to summarise a row of pixels?
`most_common_brightness(row)` should return a brightness with the
highest frequency, or raise a `ValueError` for an empty row. We have
separate cells for implementation and tests. A row containing 0 is
particularly useful: zero is a valid brightness, not an absence of data.
What should our contract say about ties?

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
The docstring says what happens at the edge, so a caller knows to expect
it. What does it give for `[10, 20, 10, 20]`, where two values tie? Is that
written down anywhere? It could be.
```

</div>

## Variable scope revisited

As we combine functions, it helps to revisit *scope*{.term} from
[Writing your own functions](tutorial:writing-your-own-functions).
The local *variables*{.term} in the next example belong to each call of
`underlined`. Which names can the code outside the function refer to?

```python exec
id: variable-scope-revisited-1
def underlined(title):
    line = "=" * len(title)
    return title + "\n" + line

print(underlined("Monthly report"))

# What happens if this line runs? Delete the # at its start to find out.
# print(line)
```

Uncommenting the last line raises a `NameError` in this example because
`line` is local to `underlined`. Different functions can have local
names such as `total` without those names interfering with one another.

We can design a function to communicate through its *parameters*{.term}
and return value. Python also permits functions to read global names or
modify shared mutable objects, as we saw when discussing aliasing. Making
these dependencies explicit helps us test functions independently.

## Looking back

A passing test provides evidence about the behaviour we checked. A
failing test gives us a concrete disagreement to investigate. What
combination of a clear contract, tests and explanation of the algorithm
would give you confidence in a function you did not write?

A challenge: could we compare our *bubble sort*{.term} from
[Sorting a list](tutorial:putting-things-in-order) with Python's `sorted()`
on a hundred randomly generated lists? The cell below starts with a
working version. We can substitute another implementation, deliberately
introduce a mistake, or change the kinds of lists generated.

If a test fails, can we find a smaller input that reproduces the failure?
A fixed random seed would also let us repeat the same experiment. Why
does the test pass a copy of the input to `bubble_sort()`?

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

The next page, [Finding bugs in bigger programs](tutorial:when-it-goes-wrong),
uses these habits when something does go wrong in a program of several
functions.

## Where to read more

These resources offer further ways to document and test functions.

Schafer, C. (2017). *Python Tutorial: Unit Testing Your Code with the
unittest Module*. <https://www.youtube.com/watch?v=6tNS--WetLI>. This page
tests with `assert`. That is the first step, and this video is the second.

Python Software Foundation. *The Python Tutorial*, section 4.9, "More on
Defining Functions".
<https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions>.
This is the official reference for docstrings, default values, and everything else
a function definition can do.
