---
title: "Comprehensions, grids and aliasing"
year: "2026-2027"
version: 2026.10.10.2
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  comprehensions-a-loop-that-builds-a-list:
    covers: [MIT-6.3]
  a-grid-is-a-list-of-lists:
    covers: [MIT-6.3, MIT-6.5]
  two-names-for-one-list:
    covers: [MIT-6.3]
  mathematical-sequences-as-functions:
    covers: [MIT-6.2]
  the-dot-product-lists-meet-arithmetic:
    covers: [MIT-6.3]
---

# Comprehensions, grids and aliasing

Here is a *list*{.term} of squares built twice: once with a *loop*{.term}, the way
[Lists and looping over them](tutorial:lists-and-sequences) built lists,
and once on a single line. Will the two lists be the same?

```python exec
id: two-ways-to-build-1
squares = []
for n in range(1, 6):
    squares.append(n * n)
print(squares)

squares_again = [n * n for n in range(1, 6)]
print(squares == squares_again)
```

```predict
What will the last line print?

- True
  - Both make the squares of 1 to 5, in the same order.
- False
  - They are two separate lists, so they cannot be equal.
```

Both lists contain `[1, 4, 9, 16, 25]`, so `==` reports `True`: it compares
their contents, *element*{.term} by element. The shorter expression is a
*comprehension*. We'll use comprehensions to transform collections and
build grids, then investigate the distinction between equal lists and
multiple names for the very same list.

## Comprehensions: a loop that builds a list

A *list comprehension* describes the elements of a new list using an
expression and one or more `for` clauses. Here are two ways of collecting
the squares of the integers from 1 to 5:

```python
squares = []
for n in range(1, 6):
    squares.append(n * n)

squares = [n * n for n in range(1, 6)]
```

We can recognise the same two parts in both versions:

- `n * n` supplies the value of each new element.
- `for n in range(1, 6)` supplies the inputs to that calculation.

The square brackets enclose both parts. We might read the expression as
"a list of `n * n`, for each `n` in `range(1, 6)`".

The inputs could also come from a string or a list. What does each of the
three comprehensions in the next cell calculate? How many results will
each produce?

```python exec
id: comprehensions-a-loop-that-builds-a-list-1
words = ["MEET", "ME", "AT", "NOON"]
print([len(word) for word in words])
print([word[0] for word in words])

marks = [35, 90, 85, 60]     # test marks out of 100
print([100 - mark for mark in marks])
```

The first list holds each word's length, and the second each word's first
letter. The third subtracts each mark from 100, which gives the marks
lost: 35 becomes 65.

### Keeping only some values

In a loop, an `if` inside it decides which values to keep. In a
comprehension, the `if` goes at the end. Which values will each line keep?

```python exec
id: comprehensions-a-loop-that-builds-a-list-2
marks = [35, 90, 85, 60, 40, 72]
print([mark for mark in marks if mark >= 50])

sentence = "MEET AT NOON"
print([letter for letter in sentence if letter != " "])
```

An `if` after the `for` clause is a *filter*: it determines which inputs
contribute an element to the new list. Here the tests are `mark >= 50`
and `letter != " "`. Filtering can change the number of elements. How
could we collect the marks lost by students who scored at least 50,
combining a transformation with a filter?

### Inside sum(), max() and join()

Python's own `sum()` adds up the values it is given, and `max()` gives the
largest. `join()` joins strings into one. The string before the dot goes
between the pieces. The first two lines here look almost the same. What is
different about them?

```python exec
id: comprehensions-a-loop-that-builds-a-list-3
marks = [35, 90, 85, 60, 40, 72]
print(sum([mark for mark in marks if mark >= 50]))
print(sum(mark for mark in marks if mark >= 50))
print(sum(1 for mark in marks if mark >= 50))
print(max(marks))

words = ["MEET", "ME", "AT", "NOON"]
print(" ".join(words))
print("".join(word[0] for word in words))
```

The first two calls both display 307. The first builds a list and passes
it to `sum()`. The second passes a *generator expression*, which produces
values as `sum()` requests them. A generator expression normally uses
parentheses; when it is the sole argument of a *function*{.term} call,
the call's parentheses are sufficient. We don't need an intermediate
list for this calculation.

