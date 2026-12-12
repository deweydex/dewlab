---
title: "Finding bugs in bigger programs"
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  errors-from-lists-and-dictionaries:
    covers: [PDP-LO9]
  tracebacks-through-several-functions:
    covers: [PDP-LO9]
  the-dangerous-kind:
    covers: [PDP-LO9]
  debugging-habits:
    covers: [PDP-LO9]
    touches: [PDP-LO10]
---

# Finding bugs in bigger programs

A shop records each piece of fruit sold. We would like to turn that
record into a dictionary with a separate count for each kind of fruit. The following function is intended to do that.

Before running the cell, we might trace the first two iterations.
What does `counts` refer to after each one?

```python exec
id: a-count-that-forgets-1
def count_items(items):
    for item in items:
        counts = {}
        counts[item] = counts.get(item, 0) + 1
    return counts

print(count_items(["fig", "plum", "fig", "fig", "plum", "pear"]))
```

```predict
What will it print?

- {'fig': 3, 'plum': 2, 'pear': 1}
  - Each item is counted as the loop goes. There is
    [a closer look at this](tutorial:a-total-that-starts-again).
- {'pear': 1}
  - `counts = {}` runs every time round, so each item starts again.
- An error
  - `counts` is made inside the loop, so `return` cannot see it.
```

The result is `{'pear': 1}`. Each iteration associates `counts` with a new empty *dictionary*{.term}
and adds just one entry. The next iteration starts again with another
empty dictionary instead of accumulating the counts.

Moving one line outside the *loop*{.term} would let us accumulate
all the counts, as we explored in
[A total that starts again](tutorial:a-total-that-starts-again).
The empty-list case raises another question: would `counts`
even have been assigned before the return statement?

In [Reading an error message](tutorial:reading-an-error-message)
we investigated errors in short *programs*{.term}. Our programs now
combine functions, loops and collections. We'll explore how to find
the source of an unexpected result when the operation that reveals
the problem may be quite far from the decision that caused it.

## Errors from lists and dictionaries

Python's exception messages can tell us something about the
operation that failed and the values involved.

| Error | Information in the exception |
|---|---|
| `IndexError` | An index does not identify a position in the sequence. |
| `KeyError` | A requested *key*{.term} is absent from the dictionary. |
| `AttributeError` | An object does not have the requested attribute or method. |
| `TypeError: '...' object is not callable` | Python tried to call an object that cannot be called. |

### Your turn

Each of the next four cells contains a small problem. There is
room in the *comment*{.term} at the end of each cell to record
our prediction before running it.

Rather than guessing from the names of the errors, we can ask
what operation the program is about to perform and whether the
values supplied to it make that operation possible. The resulting
message gives us evidence with which to compare our reasoning.

```python exec
id: errors-from-lists-and-dictionaries-1
names = ["Ana", "Ben", "Cian"]
print(names[len(names)])
# I think it raises:
```

```python exec
id: errors-from-lists-and-dictionaries-2
ages = {"Ana": 31, "Ben": 27}
print(ages["ana"])
# I think it raises:
```

```python exec
id: errors-from-lists-and-dictionaries-3
basket = ["fig", "plum"]
basket.add("pear")
# I think it raises:
```

```python exec
id: errors-from-lists-and-dictionaries-4
scores = [30, 90, 250]
max = 0
for value in scores:
    if value > max:
        max = value
print(max(scores))
# I think it raises:
```

<details class="dl-answer"><summary>answer</summary>

**The list of names.** There are three elements, at indexes
0, 1 and 2. The expression `names[len(names)]` uses index 3
and raises an `IndexError`. Confusing the length of a list
with its last index is one example of an *off-by-one error*.

**The dictionary of ages.** The key requested is `"ana"`,
but the dictionary contains `"Ana"`. A `KeyError` gives
us the missing key, which can help us identify the difference.

**The basket.** The message is an `AttributeError`:
a list has no method called `add`. We could use `append`
to extend this list.

**The scores.** Here the name `max` refers to an integer,
rather than the built-in function. The final statement tries
to call that integer, raising a `TypeError`. A name such
as `largest` would describe the purpose of the accumulator
and avoid replacing the built-in name.

In an interactive session, assigning a value to `max` can
also affect later cells. Restarting the session or removing
the shadowing name restores access to the built-in function.

</details>

## Tracebacks through several functions

Consider a program that calculates the total cost of a basket.
The function that totals the prices uses another function to
add tax to each one. The second call in this cell differs
from the first in just one respect.

```python exec
id: reading-a-traceback-1
def add_tax(price, rate):
    return price * (1 + rate)


def basket_total(prices, rate):
    total = 0
    for price in prices:
        total = total + add_tax(price, rate)
    return total


print(basket_total([10, 20], 0.5))
print(basket_total([10, 20], "0.5"))
```

