---
title: "Finding bugs in bigger programs"
year: "2026-2027"
version: 2026.10.10.1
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

The function below is intended to count how often each item appears in
a list. Can we predict the dictionary it actually returns by tracing
the first two iterations and the last one?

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

The result is `{'pear': 1}`. Each iteration of the *loop*{.term} assigns
a new empty *dictionary*{.term} to `counts`, replacing the reference to
the dictionary built in the previous iteration. Only the last item's
count remains. Moving one line changes the behaviour, as we saw in
[A total that starts again](tutorial:a-total-that-starts-again).
What would this function do with an empty list?

In [Reading an error message](tutorial:reading-an-error-message), we
investigated three kinds of error in short *programs*{.term}. Now our
programs combine loops, collections and functions that call other
functions. We'll use *tracebacks*{.term}, tests and traces of intermediate
values to investigate deliberately faulty examples, including
*logical errors*{.term} that produce results without raising exceptions.

## Errors from lists and dictionaries

The error types below give us clues about what operation Python was
trying to perform and which values were involved.

| Error | What it means |
|---|---|
| `IndexError` | You asked for a position the list does not have. |
| `KeyError` | You asked for a *key*{.term} the dictionary does not have. The message shows the key you asked for. |
| `AttributeError` | You asked a value for something it does not have, such as a method. Often the value is not the type you thought. |
| `TypeError: '...' object is not callable` | Python tried to call an object that cannot be called. For example, a name previously referring to a function might now refer to an integer. |

### Your turn

The four cells below offer four opportunities to connect an operation
with the exception it raises. We can record our predictions in the
*comment*{.term} at the end of each cell, then compare them with the
last line of the actual traceback. How could we preserve the intended
operation while correcting each error?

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

It raises an `IndexError`. Three names have positions 0, 1 and 2, and
`len(names)` is 3. The last position is always one less than the length.
This slip is common enough to have a name, an *off-by-one error*.

It raises a `KeyError: 'ana'`, because the dictionary has `"Ana"`, with a
capital A. The message shows the key you asked for, so compare it, letter
by letter, with the keys there are.

It raises an `AttributeError`: `'list' object has no attribute 'add'`. A list grows
with `append`.

It raises a `TypeError: 'int' object is not callable`. The loop works, but
`max = 0` gave the name `max` to a number, so `max` is no longer Python's
function. A *variable*{.term} called `largest` would communicate the purpose of
the accumulator and leave the built-in function available. In a shared
session, the original assignment can affect later cells until the name
is restored or the session restarted.

</details>

## Tracebacks through several functions

When an exception propagates through several function calls, its
traceback records the chain of calls that led to it. In the example
below, which argument changes between the two calls to `basket_total`?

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

The first call works. The second prints several lines of traceback, and
they come in a deliberate order.

A useful starting point is the last line: it names the exception and
usually describes the problem. Above it, the frames run from the
outermost call to the innermost call shown. The frame nearest the bottom
identifies the operation that failed. `in <module>` denotes top-level
code; the other frame names identify the functions involved.

The failing operation is `1 + rate` in `add_tax`. Following the calls
backwards reveals that `rate` was supplied as the string `"0.5"` rather
than a number. This could also happen with a rate obtained from
`input()`, which returns text. Where should conversion or validation
take place? The answer depends on the contract of each function, not
just the location where Python raised the exception.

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

### Your turn

In the next example, the first call produces a result and the second
raises an exception. Could we trace the input through `best_group` to
`average` and predict which operation will fail? The comments at the
end provide space to record both the failing line and the origin of
the problematic input.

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

The line that failed is `return sum(marks) / len(marks)`, in `average`,
with a `ZeroDivisionError`. The line responsible is the last `print`,
because its groups include an empty list. Should `average` refuse an
empty list with a clear `ValueError`, as
[Designing and testing good functions](tutorial:building-reusable-tools)
did for `mean`? Or should the groups never have had one? That is a
question about the whole program, not one line.

</details>

## The dangerous kind

A logical error can occur even when every operation is valid Python.
We'll investigate three different ways this can happen: returning too
early, modifying shared data and changing a collection during iteration.
In the next cell, how many letters does each call actually inspect?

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

The output is `True False False`. Each branch returns during the first
iteration. In `TREE`, the initial T is enough for the current function
to return `False`, even though E occurs later. Moving `return False`
after the loop lets us rule out every letter before returning that
answer. A *test*{.term} with `"EGG"` or `"SKY"` alone would pass; an
empty string would reveal another consequence of the misplaced return.

The next example calculates a median. What will the caller's `readings`
list contain after the call?

```python exec
id: the-dangerous-kind-2
def median(numbers):
    numbers.sort()
    return numbers[len(numbers) // 2]

readings = [30, 10, 20]
print(median(readings))
print(readings)
```

For this odd-length list, the returned median is correct, but the
caller's list is sorted as a side effect. As in
[Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids),
the parameter and the caller's name refer to the same list. If the order
represents the times at which readings were taken, that order is lost.
Using the list returned by `sorted(numbers)` would preserve it.