The third line counts. It adds 1 for each mark of 50 or more, so it
prints 4. In the last two lines, `" "` puts a space between the words, and
`""` puts nothing between the first letters.

### Your turn

<div class="dl-world" data-world="secret-messages">

An *acrostic* hides a message in the first letters of other words. Can you
set `hidden` to the word these first letters make, with `join()` and a
generator expression?

```python exec
id: your-turn-1--secret-messages
words = ["REPORT", "UNDER", "NIGHTFALL"]
hidden = ""
print(hidden)
```

```inputs
hidden
```

```hint
`word[0]` is a word's first letter. What goes before `.join`, if nothing
should come between the letters?
```

```solution
words = ["REPORT", "UNDER", "NIGHTFALL"]
hidden = "".join(word[0] for word in words)
print(hidden)
---
RUN. Try hiding a word of your own in a list of words, and see whether
someone else spots it.
```

</div>

<div class="dl-world" data-world="pixel-art">

Suppose we want to brighten an eight-bit grayscale image. In the next
cell, `brighter` should contain one value per pixel, increased by 50 but
capped at 255. `min(a, b)` gives the smaller of two values. Which original
brightnesses will become indistinguishable after the transformation?

```python exec
id: your-turn-1--pixel-art
row = [30, 90, 250, 120, 210, 60]
brighter = []
print(brighter)
```

```inputs
brighter
```

```hint
For one pixel, the new value is the smaller of `value + 50` and 255. Can
you put that at the front of a comprehension?
```

```solution
row = [30, 90, 250, 120, 210, 60]
brighter = [min(value + 50, 255) for value in row]
print(brighter)
---
`[80, 140, 255, 170, 255, 110]`. Without `min()`, 250 would become 300, a
value outside our chosen eight-bit brightness range.
```

</div>

### Your turn again

<div class="dl-world" data-world="secret-messages">

A radio operator represents A through Z with the numbers 1 through 26.
Some received values exceed 26. One possible transformation is to cap
every value above 26, using `min(a, b)` to choose the smaller value.
Could we build that list as `capped`? Would this recover the original
message, or merely produce valid codes for these positive inputs?

```python exec
id: your-turn-1b--secret-messages
codes = [8, 5, 30, 16, 41, 26]
capped = []
print(capped)
```

```inputs
capped
```

```hint
For one number, the new value is the smaller of the number and 26. Can you
put that at the front of a comprehension?
```

```solution
codes = [8, 5, 30, 16, 41, 26]
capped = [min(code, 26) for code in codes]
print(capped)
---
`[8, 5, 26, 16, 26, 26]`. Without `min()`, 30 and 41 would be letters
that the alphabet does not have.
```

</div>

<div class="dl-world" data-world="pixel-art">

We can turn grayscale pixels into a two-colour picture by choosing a
threshold. In the next cell, `drawn` should be one string with `"#"` for
each brightness of 128 or more and `"."` otherwise. Here an `if ... else`
expression chooses a value for every input, unlike a filter after the
`for` clause. Could we use `join()` and a generator expression? How
would a row containing 127, 128 and 129 help us test the threshold?

```python exec
id: your-turn-1b--pixel-art
row = [0, 80, 160, 255, 160, 80, 0]
drawn = ""
print(drawn)
```

```inputs
drawn
```

```hint
For one pixel, the character is `"#"` if `value >= 128`, and `"."` if not.
What goes before `.join`, if nothing should come between the characters?
```

```solution
row = [0, 80, 160, 255, 160, 80, 0]
drawn = "".join("#" if value >= 128 else "." for value in row)
print(drawn)
---
`..###..`. Three pixels are 128 or more, so three are drawn as `#`. Try a
longer row, and see what shape it makes.
```

</div>

## A grid is a list of lists

A list can hold other lists. A board, a calendar or a table is a grid, and a
list of lists keeps a grid with one inner list for each row. To read one
value, we give two *indexes*{.term}. Here is a small cinema: four rows of
five seats, with 1 for a taken seat and 0 for an empty one. Before you run
the cell, what will `grid[1][3]` be?

```python exec
id: a-grid-is-a-list-of-lists-1
grid = [
    [1, 0, 0, 1, 0],
    [0, 1, 0, 1, 1],
    [1, 1, 0, 0, 1],
    [0, 0, 1, 1, 0],
]
print(grid[1][3])
```

```predict
What will it print?

