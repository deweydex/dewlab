---
title: "Comprehensions, grids and aliasing — Practice"
practice_for: comprehensions-and-grids
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Comprehensions, grids and aliasing — Practice

A comprehension lets us construct a collection by describing its
contents. With nested collections, we also have a choice about
which objects to create and which to share.

The problems below explore both ideas, asking us to examine the
results of a program and any changes to existing objects.

## 1. What each one gives

The following expressions construct, count or combine values.
What result and type would we expect from each?

- (a) `[n * 2 for n in range(4)]`
- (b) `[n for n in range(10) if n % 3 == 0]`
- (c) `[word[0] for word in words]`
- (d) `sum(n for n in range(5))`
- (e) `"".join(str(n) for n in range(5))`
- (f) `[[0] * 2 for _ in range(3)]`

```python exec
id: what-each-one-gives-1
words = ["OTTER", "OWL", "HEDGEHOG", "BAT"]
print([n * 2 for n in range(4)])
```

<details class="dl-answer"><summary>answer</summary>

The results are:

- (a) `[0, 2, 4, 6]`
- (b) `[0, 3, 6, 9]`
- (c) `['O', 'O', 'H', 'B']`
- (d) the integer 10
- (e) the string "01234"
- (f) `[[0, 0], [0, 0], [0, 0]]`

Zero passes the divisibility test in (b). In (e),
the digits are joined as pieces of text, not added
as numbers. The last expression creates a grid of
three separate rows, each containing two elements.

</details>

## 2. There and back

Our next cell contains a *loop*{.term} that collects
the words of at most three letters. We want
`short` to contain the same words, constructed
using a comprehension.

```python exec
id: there-and-back-1
words = ["OTTER", "OWL", "HEDGEHOG", "BAT"]
short_words = []
for word in words:
    if len(word) <= 3:
        short_words.append(word)
print(short_words)

short = []
print(short)
```

```inputs
short
```

```solution
words = ["OTTER", "OWL", "HEDGEHOG", "BAT"]
short_words = []
for word in words:
    if len(word) <= 3:
        short_words.append(word)
print(short_words)

short = [word for word in words if len(word) <= 3]
print(short)
---
The appended value goes at the front, the `for` line next, without its
colon, and the `if` at the end.
```

We can also work in the other direction. How would
we express the calculation
`[len(word) * 10 for word in words]` using an
ordinary loop?

<details class="dl-answer"><summary>answer</summary>

```python
tens = []
for word in words:
    tens.append(len(word) * 10)
```

Both versions produce `[50, 30, 80, 30]`.
Writing the loop and the comprehension gives
us two ways of expressing the relationship
between each original word and its result.

</details>

## 3. Without a list

We have the words `["OTTER", "OWL", "HEDGEHOG", "BAT"]`.
What expressions involving *generator expressions*{.term}
could give us the following pieces of information?

- (a) The number of words with more than three letters.
- (b) A string containing the initial letters of the words.
- (c) The total number of letters in all the words.

<details class="dl-answer"><summary>answer</summary>

```python
sum(1 for word in words if len(word) > 3)     # 2
"".join(word[0] for word in words)            # 'OOHB'
sum(len(word) for word in words)              # 19
```

The first calculation adds one for each qualifying
word. The last adds the lengths themselves.

A generator expression produces values as requested
rather than first constructing an explicit list.
The receiving function determines how those values are used: `sum()`
adds the numbers, while `join()` may collect the strings internally
before producing the joined result.

</details>

## 4. b = a

Two names can refer to the same *list*{.term}.
What effect does adding an element through one
name have on the object accessed through the other?

```python exec
id: b-equals-a-1
a = [1, 2, 3]
b = a
b.append(4)
print(a)
```

```predict
What output do you expect?

- [1, 2, 3]
  - Only `b` was changed.
- [1, 2, 3, 4]
  - `a` and `b` are two names for one list.
```

<details class="dl-answer"><summary>why</summary>

The output is `[1, 2, 3, 4]`. The assignment
to `b` did not create another list. Both names
refer to the same object.

Expressions such as `a[:]` and `list(a)` create
a new outer list. Before appending anything, could
we use `a == b` and `a is b` to distinguish a
new list with equal contents from a shared list?

</details>

## 5. A function that adds

Consider a function that changes the collection
supplied as its argument. What will the caller
observe after the call?

```python exec
id: a-function-that-adds-1
def add_item(items):
    items.append("new")

things = ["a", "b"]
add_item(things)
print(things)
```