The first call displays 45.0. The second raises an exception
inside `add_tax`, but neither the function name nor its
implementation changed between calls.

A *traceback*{.term} records the chain of calls active when the
exception occurred. The last line names and describes the exception;
the frame immediately above identifies the operation that failed. Reading back
through the other frames reveals how execution reached that
operation.

Here, adding 1 to `rate` fails because the second argument
to `basket_total` was the string `"0.5"`. The rate is
passed through to `add_tax` unchanged. The diagram identifies
both the operation that failed and the place where that
particular value entered the chain of calls.

<div class="dl-drawn dl-traceback">
<p class="dl-tb-edge">The program started here, at the top.</p>
<div class="dl-tb-body">
<div class="dl-tb-row"><code>Traceback (most recent call last):</code></div>
<div class="dl-tb-row"><code>  File "&lt;cell reading-a-traceback-1&gt;", line 13, in &lt;module&gt;</code></div>
<div class="dl-tb-row dl-tb-cause"><code>    print(basket_total([10, 20], "0.5"))</code><span class="dl-tb-note">the line that is responsible</span></div>
<div class="dl-tb-row dl-tb-cause"><code>          ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^</code></div>
<div class="dl-tb-row"><code>  File "&lt;cell reading-a-traceback-1&gt;", line 8, in basket_total</code></div>
<div class="dl-tb-row"><code>    total = total + add_tax(price, rate)</code></div>
<div class="dl-tb-row"><code>                    ~~~~~~~^^^^^^^^^^^^^</code></div>
<div class="dl-tb-row"><code>  File "&lt;cell reading-a-traceback-1&gt;", line 2, in add_tax</code></div>
<div class="dl-tb-row dl-tb-failed"><code>    return price * (1 + rate)</code><span class="dl-tb-note">the line that failed</span></div>
<div class="dl-tb-row dl-tb-failed"><code>                    ~~^~~~~~</code></div>
<div class="dl-tb-row dl-tb-error"><code>TypeError: unsupported operand type(s) for +: 'int' and 'str'</code></div>
</div>
<p class="dl-tb-edge">The program broke here, at the bottom. Read that last line first.</p>
</div>

Where should the program convert a rate supplied as text?
If the rate came from `input()`, we might convert or validate
it before calling the calculation. The choice depends on what
each function promises to accept.

### Your turn

The following program compares the means of several groups
of marks. We can follow the argument of each call from
`best_group` into `average`. Which operation would we expect
to fail, and where does the value involved come from?

The comments at the end provide space to record those two
observations.

```python exec
id: tracebacks-through-several-functions-1
def average(marks):
    return sum(marks) / len(marks)


def best_group(groups):
    best = 0
    for index in range(len(groups)):
        if average(groups[index]) > average(groups[best]):
            best = index
    return best


print(best_group([[10, 20], [80, 90], [60, 60]]))
print(best_group([[10, 20], [], [60, 60]]))

# The line that failed:
# The line that is responsible:
```

<details class="dl-answer"><summary>answer</summary>

The division in `average` raises a `ZeroDivisionError`.
The last call to `best_group` supplied an empty group, so
the divisor is zero.

There are several possible designs. The program could
ignore groups with no marks, report that such a group
cannot be compared, or require every group to contain
at least one mark. In
[Designing and testing good functions](tutorial:building-reusable-tools)
we considered a similar decision for the mean.

The traceback helps us locate the problem. Our understanding of the
program's purpose informs the choice of repair.

</details>

## The dangerous kind

A program can carry out every operation successfully and still
produce a result that differs from its intended behaviour.
We'll examine three examples where tracing the program reveals
a problem that an exception message does not.

The first function is intended to determine whether a word
contains any uppercase vowel. For each of the three calls,
how many letters does the function actually examine?

```python exec
id: the-dangerous-kind-1
def has_vowel(word):
    for letter in word:
        if letter in "AEIOU":
            return True
        else:
            return False

print(has_vowel("EGG"), has_vowel("SKY"), has_vowel("TREE"))
```

```predict
What will it print?

- True False True
  - EGG and TREE have vowels, and SKY has none.
- True False False
  - The function gives its answer after looking at one letter.
```

The output is `True False False`. On the first iteration for TREE,
T does not satisfy the vowel condition. Python reaches `return False`
and ends the call before examining R or either E.

The intended meaning of the two answers is different: one
matching letter is enough to establish that a vowel exists,
but we need to examine every letter to establish that none
exists. Moving the negative return outside the loop reflects
that distinction.

An empty string would give us another useful *test*{.term}.
What result should the function return, and what does the
current implementation produce?

The second example concerns a function that calculates the
median of a list of readings. We can predict both the value
returned and the contents of the original list after the call.