- 1
  - The first index picks row 1, and the second picks column 3 in it.
- 0
  - Across 1 and down 3, interpreting the first number as x.
```

The result is 1. `grid[1]` selects the second row, `[0, 1, 0, 1, 1]`,
and `[3]` selects its fourth element. With this row-based representation,
we index down and then across. If screen coordinates `(x, y)` count
across and down from the top left, the corresponding value is `grid[y][x]`.

What would `grid[3][1]` select? The rectangular shape gives us another
useful test: `grid[0][4]` is valid, but is `grid[4][0]`?

To print the grid, a loop visits each row, and a loop inside it visits
each value in that row, as the *nested loops*{.term} did in
[Repeating steps with loops](tutorial:repeating-yourself). Here `#` is a
taken seat, and `.` is an empty one:

```python exec
id: a-grid-is-a-list-of-lists-2
grid = [
    [1, 0, 0, 1, 0],
    [0, 1, 0, 1, 1],
    [1, 1, 0, 0, 1],
    [0, 0, 1, 1, 0],
]
for row in grid:
    line = ""
    for value in row:
        if value == 1:
            line = line + "#"
        else:
            line = line + "."
    print(line)
```

### Building a grid

Two small tools help to build a grid. `[0] * 4` repeats a list, and makes
`[0, 0, 0, 0]`. And when a loop never uses its loop variable, Python
programmers often name it `_`, an underscore, which tells the reader "this
value is not used".

```python exec
id: a-grid-is-a-list-of-lists-3
size = 3
grid = [[0] * size for _ in range(size)]
print(grid)

times_table = [[row * column for column in range(1, 4)] for row in range(1, 4)]
print(times_table)
print(times_table[1][2])
```

The comprehension evaluates `[0] * size` separately on each iteration,
creating three independent rows. How could we adapt it to create two
rows of five columns?

`times_table` has a comprehension inside a
comprehension: the inner one builds one row, and the outer one does that
for each `row` from 1 to 3. Counting from 0, `times_table[1][2]` is row 1,
column 2, and that is 2 × 3, which is 6.

The same shape can change every value of a grid that already exists. The
outer loop visits each row, and the inner loop visits each value in it:

```python
bigger = [[value + 1 for value in row] for row in grid]
```

This builds a new grid, and leaves `grid` as it was.

If your course continues to matrices, as Computational Methods does in
[Matrices: adding, scaling and transposing a grid of numbers](tutorial:grid-of-numbers),
every grid there is kept like this.

### Your turn

<div class="dl-world" data-world="secret-messages">

A *Polybius square* codes each letter as two numbers: its row and its
column in a grid of the alphabet. There are 25 squares, so I and J share
one. These pairs spell a word, counting from 0 the way Python does. Can
you set `word` to it?

```python exec
id: your-turn-2--secret-messages
square = [
    ["A", "B", "C", "D", "E"],
    ["F", "G", "H", "I", "K"],
    ["L", "M", "N", "O", "P"],
    ["Q", "R", "S", "T", "U"],
    ["V", "W", "X", "Y", "Z"],
]
pairs = [[1, 2], [0, 4], [2, 0], [2, 4]]
word = ""

print(word)
```

```inputs
word
```

```hint
`for row, column in pairs:` takes each pair apart, the way `enumerate()`
pairs were taken apart. Which letter is at that row and column?
```

```solution
square = [
    ["A", "B", "C", "D", "E"],
    ["F", "G", "H", "I", "K"],
    ["L", "M", "N", "O", "P"],
    ["Q", "R", "S", "T", "U"],
    ["V", "W", "X", "Y", "Z"],
]
pairs = [[1, 2], [0, 4], [2, 0], [2, 4]]
word = ""
for row, column in pairs:
    word = word + square[row][column]
print(word)
---
HELP. The Greek historian Polybius described a grid like this for
signalling with torches: the number raised on the left gave the row, and
the number on the right gave the column.
```