There is a second question about the contract: what should the median
of `[10, 20]` be? The usual median of an even-length collection is the
mean of its middle two values. Which tests would reveal both issues?

The third kind changes a list while a loop uses it. `.remove(value)`
takes the first *element*{.term} equal to `value` out of a list. This is meant to
take every 0 out of a list.

```python exec
id: the-dangerous-kind-3
scores = [0, 0, 7, 0]
for value in scores:
    if value == 0:
        scores.remove(value)
print(scores)
```

The result is `[7, 0]`. After the first removal the list is `[0, 7, 0]`;
the next iteration visits index 1, which now holds 7. The loop later
visits another 0, and `remove(0)` removes the first matching zero, not
necessarily the element just visited. Building a new list with
`[value for value in scores if value != 0]` avoids changing the list
we are traversing. Could we design a test where all the elements are zero?

In each case, a useful test expresses an expected property: a vowel
anywhere in the word counts; a read-only calculation preserves its
input; a filter removes every matching element. We can choose inputs
that distinguish those properties from the buggy behaviour.

### Your turn

Each task has a cell containing a faulty function and a separate cell
for tests. An `assert` checks a condition and raises an `AssertionError`
if it is false. Could we make a test fail on the original code, explain
why, and then use that same test to check our repair?

<div class="dl-world" data-world="secret-messages">

The goal of `reverse_key` is to map each code letter back to its plain
letter. For a key with distinct code letters, reversing twice should
recover the original. Could we find a smaller test that exposes the
bug directly? The function and tests below give us space to investigate.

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
Add `print(reverse_key({"C": "E"}))` under the function. What did you
expect it to print, and what did it print? Which line of the loop builds
the new pair?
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
The buggy version copied the key as it was. On an empty key, both versions
give `{}`, so a test on `{}` alone passes the bug. A test needs at least
one pair, and a pair where the two letters differ.
```

</div>

<div class="dl-world" data-world="pixel-art">

The intended result of `lit_count` is the number of `#` characters in
a row. Some inputs already produce the right result. What distinguishes
those inputs from the ones that fail? Could a row containing just one
pixel expose the bug?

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
Add `print(lit_count("#.#"))` under the function. How many `#` does the
row have, and what did it print? Which positions does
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

Finding and correcting a *bug* in a program is called *debugging*.
When an answer disagrees with our expectations, we can form a hypothesis
about the cause, gather evidence and then change the code. Two approaches
are particularly useful in programs composed of several steps.

**Inspect intermediate values.** This function is intended to calculate
the average length of the words in a sentence. The words in
`"play is at noon"` have 4, 2, 2 and 4 letters, so the average is 3. What
does it print?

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

The result is 3.75. Is the difference caused by the number of words,
the number of letters or the division itself? The next version adds a
labelled `print()` just before the return, so we can inspect the values
used in that calculation:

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

The trace gives us `words = 4` and `letters = 15`. There are only 12
letters in the sentence, so the evidence points to the loop counting
spaces. Labels connect each printed value to a hypothesis. Could we
repair the function using the words returned by `split()`? We can
then test sentences with repeated spaces and decide how to handle an
empty sentence. Diagnostic output can be removed once it has served
its purpose.

**Test the pieces independently.** A smaller function with a clear
contract gives us a narrower question to investigate. Its tests can
help distinguish a bug in the calculation itself from a bug in how
several functions are combined.

### Your turn

This program turns marks into grades, with three functions. It runs, and
prints the wrong thing. The first group of marks should print `DCA`, and
the second `ABD`.

1. Can you test `grade` on its own, with `90`, `65`, `50` and `5`?
2. Can you test `grades_for` on its own, with `[10, 50, 90]`?
3. Which function has the bug? Can you fix it?

Put your tests in the cell under the program.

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

Which properties did our tests check: the returned value, the contents
of a collection after a call, or the behaviour at the boundary of the
input domain? What could we automate, and which questions about the
program's usefulness would still benefit from somebody trying it?

A challenge: the comment in the starter cell describes the intended
behaviour of `top_group`. There are three separate bugs. Could we
isolate each with a small test, beginning with `pass_count`? A good
investigation might include a pass at the last position, a group that
wins late in the search, and two groups with equal pass counts.
After the repair, can we rerun all the tests together?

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
leaves our own programs for a while. It looks at the people who made
programming possible, and at what the machine underneath is doing.

## Where to read more

These resources explore debugging techniques and handling exceptions.

Evans, J. (2022). *The Pocket Guide to Debugging*. Wizard Zines.
<https://wizardzines.com/zines/debugging-guide/>. It is short and
illustrated. It is full of the habits on this page, and many more, from
someone who debugs for a living.

Schafer, C. (2015). *Python Tutorial: Using Try/Except Blocks for Error
Handling*. <https://www.youtube.com/watch?v=NIWwJbo-9_8>. It shows how to
handle, on purpose, the errors this page teaches you to read, instead of
rewriting the line that raised them.