```python exec
id: the-dangerous-kind-2
def median(numbers):
    numbers.sort()
    return numbers[len(numbers) // 2]

readings = [30, 10, 20]
print(median(readings))
print(readings)
```

For these three readings the returned median is correct, but
the list is now ordered by value rather than by the time the
readings were recorded. The parameter `numbers` refers to
the same list as `readings`, as we saw in
[Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids).
Using `sorted()` to make a new list would preserve the
original order.

There is also a question about the calculation itself. The
usual median of an even-length collection is the mean of
its middle two values. What would the function return
for `[10, 20]`?

Our third example modifies a list during iteration over that same list.
The method `.remove(value)` removes the first
*element*{.term} equal to the supplied value. We would like
to remove every zero from a list.

```python exec
id: the-dangerous-kind-3
scores = [0, 0, 7, 0]
for value in scores:
    if value == 0:
        scores.remove(value)
print(scores)
```

The result is `[7, 0]`. After the first removal, the
remaining elements move one place to the left. The loop
then advances to index 1, which holds 7. When it later
encounters a zero, `remove(0)` removes the first matching
zero, rather than necessarily the one just visited.

A comprehension such as
`[value for value in scores if value != 0]` would build
a new list while leaving the one being examined unchanged.

These examples suggest different properties we might test:

- A word containing a vowel anywhere should produce a positive
  result.
- A read-only calculation should preserve its input.
- Filtering out zeros should leave no zero in the result and
  preserve all other values in order.

Could we find a very small input that exposes each problem?

### Your turn

The next task contains a faulty function and a separate cell
for tests. An `assert` gives us a way to express the
result we expect. A test that fails before our repair and
passes afterwards gives us evidence that the repair addressed
the particular behaviour we investigated.

<div class="dl-world" data-world="secret-messages">

Our cipher program needs `reverse_key` to turn a mapping
from plain letters to code letters into a mapping in the
opposite direction. Assume that the code letters are distinct.

The implementation in the cell does not always return the intended
relationship. We can compare the input
and result for a single pair and use that to design a test.

```python exec
id: your-turn-1--secret-messages
def reverse_key(key):
    """Give back key turned round: each value becomes a key."""
    reverse = {}
    for letter, code in key.items():
        reverse[letter] = code
    return reverse
```

```inputs
guess: yes
reverse_key({"A": "Q", "B": "W"})
reverse_key({"C": "E"})
reverse_key({})
```

```hint
after: 3 runs
A call such as `print(reverse_key({"C": "E"}))` offers a small example
to investigate. What dictionary would you expect, and what does the
function actually return? Which line constructs the new pair?
```

```python exec
id: your-turn-1-tests--secret-messages
tests: your-turn-1--secret-messages
assert reverse_key({"C": "E"}) == {"E": "C"}
```

```solution
def reverse_key(key):
    """Give back key turned round: each value becomes a key."""
    reverse = {}
    for letter, code in key.items():
        reverse[code] = letter
    return reverse
---
The original implementation copied the existing mapping without reversing
the pairs. On an empty key, both versions
give `{}`, so a test on `{}` alone passes the bug. A test needs at least
one pair, and a pair where the two letters differ.
```

For a reversible key, reversing twice should also recover
the original. Would that property alone expose the bug in
the original implementation? Why or why not?

</div>

<div class="dl-world" data-world="pixel-art">

The function `lit_count` should return the number of
`#` characters in a row of a picture. We have three
example inputs, and the function already gives the correct
result for some of them.

Could we identify the difference between the examples that
work and those that fail? A single-pixel row might be
enough to expose it.

```python exec
id: your-turn-1--pixel-art
def lit_count(row):
    """Give back how many pixels in row are "#"."""
    count = 0
    for index in range(1, len(row)):
        if row[index] == "#":
            count = count + 1
    return count
```

```inputs
guess: yes
lit_count("#.#")
lit_count(".##")
lit_count("")
```

```hint
after: 3 runs
The call `print(lit_count("#.#"))` lets us compare the number of lit
pixels with the function's result. Which positions does
`range(1, len(row))` give you?
```

```python exec
id: your-turn-1-tests--pixel-art
tests: your-turn-1--pixel-art
assert lit_count("###") == 3
```

```solution
def lit_count(row):
    """Give back how many pixels in row are "#"."""
    count = 0
    for pixel in row:
        if pixel == "#":
            count = count + 1
    return count
---
`range(1, len(row))` starts at index 1, so the first pixel is never
looked at. `".##"` gives the right answer with the bug, because its first
pixel is dark: a test needs a row that starts lit.
```

</div>

## Debugging habits

Finding and correcting a *bug* is called *debugging*.
When we have an unexpected result, the difference between
what we expected and what we observed gives us a starting
point for investigating the cause.

### Examining intermediate values