A shift cipher does its sums on numbers, so it needs the letters as numbers
first. Can you set `numbers` to the same square with each letter replaced by
its place in the alphabet, counting `"A"` as 0? For example, `"K"` becomes 10.

```python exec
id: your-turn-2b--secret-messages
square = [
    ["A", "B", "C", "D", "E"],
    ["F", "G", "H", "I", "K"],
    ["L", "M", "N", "O", "P"],
    ["Q", "R", "S", "T", "U"],
    ["V", "W", "X", "Y", "Z"],
]
numbers = []

print(numbers)
```

```inputs
numbers
```

```hint
What does `ord("K") - ord("A")` give? Can you build one row of numbers that
way first, and then put a comprehension round it for every row?
```

```solution
square = [
    ["A", "B", "C", "D", "E"],
    ["F", "G", "H", "I", "K"],
    ["L", "M", "N", "O", "P"],
    ["Q", "R", "S", "T", "U"],
    ["V", "W", "X", "Y", "Z"],
]
numbers = [[ord(letter) - ord("A") for letter in row] for row in square]
print(numbers)
---
The inner comprehension makes one row of numbers, and the outer one does it
for every row. `square` itself is unchanged: the comprehension built a new
grid.
```

</div>

<div class="dl-world" data-world="pixel-art">

Here is a grid of blank pixels, and a list of the pixels to light. Can you
set each of those pixels to `1`, to draw a small arrowhead? Each pair is the
row, then the column.

```python exec
id: your-turn-2b--pixel-art
picture = [[0] * 5 for _ in range(3)]
lit = [[0, 2], [1, 1], [1, 2], [1, 3]]

for row in picture:
    print(row)
```

```inputs
picture
```

```hint
`for row, column in lit:` takes each pair apart. Which pixel is at that row
and column of `picture`, and what should it become?
```

```solution
picture = [[0] * 5 for _ in range(3)]
lit = [[0, 2], [1, 1], [1, 2], [1, 3]]
for row, column in lit:
    picture[row][column] = 1

for row in picture:
    print(row)
---
`picture[row][column] = 1` changes one value in the grid, and only in that
row, because the comprehension made each row separately. The next section
shows what happens when it does not.
```

Now, can you set `negative` to this picture with every `1` turned into `0`, and
every `0` into `1`? A comprehension inside a comprehension can do it.

```python exec
id: your-turn-2--pixel-art
picture = [
    [0, 0, 1, 0, 0],
    [0, 1, 1, 1, 0],
    [1, 1, 1, 1, 1],
]
negative = []

print(negative)
```

```inputs
negative
```

```hint
For one value, `1 - value` swaps 0 and 1. Can you build one row that way
first, and then put a comprehension round it for every row?
```

```solution
picture = [
    [0, 0, 1, 0, 0],
    [0, 1, 1, 1, 0],
    [1, 1, 1, 1, 1],
]
negative = [[1 - value for value in row] for row in picture]
print(negative)
---
The inner comprehension makes one row, and the outer one does it for every
row. `picture` itself is unchanged: the comprehension built a new grid.
```

</div>

## Two names for one list

A list can have more than one name. Before you run this cell, what will
`shopping` hold at the end?

```python exec
id: two-names-for-one-list-1
shopping = ["milk", "eggs", "tea"]
copy = shopping
copy[0] = "bread"
print(shopping)
```

```predict
What will it print?

- ['milk', 'eggs', 'tea']
  - `copy` is a copy, so changing it leaves `shopping` alone. There is
    [a closer look at this](tutorial:two-names-one-list).
- ['bread', 'eggs', 'tea']
  - `copy` and `shopping` are two names for the same list.
- An error
  - A list cannot be given a second name.
```

The result is `['bread', 'eggs', 'tea']`. The assignment `copy = shopping`
associates another name with the existing list. We can picture a single
box with two labels: a change through either name changes the contents
of that same box. Sharing an object in this way is called *aliasing*.

A *slice*{.term} such as `shopping[:]` creates a new list containing the
same elements. The next cell uses that approach. What will each of its
two `print()` calls display?

```python exec
id: two-names-for-one-list-2
shopping = ["milk", "eggs", "tea"]
copy = shopping[:]
copy[0] = "bread"
print(shopping)
print(copy)
```

