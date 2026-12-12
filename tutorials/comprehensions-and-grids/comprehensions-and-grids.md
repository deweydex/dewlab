---
title: "Comprehensions, grids and aliasing"
year: "2026-2027"
version: 2026.11.30.1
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

In [Lists and looping over them](tutorial:lists-and-sequences), we
built a *list*{.term} of values by appending one at a time. Here are
two ways to collect the squares of the numbers from 1 to 5. The first
uses a *loop*{.term}; the second does something in a single line.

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

Both lists contain the same five numbers in the same order. The
comparison with `==` checks their contents, *element*{.term} by
element, and reports `True`. The shorter expression is a
*comprehension*. We will use comprehensions to construct new collections,
including whole grids, and investigate the difference between two separate
lists with equal contents and two names for the same list.

## Comprehensions: a loop that builds a list

Here are the two versions side by side:

```python
squares = []
for n in range(1, 6):
    squares.append(n * n)

squares = [n * n for n in range(1, 6)]
```

A *list comprehension* describes the elements of a new list. We can
find the same two pieces in both examples:

- `for n in range(1, 6)` supplies the successive values of `n`.
- `n * n` describes what goes into the list for each of those values.

Inside the square brackets, the expression describing the element
comes first. We might read the last line as "a list of n squared,
for each n from 1 to 5".

The source of the values could be a string, a list or another iterable.
In the next cell, each comprehension does something different with
those values. What will each result contain, and how long will it be?

```python exec
id: comprehensions-a-loop-that-builds-a-list-1
words = ["MEET", "ME", "AT", "NOON"]
print([len(word) for word in words])
print([word[0] for word in words])

marks = [35, 90, 85, 60]     # test marks out of 100
print([100 - mark for mark in marks])
```

The first two lists describe different properties of the same words:
their lengths and their initial letters. The third gives the marks
lost out of 100. In all three cases, every input contributes one
element to the result.

### Keeping only some values

Sometimes we want to select a few elements from a collection. The
two comprehensions below include a condition. Which values from the
original collections will be present in their results?

```python exec
id: comprehensions-a-loop-that-builds-a-list-2
marks = [35, 90, 85, 60, 40, 72]
print([mark for mark in marks if mark >= 50])

sentence = "MEET AT NOON"
print([letter for letter in sentence if letter != " "])
```

An `if` after the `for` clause acts as a *filter*, selecting which
inputs contribute an element to the result. We can combine the two ideas
we have met: for instance, we might calculate marks lost, but only
for marks of 50 or more.

What would we put at the beginning of that comprehension, and what
condition would go at the end? A mark of exactly 50 is worth including
in our experiment.

### Inside sum(), max() and join()

We already have functions that work with collections. `sum()` adds
values and `max()` finds the largest. With strings, `join()` combines
pieces of text, using the string before the dot as the separator.

A comprehension can supply the values for these operations. The
first two calls to `sum()` below differ only in their brackets.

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

The first call constructs a list and passes that list to `sum()`.
The second uses a *generator expression*, which produces the values
as they are requested. Both give 307. A generator expression normally
uses parentheses; when it is the sole argument of a *function*{.term}
call, the call's parentheses are sufficient.

The third call uses the same filter but contributes a 1 rather than
the mark itself. Adding the ones counts the matching marks, giving 4.

The two calls to `join()` show another choice. A space between words
produces a sentence; an empty separator between initial letters produces
a new string with no spaces. What would happen if we used a hyphen
as the separator?

### Your turn

<div class="dl-world" data-world="secret-messages">

An *acrostic* hides a message in the first letters of other words.
The list below contains three such words. Our task is to recover
their hidden message as the string `hidden`, using the tools we
have just explored. Once we have a decoder, what message could we
hide for somebody else to find?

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

The numbers in this row represent grayscale pixels. We want to brighten
each by 50, while keeping the result within the eight-bit range from
0 to 255. The list `brighter` should have the same number of pixels as
the original. For a pixel near 255, the smaller of `value + 50` and 255
would be its new value; Python's `min(a, b)` can make that choice.

Which different original values will become the same brightness?
Would we be able to recover the original row from the brighter one?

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

A radio operator uses the numbers 1 to 26 for letters A through Z.
Some of the received numbers are larger than 26. One proposed way
of handling them is to replace any number above 26 with 26. The
cell below offers a place to try that approach and store the result
as `capped`.

What information would this transformation lose? For these positive
inputs, every resulting number represents a letter, but several
different received numbers could now represent the same one.
A decoder that reports an unknown letter might preserve a different
kind of information about the message.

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