Consider the sentence "play is at noon". Its four words
have 4, 2, 2 and 4 letters, giving an average length of 3.
The following function calculates a different result.
Which part of the calculation might be responsible?

```python exec
id: debugging-habits-1
def average_word_length(sentence):
    letters = 0
    for character in sentence:
        letters = letters + 1
    words = len(sentence.split())
    return letters / words

print(average_word_length("play is at noon"))
```

We know the final value is 3.75. Rather than changing the
whole function, we could investigate the two quantities
that appear in the division. The next version displays
them just before returning.

```python exec
id: debugging-habits-2
def average_word_length(sentence):
    letters = 0
    for character in sentence:
        letters = letters + 1
    words = len(sentence.split())
    print("letters:", letters, "words:", words)
    return letters / words

print(average_word_length("play is at noon"))
```

The output shows 15 letters and 4 words. Counting the words
worked for this input, but the loop counted the spaces
along with the letters. We could use the collection returned
by `split()` to work on the words individually.

A second example with several consecutive spaces would
help us investigate the repair. How should the function
handle a sentence containing no words? Once the problem
has been understood, we can remove the diagnostic output
and keep our tests for later versions.

### Investigating smaller pieces

If a program is made up of several functions, each function
can offer a separate place to investigate its behaviour.
By comparing the result of one call with its contract, we
can narrow down where an unexpected result originates.

### Your turn

Our next program makes a report of grades from groups of
marks. The two groups in the example should produce the
lines `DCA` and `ABD`. The output is different.

There are three functions involved. A test of `grade`
could check the individual conversion; a test of
`grades_for` could check how the conversions are combined.
The separate test cell is a place to investigate these
operations before changing the implementation.

```python exec
id: your-turn-2
def grade(mark):
    if mark >= 80:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 40:
        return "C"
    return "D"


def grades_for(marks):
    line = ""
    for mark in marks:
        line = line + grade(mark)
        return line


def report(groups):
    for marks in groups:
        print(grades_for(marks))


report([[10, 50, 90], [95, 65, 5]])
```

```inputs
guess: yes
grade(65)
grades_for([10, 50, 90])
grades_for([])
```

```python exec
id: your-turn-2-tests
tests: your-turn-2
assert grade(90) == "A"
```

```hint
after: 3 runs
`grade` gives the grade you expect for all four marks. What does
`grades_for` give back, and after how many marks? Look at how far its
`return` is indented.
```

```solution
def grade(mark):
    if mark >= 80:
        return "A"
    elif mark >= 60:
        return "B"
    elif mark >= 40:
        return "C"
    return "D"


def grades_for(marks):
    line = ""
    for mark in marks:
        line = line + grade(mark)
    return line


def report(groups):
    for marks in groups:
        print(grades_for(marks))


report([[10, 50, 90], [95, 65, 5]])
---
The `return` was inside the loop, so `grades_for` gave back its line after
one mark. With an empty list, the loop never ran, so the buggy version
gave back `None`. Moved out one step, the `return` runs once the loop has
finished.
```

## Looking back

We have used tracebacks, traces of intermediate values and
tests to investigate different kinds of problem. Which
approach gave us the most useful information in each case?
What other evidence would we need if the program produced
the correct result but was difficult for somebody to use?

The challenge below is a small program that finds the first
group with the most passing marks. Three bugs in the starter give us
opportunities to investigate the calculation.
We can begin with a single group's pass count, then
investigate the way the groups are compared.

A group whose last mark is a pass, a winning group that
appears late in the list and two groups with equal counts
offer three different situations to explore. Once we have
made a repair, we can run our earlier tests again to check
that their expected behaviour is retained.

```python challenge
# top_group gives back the first group with the most passes (marks of 40 or more).
def pass_count(marks):
    count = 0
    for index in range(len(marks) - 1):
        if marks[index] >= 40:
            count = count + 1
    return count

def top_group(groups):
    best = groups[0]
    for marks in groups:
        if pass_count(marks) >= pass_count(best):
            best = marks
        return best

groups = [[50, 20, 70, 10], [90, 80, 60, 40], [55, 45, 30, 20], [55, 45, 60, 70]]
print(top_group(groups))
```

The next page, [How programming languages came to be](tutorial:how-we-got-here),
considers the relationship between the instructions we write
and the machines that execute them.

## Where to read more

Evans, J. (2022). *The Pocket Guide to Debugging*. Wizard Zines.
<https://wizardzines.com/zines/debugging-guide/>. An illustrated
guide to investigating unexpected behaviour in programs.

Schafer, C. (2015). *Python Tutorial: Using Try/Except Blocks for Error
Handling*. <https://www.youtube.com/watch?v=NIWwJbo-9_8>.
An introduction to handling exceptions in a program, building
on our exploration of tracebacks.
