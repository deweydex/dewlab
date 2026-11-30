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

These problems use predictions to investigate errors and unexpected
results. We can make a hypothesis about what will happen, compare it
with the actual behaviour and use the evidence to locate the cause.
The final three problems connect to earlier pages.

## 1. Which error

```python exec
id: which-error-1
word = "OTTER"
print(word[5])
```

```predict
What will it do?

- Print R
  - The fifth letter of OTTER is R.
- Stop with an IndexError
  - Five letters have positions 0 to 4.
- Print nothing
  - There is nothing at position 5.
```

<details class="dl-answer"><summary>why</summary>

It raises an `IndexError: string index out of range`. A string is indexed like a
list, and fails like one: five letters have positions 0 to 4.

</details>

## 2. A count that starts from nothing

```python exec
id: a-count-that-starts-from-nothing-1
counts = {}
counts["fig"] = counts["fig"] + 1
print(counts)
```

```predict
What will it do?

- Print {'fig': 1}
  - A new count starts at 0, and 0 + 1 is 1.
- Stop with a KeyError
  - Python reads `counts["fig"]` before there is one.
```

<details class="dl-answer"><summary>why</summary>

It raises a `KeyError: 'fig'`. The right-hand side runs first, and it asks for a *key*{.term}
that is not there yet. `counts.get("fig", 0) + 1` starts it at 0.

</details>

## 3. A name that was a function

What would happen here? Could we distinguish the line where an error
occurs from the earlier statement that causes it? What change would
preserve the intended behaviour?

```python exec
id: a-name-that-was-a-function-1
list = [1, 2]
letters = list("AB")
print(letters)
```

<details class="dl-answer"><summary>answer</summary>

It raises a `TypeError: 'list' object is not callable`. `list` was
Python's function for making lists, and the first line gave the name to a
list. From then on, `list(...)` tries to call a list. A different name,
such as `numbers`, fixes it. In an interactive session, restarting Python or reloading the page
restores the original binding. Removing the shadowing name with
`del list` also works if it was defined at the top level.

</details>

## 4. Two things to find

Could we predict the two calls' behaviour? If an exception occurs,
what does its *traceback*{.term} tell us about the failed operation and
the arguments that led to it?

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

`return prices[item]` failed, with `KeyError: 'pear'`. The final call includes a pear, but the price dictionary has no pear
entry. The appropriate change depends on the contract: should the
basket contain only known products, or should we handle a missing
price explicitly?

</details>

## 5. The whole chain

Why does a traceback show the whole chain of calls, and not only the line
that failed?

<details class="dl-answer"><summary>answer</summary>

The failing operation may be far from the source of the problem in
the *program*{.term}. The traceback records the active chain of calls,
helping us identify where to inspect arguments and assumptions. It
is not a complete history of every earlier value or statement.

</details>

## 6. The same name twice

This is meant to print each group's number, and its total after four rounds.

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

It prints `3 4`, three times. Both loops use the name `i`, so the inner loop
overwrites the outer one's, and when the `print` runs, `i` is the inner
loop's last value. Separate names such as `group` and `round_number` would keep the two
values distinct. Could we predict the output after that change?

</details>

## 7. Counting in the wrong thing

<div class="dl-world" data-world="secret-messages">

This function is intended to count uppercase Es in a word. It runs
but returns 0 even for words containing E. Which supplied example
exposes the bug? Could we explain the cause, repair it and add a
*test*{.term} that distinguishes the two implementations?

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

</div>

<div class="dl-world" data-world="pixel-art">

This function should return a column of a rectangular picture from
top to bottom, given a valid column index. Some inputs conceal the
bug. Could we find a counterexample, explain the cause and add a
*test*{.term} that would catch it again?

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
The two indexes were swapped, so it gave back part of row `c`. On a
2 × 2 picture that is still a list of two numbers, and wrong, with no
error. On a picture wider than it is tall, asking for a column whose index
exceeds the last row index raises an `IndexError`. A rectangular grid
with distinct values lets us investigate both incorrect results and
invalid indexing.
```

</div>

## 8. Where it stops being right

This function should count whitespace-separated words longer than
four characters, but returns 0 for the example. Could we inspect
what each iteration of the *loop*{.term} treats as a word? A labelled
`print` might give us evidence about where our reasoning differs from
what the code actually does.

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

`print("word:", word)` inside the loop shows `w`, then `e`, then a space. A
loop over a string uses its characters, not its words. Every
"word" has length 1. `for word in sentence.split():` gives the words, and
the answer 2: "walked" and "harbour".

</details>

## 9. Test the pieces

This program should convert a list of Celsius temperatures into
Fahrenheit, but its results do not all agree with the conversion rule.
Could we test each function independently with a known value and
locate the *bug*{.term}?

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

`to_fahrenheit(100)` should give 212, the boiling point of water, and it
gives about 87.6. The `5 / 9` is the wrong way up. With `9 / 5`, it
gives 212.0. `to_fahrenheit(0)` gives 32 either way, so a test on 0 alone
would pass the bug. `convert_all` was fine from the start. A test of
`convert_all` would have pointed at the bug too. Testing the conversion directly isolates the failing calculation
from the list-processing logic. Which additional input would help
check the repair?

</details>

## 10. Explain it to a duck

Some programmers keep a rubber duck on their desk. When they are stuck,
they explain their code to it, line by line, out loud. Why would that
help?

<details class="dl-answer"><summary>answer</summary>

When you explain a line, you have to say what it does, not what you meant
it to do. The bug is in the gap between the two. Describing the actual operations can expose an assumption that we
had not examined. A rubber duck, a classmate or even a written trace
can give us a way to make that reasoning explicit.

</details>

## 11. From earlier: raise on purpose

From *Designing and testing good functions*.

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

It prints 4 for 8, and then stops with
`ValueError: half() needs an even number`. The error is the function's
own, with its own message, at the place the problem was found.

</details>

## 12. From earlier: nearly in order

From *Sorting a list: bubble, insertion and selection sort*. A list is
already *sorted*{.term} except for its last *element*{.term}. How might the three algorithms compare on this input? We can count
comparisons and movements separately.

<details class="dl-answer"><summary>answer</summary>

In this situation, *insertion sort*{.term} needs only one comparison
per earlier insertion, then moves the last element into the sorted
prefix. The exact work depends on where that last element belongs.
*Selection sort*{.term} still searches the whole unsorted part every time, and
*bubble sort*{.term}, without a flag, still makes every comparison.

</details>

## 13. From earlier: a number and a letter

From *Lists and looping over them*.

```python exec
id: from-earlier-a-number-and-a-letter-1
for index, letter in enumerate("AB"):
    print(index + letter)
```

```predict
What will it do?

- Print 0A, then 1B
  - `+` joins the index and the letter.
- Stop with a TypeError
  - The index is a number, and the letter a string.
```

<details class="dl-answer"><summary>why</summary>

It raises a `TypeError`, because `+` will not join a number to a string. `str(index) +
letter` gives `0A`, and `print(index, letter)` shows both with a space
between.

</details>