```predict
What output do you expect?

- ['a', 'b']
  - What happens inside a function stays inside it.
- ['a', 'b', 'new']
  - `items` and `things` are two names for one list.
```

<details class="dl-answer"><summary>why</summary>

The output is `['a', 'b', 'new']`. The parameter
`items` and the caller's name `things` refer
to the same list. Appending changes that object.

An assignment to the local name would be a
different operation. Could we design a version
that returns a new list and preserves the caller's
original collection?

</details>

## 6. Two rows, one list

Imagine preparing a blank picture by repeating
a row of zeros. The next cell changes what
appears to be just one pixel.

```python exec
id: two-rows-one-list-1
rows = [[0] * 3] * 2
rows[1][0] = 7
print(rows)
```

```predict
What output do you expect?

- [[0, 0, 0], [7, 0, 0]]
  - Only row 1 was changed.
- [[7, 0, 0], [7, 0, 0]]
  - `* 2` put the same row in twice.
```

<details class="dl-answer"><summary>why</summary>

Both rows become `[7, 0, 0]`. The outer list
contains the same inner list twice.

The expression `[[0] * 3 for _ in range(2)]`
evaluates the inner list expression separately
for each row. This creates two independent
rows instead.

We can investigate the difference using
`rows[0] is rows[1]`, before changing a pixel.

</details>

## 7. A copy that is not

A picture editor might need to keep an original
picture alongside a modified one. Our next
attempt begins by copying the outer list.

```python exec
id: a-copy-that-is-not-1
grid = [[0, 0], [0, 0]]
copy = grid[:]
copy[0][0] = 1
print(grid)
```

```predict
What output do you expect?

- [[0, 0], [0, 0]]
  - `grid[:]` made a copy, so `grid` is left alone.
- [[1, 0], [0, 0]]
  - The copy is a new outer list, holding the same rows.
```

<details class="dl-answer"><summary>why</summary>

The original grid becomes `[[1, 0], [0, 0]]`.
The slice created a new outer list, but the
inner lists are still shared.

For a grid of integers, copying each row as well
with `[row[:] for row in grid]` creates a grid
with independent rows.

We could test two kinds of change: modifying
one element inside a row and replacing an entire
row in the outer list. How do the results differ?

</details>

## 8. A times table

We want a grid named `times_table` containing
the products of the integers 1 through 4 with
one another. The first row should contain
`[1, 2, 3, 4]` and the last
`[4, 8, 12, 16]`.

```python exec
id: a-times-table-1
times_table = []
for row in times_table:
    print(row)
```

```inputs
times_table
```

```hint
How could we express the row for 3 as a comprehension? Which part of
that expression would vary from one row of the grid to the next?
```

```solution
times_table = [[row * column for column in range(1, 5)] for row in range(1, 5)]
for row in times_table:
    print(row)
---
The inner comprehension makes one row, and the outer one makes a row for
each number from 1 to 4. Printing one row at a time shows the grid as a
square.
```

What numbers appear along its main diagonal?
Would exchanging the rows and columns change
the grid's contents?

## 9. Working through a grid

<div class="dl-world" data-world="secret-messages">

The Polybius square associates each of its letters
with a pair of positions: a row and a column.
Our function `encode(word, square)` should return
those pairs in the order of the letters in the
word, using indexes that start at zero.

Assume that every letter in the word appears
exactly once in the square.

```python exec
id: in-the-square-1--secret-messages
square = [
    ["A", "B", "C", "D", "E"],
    ["F", "G", "H", "I", "K"],
    ["L", "M", "N", "O", "P"],
    ["Q", "R", "S", "T", "U"],
    ["V", "W", "X", "Y", "Z"],
]

def encode(word, square):
    pairs = []
    return pairs
```

```inputs
guess: yes
encode("HELP", square)
encode("OTTER", square)
encode("", square)
```

```hint
For each letter, look through every row and every column. `enumerate()`
gives the index of each, so when the letter is found, both numbers are to
hand.
```

```hint
after: 12 errors
title: some steps
1. The outer loop picks one `letter` of `word`.
2. For each letter, another loop visits each row of `square`, with its
   `row_number`.
3. For each row, a third loop visits each `entry`, with its
   `column_number`.
4. When `entry == letter`, the pair `[row_number, column_number]` goes into
   `pairs`.

**Think about:** what `pairs` should hold if a letter is not in the square.
```