How might a grayscale image look on a screen that can display only
two colours? We can choose a threshold: every brightness of 128 or
more becomes `"#"`, and every lower brightness becomes `"."`.
The string `drawn` will contain one character for each input pixel.

Here an expression of the form `value_if_true if condition else
value_if_false` can choose between two values. Placed before the `for` clause of a generator expression, this
conditional expression produces a value for every input, unlike a filter.

The row in the cell will give us one picture. A row containing 127,
128 and 129 would let us investigate exactly where the colour changes.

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

A cinema has four rows, each with five seats. We could represent
every row as a list, using 1 for an occupied seat and 0 for an empty
one. Another list holds the four rows together. The result is a grid,
which is useful for representing tables, game boards and pictures too.

Here we want to find the value of just one seat. The expression uses
two *indexes*{.term}.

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

Reading from left to right, `grid[1]` retrieves the second row,
`[0, 1, 0, 1, 1]`. The next index, `[3]`, retrieves its fourth
element, giving 1. In screen coordinates where x counts across and y
counts down, we would write `grid[y][x]`.

The cinema has more columns than rows, which gives us a useful way
to investigate the order of the indexes. We can retrieve `grid[0][4]`. What happens if
we exchange the indexes, as though x came first?

To display the seats, we can visit each row in turn and build a
line of characters from it. This is the same idea as the *nested
loops*{.term} in [Repeating steps with loops](tutorial:repeating-yourself),
but now the inner loop visits the contents of a row.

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

Imagine a new cinema with no occupied seats. We could make each
row using list repetition: `[0] * 4` produces four zeros. A
comprehension can build each of the rows in turn.

The underscore in the first comprehension below is a variable
name. Programmers often choose it when they need a loop to repeat
but have no use for its successive values.

```python exec
id: a-grid-is-a-list-of-lists-3
size = 3
grid = [[0] * size for _ in range(size)]
print(grid)

times_table = [[row * column for column in range(1, 4)] for row in range(1, 4)]
print(times_table)
print(times_table[1][2])
```

In the first expression, the outer comprehension constructs a row
of zeros three times. If we wanted two rows of five seats instead,
which part of the expression would describe the number of rows,
and which the number of seats in a row?

The multiplication table has a comprehension inside another. For
each value of `row`, the inner comprehension builds a list of the
products with successive column values. The last line retrieves
the third element of the second row: 2 × 3, or 6.

Once we have a grid, a similar expression can transform its values:

```python
bigger = [[value + 1 for value in row] for row in grid]
```

The inner comprehension creates a new row from an existing one.
The outer comprehension collects those new rows. The result is a new grid with the original unchanged.

The same representation will be useful when working with matrices
in [Matrices: adding, scaling and transposing a grid of numbers](tutorial:grid-of-numbers).

### Your turn

<div class="dl-world" data-world="secret-messages">

A *Polybius square* represents letters using pairs of numbers. Here
the alphabet is arranged in five rows and five columns, with I and J
sharing a position. The pairs below identify a word, using row and
column indexes that start at zero.

The result `word` should contain a letter for each pair. The
square also gives us a way to make messages of our own by choosing
a different list of pairs.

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

What if we want to perform arithmetic on the letters in the square?
Our Caesar shift used an alphabet numbered from 0 to 25. Here
`numbers` will represent the same grid, with each letter replaced
by its alphabetical position. For instance, K becomes 10 even
though J has no position of its own in the square.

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

We can describe a picture using the positions of its lit pixels,
rather than writing out the entire grid. The list `lit` contains
pairs of row and column indexes for a small arrowhead. Our task
is to make that picture by changing the corresponding pixels in
the blank grid to 1.