Numbers and strings are immutable: we cannot change their contents in
place. Reassigning a name changes which object that name refers to,
rather than modifying the original object.

### Inside a function

A function's *parameter*{.term} is one more name. In
[Writing your own functions](tutorial:writing-your-own-functions), giving
a name a new value inside a function left everything outside alone. What
happens when the function changes a list in place?

```python exec
id: two-names-for-one-list-3
def add_ten(numbers):
    for index in range(len(numbers)):
        numbers[index] = numbers[index] + 10

prices = [10, 20, 30]
add_ten(prices)
print(prices)
```

The result is `[20, 30, 40]`. Inside `add_ten`, the parameter `numbers`
refers to the same list as `prices`. Assigning to `numbers[index]`
replaces an element of that list. Reassigning the local name `numbers`
itself would instead change which object it refers to.

Changing a caller's list is a side effect. Sometimes that is exactly
what we want; sometimes we need to preserve the original data. How could
we write a second version of `add_ten` that returns a new list? A useful
test would examine both the returned result and `prices` after the call.

### The grid that was one row

Why build a grid with a comprehension, and not with `[[0] * 3] * 3`? The
cell below changes one value in each.

```python exec
id: two-names-for-one-list-4
shortcut = [[0] * 3] * 3
shortcut[0][0] = 5
print(shortcut)

grid = [[0] * 3 for _ in range(3)]
grid[0][0] = 5
print(grid)
```

In `shortcut`, one change appears in all three rows: the outer list
contains three references to the same inner list. The comprehension
instead evaluates `[0] * 3` three times, creating three separate rows.

A slice such as `grid[:]` makes a *shallow copy*: a new outer list whose
elements still refer to the original rows. For this grid of numbers,
`[row[:] for row in grid]` also copies each row. If the rows contained
further mutable objects, those could still be shared.

We can investigate both kinds of copy in the cell above. Which changes
would appear in `grid`? Would replacing an entire row behave differently
from changing a value inside that row?

### Your turn

<div class="dl-world" data-world="secret-messages">

This code is meant to keep a message, and make a coded copy of it. It
loses the message. Can you see why, and fix it?

```python exec
id: your-turn-3--secret-messages
message = ["M", "E", "E", "T"]
coded = message
for index in range(len(coded)):
    coded[index] = chr((ord(coded[index]) - ord("A") + 3) % 26 + ord("A"))
print(message)
print(coded)
```

```inputs
message
coded
```

```hint
After `coded = message`, how many lists are there? How could `coded`
start as a separate list with the same letters?
```

```solution
message = ["M", "E", "E", "T"]
coded = message[:]
for index in range(len(coded)):
    coded[index] = chr((ord(coded[index]) - ord("A") + 3) % 26 + ord("A"))
print(message)
print(coded)
---
With `message[:]`, `coded` starts as a new list, so the loop changes only
that one. The message stays `MEET`, and the code is `PHHW`.
```

</div>

<div class="dl-world" data-world="pixel-art">

This code is meant to keep a row of pixels, and make a darker copy of it.
It loses the original. Can you see why, and fix it?

```python exec
id: your-turn-3--pixel-art
row = [200, 150, 100, 50]
darker = row
for index in range(len(darker)):
    darker[index] = darker[index] // 2
print(row)
print(darker)
```

```inputs
row
darker
```

```hint
After `darker = row`, how many lists are there? How could `darker` start
as a separate list with the same pixels?
```