```solution
title: with what you've met so far
square = [
    ["A", "B", "C", "D", "E"],
    ["F", "G", "H", "I", "K"],
    ["L", "M", "N", "O", "P"],
    ["Q", "R", "S", "T", "U"],
    ["V", "W", "X", "Y", "Z"],
]

def encode(word, square):
    pairs = []
    for letter in word:
        for row_number, row in enumerate(square):
            for column_number, entry in enumerate(row):
                if entry == letter:
                    pairs.append([row_number, column_number])
    return pairs
---
Three loops, one inside the next: each letter, each row, each column.
What result does `encode()` produce for a J, which is absent from the
square? How would we want our function to handle that case?
```

```solution
title: a shorter way you'll meet later
square = [
    ["A", "B", "C", "D", "E"],
    ["F", "G", "H", "I", "K"],
    ["L", "M", "N", "O", "P"],
    ["Q", "R", "S", "T", "U"],
    ["V", "W", "X", "Y", "Z"],
]

def encode(word, square):
    return [[row_number, column_number]
            for letter in word
            for row_number, row in enumerate(square)
            for column_number, entry in enumerate(row)
            if entry == letter]
---
A comprehension may have several `for` lines. They run in the order they are
written, like loops inside each other, and the value at the front is the
`append`.
```

We could use the reverse operation to test our
encoder. What additional rule would a version
supporting the letter J need?

</div>

<div class="dl-world" data-world="pixel-art">

The function `mirror(picture)` should produce
a new grid with each row in reverse order.
The original picture should remain unchanged.

```python exec
id: in-the-square-1--pixel-art
picture = [
    [1, 0, 0, 0],
    [1, 1, 0, 0],
    [1, 1, 1, 0],
]

def mirror(picture):
    return []
```

```inputs
guess: yes
mirror(picture)
mirror([[1, 2, 3]])
mirror([])
```

```hint
For one row, can you build the row backwards, by counting its indexes
down? Then do that for every row, into a new grid.
```

```solution
title: with what you've met so far
picture = [
    [1, 0, 0, 0],
    [1, 1, 0, 0],
    [1, 1, 1, 0],
]

def mirror(picture):
    result = []
    for row in picture:
        backwards = []
        for index in range(len(row) - 1, -1, -1):
            backwards.append(row[index])
        result.append(backwards)
    return result
```

```solution
title: a shorter way you'll meet later
picture = [
    [1, 0, 0, 0],
    [1, 1, 0, 0],
    [1, 1, 1, 0],
]

def mirror(picture):
    return [row[::-1] for row in picture]
---
The slice `row[::-1]` creates a new list, preserving the original row. A version that
reversed each row in place would change the caller's picture too.
```

A rectangular grid helps us distinguish a mirror
from a transpose. We can also check whether
reflecting twice recovers the original contents,
and whether changing a row of the reflected picture
affects the original.

</div>

## 10. Pair by pair

Given two equally long lists, we want `products`
to contain the products of corresponding
*elements*{.term}. For the lists in the example,
the expected result is `[4, 10, 18]`.

```python exec
id: pair-by-pair-1
xs = [1, 2, 3]
ys = [4, 5, 6]

print(products)
```

```inputs
products
```

```solution
title: with what you've met so far
xs = [1, 2, 3]
ys = [4, 5, 6]
products = [xs[index] * ys[index] for index in range(len(xs))]
print(products)
```

```solution
title: a shorter way you'll meet later
xs = [1, 2, 3]
ys = [4, 5, 6]
products = [x * y for x, y in zip(xs, ys)]
print(products)
---
The function `zip()` pairs the first elements, then the second elements,
and so on, stopping at the end of the shorter list. Truncation may suit
some calculations, whereas unequal lengths may indicate an invalid input
in others. The next exercise explores ways of handling that mismatch.
```

The two implementations make different decisions
when the lengths are unequal. What happens when
we make the first list longer than the second?

## 11. Different lengths

A dot product adds the products of corresponding
elements. For two lists of the same length, our
function `dot_product(a, b)` should calculate that
sum.

We also need to decide how to communicate an
unequal pair of lengths to the caller. The examples
include such a pair.

```python exec
id: different-lengths-1
def dot_product(a, b):
    return 0
```

```inputs
guess: yes
dot_product([1, 2, 3], [4, 5, 6])
dot_product([1, 2], [3, 4, 5])
```