Once we have an approach, a different list of pairs could describe
a picture of our own. We might also investigate what happens when
we light the same pixel twice.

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
row, because the comprehension made each row separately. The next section explores what happens when several rows share the
same list.
```

A different operation creates the negative of a picture: the lit
pixels become dark and the dark pixels become lit. This time
we want a new grid, `negative`, while retaining the original.
How could we check that applying the operation twice recovers the
original picture?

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

So far, our comprehensions have built new lists. What if we already
have a list and want another one with the same contents? Here is
one attempt to make a copy of a shopping list and change its first
item.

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

Both names refer to a single list. We might imagine one box with
two labels: changing its contents through either label changes
what we find through the other. The term for sharing an object in
this way is *aliasing*.

In [Two names, one list](tutorial:two-names-one-list) we can explore
that idea further. Here a *slice*{.term}, `shopping[:]`, creates
a new list holding the same elements. What difference will that
make to the two outputs?

```python exec
id: two-names-for-one-list-2
shopping = ["milk", "eggs", "tea"]
copy = shopping[:]
copy[0] = "bread"
print(shopping)
print(copy)
```

The second list now has a different first element while the original
still contains milk. We have two lists, and the assignment to
`copy[0]` replaces an element in just one.

Numbers and strings are immutable: their contents cannot be changed
in place. Reassigning a name changes which object it refers to.
Assigning to a list element, by contrast, changes the list itself.

### Inside a function

In [Writing your own functions](tutorial:writing-your-own-functions),
we investigated the way arguments are associated with
*parameters*{.term}. Here the argument is a list. The function
has no return statement, yet the caller may see a change.

```python exec
id: two-names-for-one-list-3
def add_ten(numbers):
    for index in range(len(numbers)):
        numbers[index] = numbers[index] + 10

prices = [10, 20, 30]
add_ten(prices)
print(prices)
```

During the call, `numbers` and `prices` refer to the same list.
The function replaces the elements of that list, so the final
output is `[20, 30, 40]`.

A change to the caller's data is a *side effect*. Sometimes that
is what a function is designed to do. At other times, such as
transforming a picture whose original we want to retain, we would
prefer a separate result.

What would a version of `add_ten` look like that returns a new
list? We can test that design by examining both its return value
and the list supplied as its argument.

### The grid that was one row

Earlier, we created blank grids using a comprehension. Another
possibility is to repeat a list of zeros using multiplication.
The following cell makes two grids and changes one element of each.
What do you expect each grid to contain?

```python exec
id: two-names-for-one-list-4
shortcut = [[0] * 3] * 3
shortcut[0][0] = 5
print(shortcut)