```solution
row = [200, 150, 100, 50]
darker = row[:]
for index in range(len(darker)):
    darker[index] = darker[index] // 2
print(row)
print(darker)
---
With `row[:]`, `darker` starts as a new list, so the loop changes only
that one. A comprehension would do it too, and build the new list as it
goes: `darker = [value // 2 for value in row]`.
```

</div>

## Mathematical sequences as functions

In mathematics, a *sequence* is an ordered collection of terms, which may
continue indefinitely. We can describe a sequence with a function that
takes a position, $n$, and returns the value at that position. The square numbers $1, 4, 9, 16, 25, \ldots$ come from the rule
$f(n) = n^2$. The triangular numbers $1, 3, 6, 10, 15, \ldots$ come from
$f(n) = \frac{n(n+1)}{2}$, which is the same as $\sum_{i=1}^{n} i$, the sum
of the whole numbers from 1 to $n$.

```python exec
id: mathematical-sequences-as-functions-1
def square_number(n):
    return n ** 2

def triangular_number(n):
    return n * (n + 1) // 2

print([square_number(n) for n in range(1, 9)])
print([triangular_number(n) for n in range(1, 9)])
```

### Your turn

Both examples use the same process to collect terms; only the rule
changes. Python lets us pass a function as an argument, so we can separate
those responsibilities. `square_number` refers to the function itself,
whereas `square_number(3)` calls it and produces a value.

Could we define `generate_sequence(rule, n)` to return the first `n`
terms using whichever rule the caller supplies? Once the examples work,
we could invent a third rule and generate its terms without changing
`generate_sequence` at all.

```python exec
id: your-turn-4
def square_number(n):
    return n ** 2

def triangular_number(n):
    return n * (n + 1) // 2

def generate_sequence(rule, n):
    return []
```

```inputs
guess: yes
generate_sequence(square_number, 5)
generate_sequence(triangular_number, 5)
generate_sequence(square_number, 0)     # no terms at all
```

```hint
The terms are at positions 1 to `n`. Inside the function, `rule(i)` is the
term at position `i`. Can a comprehension collect them?
```

```solution
def square_number(n):
    return n ** 2

def triangular_number(n):
    return n * (n + 1) // 2

def generate_sequence(rule, n):
    return [rule(i) for i in range(1, n + 1)]
---
`range(1, n + 1)` starts at position 1 and stops after `n`. With `n` as 0,
the range is empty, and so is the list.
```

## The dot product: lists meet arithmetic

When two lists have the same length, we can pair them, element by
element. The *dot product* of two lists multiplies each pair, and adds up
the results:

$$\vec{a} \cdot \vec{b} = \sum_{i=0}^{n-1} a_i \times b_i$$

So $[1, 2, 3] \cdot [4, 5, 6] = 1 \times 4 + 2 \times 5 + 3 \times 6 = 32$.
A dot product appears whenever some parts count for more than others, as
in a weighted average or a shopping bill, where each price counts as many
times as the quantity bought.

### Your turn

<div class="dl-world" data-world="secret-messages">

A code can catch mistakes as well as hide things. An ISBN-10 book
identifier has ten characters; the last may be X, representing 10.
For a valid identifier, the dot product of its numeric values and the
weights 10 down to 1 is divisible by 11. This checksum detects any
single substitution of one allowed value for another, but cannot detect
every combination of errors. Could we implement `dot_product(a, b)` for
equal-length numeric lists and check 0-306-40615-2?

```python exec
id: your-turn-5--secret-messages
def dot_product(a, b):
    return 0

digits = [0, 3, 0, 6, 4, 0, 6, 1, 5, 2]
weights = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
print(dot_product(digits, weights) % 11)
```

```inputs
guess: yes
dot_product([1, 2, 3], [4, 5, 6])
dot_product(digits, weights)
dot_product([], [])
```

```hint
Loop over every index with `range(len(a))`. At each index, multiply the
two elements, and add the result to a running total.
```

```solution
def dot_product(a, b):
    total = 0
    for index in range(len(a)):
        total = total + a[index] * b[index]
    return total

digits = [0, 3, 0, 6, 4, 0, 6, 1, 5, 2]
weights = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
print(dot_product(digits, weights) % 11)
---
The dot product is 132, which is 11 × 12, so the remainder is 0. Change
one digit, and see the remainder change. What should `dot_product` do when
the two lists have different lengths? This one stops with an `IndexError`
when `b` is shorter, and ignores the extra when it is longer.
[Designing and testing good functions](tutorial:building-reusable-tools)
shows how to make it refuse on purpose.
```

</div>

<div class="dl-world" data-world="pixel-art">

One way to convert RGB colours to grayscale uses the weights 0.299,
0.587 and 0.114 for red, green and blue respectively. This weighted sum
estimates brightness for suitably encoded RGB values. Could we implement
`dot_product(a, b)` for equal-length numeric lists and use it to calculate
the grayscale value of (200, 40, 90)? How would equally strong red and
green inputs compare?

```python exec
id: your-turn-5--pixel-art
def dot_product(a, b):
    return 0

weights = [0.299, 0.587, 0.114]
colour = [200, 40, 90]
print(dot_product(weights, colour))
```

```inputs
guess: yes
dot_product([1, 2, 3], [4, 5, 6])
dot_product(weights, colour)
dot_product(weights, [255, 255, 255])    # white
```

```hint
Loop over every index with `range(len(a))`. At each index, multiply the
two elements, and add the result to a running total.
```

```solution
def dot_product(a, b):
    total = 0
    for index in range(len(a)):
        total = total + a[index] * b[index]
    return total

weights = [0.299, 0.587, 0.114]
colour = [200, 40, 90]
print(dot_product(weights, colour))
---
About 93.54, where a plain average says 110: the red is strong, but red
counts for less than green. The weights add up to 1, so white comes out
at 255. What should `dot_product` do when the two lists have different
lengths? This one stops with an `IndexError` when `b` is shorter, and
ignores the extra when it is longer.
[Designing and testing good functions](tutorial:building-reusable-tools)
shows how to make it refuse on purpose.
```

</div>

## Looking back

As a *program*{.term} grows, the choice between modifying a collection
and creating a new one becomes important. When would sharing a list be
useful? When would an independent copy be necessary? Can you describe
a test that distinguishes those two behaviours?

<div class="dl-world" data-world="secret-messages">

A challenge: writing a message in rows of four letters and reading down
the columns produces a *transposition cipher*. Unlike a Caesar shift,
it changes positions rather than letters. Could we build the columns,
assemble the encoded message and then recover the original? How would
the decoder know the dimensions of the grid? The example is padded to
fill a rectangle; what would we do with a message of a different length?

```python challenge
# Write the message in rows of four, then read it down the columns.
message = "MEETMEATNOONXXXX"
rows = [[letter for letter in message[start:start + 4]]
        for start in range(0, len(message), 4)]
for row in rows:
    print(row)
# Build the columns: column 0 is the first letter of every row.
```

</div>

<div class="dl-world" data-world="pixel-art">

A challenge: a *transpose* exchanges rows and columns, reflecting a
grid across its main diagonal rather than rotating it. Could we build
the columns of the picture below as rows of a new grid? The original
has three rows and four columns. What dimensions should the result have?
A second transpose should recover the original; could we use that
property to test our solution on several rectangular pictures?

```python challenge
# Transpose the picture: rows become columns.
picture = [
    [1, 0, 0, 0],
    [1, 1, 0, 0],
    [1, 1, 1, 0],
]
for row in picture:
    print(row)
# Build the columns: column 0 is the first value of every row.
```

</div>

The next page,
[Looking things up by name](tutorial:looking-things-up-by-name), keeps
values under names of their own choosing, so that we can look one up by its
name.

## Where to read more

These resources explore the ideas here in greater depth, from Python's
object model to the geometry of dot products.

Batchelder, N. (2015). *Facts and myths about Python names and values*.
PyCon 2015. <https://nedbatchelder.com/text/names.html>. This is the
clearest account of two names for one list, with pictures of names and
values, and why a function can change what it was given.

Python Software Foundation. *The Python Tutorial*, sections 5.1.3 and
5.1.4, "List Comprehensions" and "Nested List Comprehensions".
<https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions>.
This is the official reference for comprehensions, including an example
that transposes a grid.

Sanderson, G. (3Blue1Brown) (2016). *Essence of Linear Algebra, Chapter 9:
Dot Products and Duality*. <https://www.youtube.com/watch?v=LyGKycYT2v0>.
This video shows the dot product, which this page treats as arithmetic,
as geometry instead.

argonaut (2022). *Cellular Automata: Life from Simple Rules.*
<https://www.youtube.com/watch?v=wbPgoZ2d0Nw>. This video shows a grid of cells,
where each cell looks at its neighbours to decide what it will be next. The rules of
Conway's Game of Life can be held in a list of lists like the ones on this
page. Seven minutes. The second half is about making it run fast in a game
engine.