```solution
title: with what you've met so far
def dot_product(a, b):
    if len(a) != len(b):
        return None
    total = 0
    for index in range(len(a)):
        total = total + a[index] * b[index]
    return total
---
Here `None` represents an undefined result under our contract. A caller
needs to check for `None` before doing further arithmetic.
```

```solution
title: a shorter way you'll meet later
def dot_product(a, b):
    if len(a) != len(b):
        raise ValueError("dot_product needs two lists of the same length")
    return sum(x * y for x, y in zip(a, b))
---
The `raise` statement reports the invalid input as soon as the function
detects the mismatch.
A caller can handle the exception if appropriate. Both contracts can
be useful, provided callers know what the function promises.
```

Which contract would be more useful if the result
were one of many calculations in a larger program?
An empty pair of lists offers another case to
investigate.

## 12. Triangles make squares

The triangular numbers describe successively
larger triangles of dots. What sequence do we
obtain when we add adjacent triangular numbers?

```python exec
id: triangles-make-squares-1
triangular = [n * (n + 1) // 2 for n in range(1, 9)]
print(triangular)
print([triangular[i] + triangular[i + 1] for i in range(len(triangular) - 1)])
```

<details class="dl-answer"><summary>answer</summary>

The sums are 4, 9, 16, 25, 36 and so on.
A triangular arrangement of dots and another
with one more row fit together into a square.

We can express that relationship algebraically:

$$\frac{n(n+1)}2+\frac{(n+1)(n+2)}2=(n+1)^2.$$

Our numerical experiment gives examples of
the pattern, and the algebra explains why
it holds for every positive integer $n$.

</details>

## 13. The odd numbers

We have a function that generates a sequence
from a rule for its individual terms. We want
`odd(n)` to describe the odd numbers beginning
at 1, so that its fifth term is 9.

```python exec
id: the-odd-numbers-1
def generate_sequence(rule, n):
    return [rule(i) for i in range(1, n + 1)]

def odd(n):
    return 0
```

```inputs
guess: yes
generate_sequence(odd, 5)
sum(generate_sequence(odd, 5))
sum(generate_sequence(odd, 10))
```

```solution
def generate_sequence(rule, n):
    return [rule(i) for i in range(1, n + 1)]

def odd(n):
    return 2 * n - 1
---
The sums are square numbers: the first 5 odd numbers make 25, and the
first 10 make 100. Each odd number adds one more L-shaped layer round a
square.
```

What relationship can we establish between the
number of terms and their sum? Could we explain
it using a picture of successive squares?

## 14. From earlier: where the cut is

The next slice selects part of a word. We can
relate the two boundaries to the positions
between its letters.

```python exec
id: from-earlier-where-the-cut-is-1
word = "ALGORITHMS"
print(word[2:5])
```

```predict
What output do you expect?

- GOR
  - The slice stops before index 5.
- GORI
  - From 2 to 5 is four letters.
- LGOR
  - Counting from 1, index 2 is L.
```

<details class="dl-answer"><summary>why</summary>

The result is "GOR". The slice includes the
characters at indexes 2, 3 and 4. The boundary
at 5 is excluded.

</details>

## 15. From earlier: one name, two places

In our functions tutorial, we investigated local
names. Here the function uses a name also found
outside its body.

```python exec
id: from-earlier-one-name-two-places-1
total = 5

def add_one():
    total = 10
    return total + 1

print(add_one())
print(total)
```

```predict
What will the last line print?

- 5
  - The `total` inside the function is a different variable.
- 10
  - The function set `total` to 10.
- 11
  - The function added one to `total`.
```

<details class="dl-answer"><summary>why</summary>

The final output is 5. The assignment inside
`add_one()` associates a local name with 10,
without changing the association outside
the function.

Compare that with the earlier function that
appended to a shared list. Changing the object
and assigning a name are distinct operations.

</details>

## 16. From earlier: a number that is text

A picture's width is represented by a string.
What does multiplication do to that representation?

```python exec
id: from-earlier-a-number-that-is-text-1
width = "320"
print(width * 2)
```

```predict
What output do you expect?

- 640
  - Two times 320 is 640.
- 320320
  - `*` with a string repeats it.
- An error
  - Text cannot be multiplied.
```

<details class="dl-answer"><summary>why</summary>

The output is "320320": multiplication by an
integer repeats a string. Interpreting the text
as an integer first, using `int(width)`, would
let us calculate twice the width numerically.

</details>