grid = [[0] * 3 for _ in range(3)]
grid[0][0] = 5
print(grid)
```

In the first grid, there is a single inner list that appears
three times in the outer list. Changing that inner list is
visible through every reference to it. In the second, the
expression `[0] * 3` is evaluated separately for each row,
producing three independent lists.

Now we can consider two ways of copying the second grid.

- `grid[:]` copies the outer list. The rows themselves are still
  shared. This is called a *shallow copy*.
- `[row[:] for row in grid]` creates a new list for each row as
  well. For this grid of numbers, that gives us independent rows.

If the rows held further mutable objects, those could still be
shared. A useful experiment is to make each kind of copy, change
a cell and inspect the original. Would replacing a whole row
produce the same result as changing an element within it?

### Your turn

<div class="dl-world" data-world="secret-messages">

The following program encodes a message in place, although its
intended purpose is to keep both the original and the encoded
version. The two printed lists will help us investigate why the
original is lost. Our task is to repair the program so that the
message remains available for comparison with its code.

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

Imagine an editor that offers a preview of a darker picture. We
would want the original row to remain available, but this program
changes it. The intended result is a separate list, `darker`,
with half the original brightness of each pixel (rounded down).
How might we repair the existing implementation or approach the
transformation another way?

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
that one. A comprehension can calculate the darker pixels while constructing
a separate list: `darker = [value // 2 for value in row]`.
```

</div>

## Mathematical sequences as functions

Comprehensions give us a way to investigate mathematical patterns.
For instance, we can describe a *sequence* of numbers using a
function of position: the square numbers are given by
$f(n) = n^2$, and the triangular numbers by
$f(n) = \frac{n(n+1)}{2} = \sum_{i=1}^{n} i$.

The two functions below calculate a single term. Their
comprehensions collect the terms at positions 1 through 8.
Can we recognise the two sequences from their output?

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

Both comprehensions do the same kind of work: given a rule and
some positions, they collect the values of the rule at those
positions. We can separate the two responsibilities by passing
a function as an argument to another function.

The name `square_number` refers to a function. The expression
`square_number(3)` calls it and produces a value. In our new
function `generate_sequence(rule, n)`, the parameter `rule`
will refer to whichever function we supply. Our result should
contain its first `n` terms, or an empty list when `n` is zero.

Once that works, we have a tool for investigating any rule of
this kind. What sequence would you like to generate?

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

Suppose we have a list of prices and a list of quantities, in
matching order. To find the cost of the whole purchase, we
multiply each price by its corresponding quantity and add
the products.

The same operation appears in many areas of mathematics and
computing. Given two equally long lists, we call it the *dot
product*:

$$\vec{a} \cdot \vec{b} = \sum_{i=0}^{n-1} a_i \times b_i$$

For example, $[1, 2, 3] \cdot [4, 5, 6]$ means
$1 \times 4 + 2 \times 5 + 3 \times 6 = 32$.

Here are two quite different situations where we might use
the same function.

### Your turn

<div class="dl-world" data-world="secret-messages">

Codes can help us detect errors in data. An ISBN-10 book identifier
has ten characters, with X representing 10 if it occurs at the
last position. A valid ISBN-10 has a useful property: its dot
product with the weights 10 down to 1 is divisible by 11.

Our function `dot_product(a, b)` should work for any two
equally long numeric lists. The supplied calls give us small
examples to check before using it on the identifier
0-306-40615-2.

What happens to the remainder if one digit of that identifier
changes? A checksum detects many errors, but some combinations
of changes can cancel one another. We could investigate that
possibility once our function works.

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
the two lists have different lengths? This implementation raises an `IndexError` when `b` is shorter than `a`,
and ignores extra elements when `b` is longer.
[Designing and testing good functions](tutorial:building-reusable-tools)
explores how a function can deliberately reject unsupported inputs.
```

</div>

<div class="dl-world" data-world="pixel-art">

When we convert a colour picture to grayscale, three colour components
become one value. A common weighted estimate for suitably encoded RGB
values uses the weights 0.299 for red, 0.587 for green and 0.114 for
blue. In this calculation, two colours with the same arithmetic
mean may have different grayscale values.

The operation is a dot product. Our function `dot_product(a, b)`
should calculate it for equally long numeric lists, and we can
use the resulting tool to compare several colours. How might we
choose two colours that have the same arithmetic mean but different
weighted estimates?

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
lengths? This implementation raises an `IndexError` when `b` is shorter than `a`,
and ignores extra elements when `b` is longer.
[Designing and testing good functions](tutorial:building-reusable-tools)
explores how a function can deliberately reject unsupported inputs.
```

</div>

## Looking back

We have worked with two different kinds of transformation: changing
an existing collection, and building a new one from its values.
When designing a *program*{.term}, what information would we want
a function to preserve? Can you think of a situation where we
would want several parts of a program to share one list, and
another where that would cause a problem?

The following challenge brings together indexing, grids and
transformations. The program you develop could become part of
a larger tool of your own.

<div class="dl-world" data-world="secret-messages">

A *transposition cipher* rearranges the letters of a message
rather than changing them. The starter divides a message into
rows of four. Our challenge is to read down those columns to
produce a coded message, and find a way to reverse the operation.

The example contains padding so the rows form a rectangle. How
will the decoder know the number of rows and columns? If the
message has an arbitrary length, how will we distinguish padding
from letters in the original? These questions can become a
second version of the tool.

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

A *transpose* exchanges the rows and columns of a grid. We want
a function that transforms the picture below so that its columns
become rows of a new picture. The original is three rows by
four columns; what shape will the result have?

A second transpose should recover the original, giving us a
way to test our program on pictures of different sizes. A
rotation by 90 degrees is a related but different transformation.
If you want to extend your picture tool, how could you combine
a transpose with another operation to produce a rotation?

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

Our next page,
[Looking things up by name](tutorial:looking-things-up-by-name),
introduces a different way of organising collections. Rather than specifying a position, we can look up a value using a
meaningful key.

## Where to read more

Batchelder, N. (2015). *Facts and myths about Python names and values*.
PyCon 2015. <https://nedbatchelder.com/text/names.html>. The diagrams
of names and objects offer another way of examining the experiments
with lists and function arguments on this page.

Python Software Foundation. *The Python Tutorial*, sections 5.1.3 and
5.1.4, "List Comprehensions" and "Nested List Comprehensions".
<https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions>.
The nested comprehension examples include a grid transpose.

Sanderson, G. (3Blue1Brown) (2016). *Essence of Linear Algebra, Chapter 9:
Dot Products and Duality*. <https://www.youtube.com/watch?v=LyGKycYT2v0>.
This video develops a geometric interpretation of the dot product.

argonaut (2022). *Cellular Automata: Life from Simple Rules.*
<https://www.youtube.com/watch?v=wbPgoZ2d0Nw>. A cellular automaton
generates new grids from rules about neighbouring cells. The grids
we worked with here could represent one. The video is seven minutes
long; its second half considers performance in a game engine.
