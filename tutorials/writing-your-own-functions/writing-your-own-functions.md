---
title: "Writing your own functions"
year: "2026-2027"
version: 2026.12.16.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
covers:
  defining-a-function:
    covers: [PDP-LO8]
  giving-a-value-back-return:
    covers: [PDP-LO8]
  return-or-print:
    covers: [PDP-LO8]
  functions-as-input-output-machines:
    covers: [MIT-6.2]
    touches: [MIT-3.1]
  functions-that-use-other-functions:
    covers: [PDP-LO8]
  scope-where-variables-live:
    covers: [PDP-LO8]
---

# Writing your own functions

Suppose we want to reuse a welcome message in several parts of a
*program*{.term}. The next cell describes the message using a new Python
keyword, `def`. What do you expect to appear when the cell runs?

```python exec
id: defining-a-function-1
def welcome():
    print("Welcome to the lab")
```

```predict
What will appear under the cell?

- Welcome to the lab
  - The `print` line is indented under `def`. When will Python run it?
- Nothing
  - `def` gives the steps a name. It does not run them.
- welcome
  - `welcome` is the name we’ve given the function. Which line asks
    Python to display anything?
```

The cell defines a *function*{.term} called `welcome`. Python now knows
which steps belong to that function, but its body has yet to run. We
*call* the function by writing its name followed by parentheses. How
many times will the message appear when we run the next cell?

```python exec
id: defining-a-function-2
welcome()
welcome()
```

We've already used several of Python's built-in tools, including
`print()`, `int()`, `len()` and `range()`. Now we can create tools of our
own. A function can give a useful piece of code a name, accept values to
work with and return a result that other parts of a program can use.

## Defining a function

Our two calls to `welcome()` produced the same message. What if we
wanted to greet a different person each time? In the next cell, each
call to `greet` supplies a name.

```python exec
id: functions-reusable-algorithms-1
def greet(name):
    print("Hello, " + name + "!")

greet("Ada")
greet("Grace")
greet("Alan")
```

What would a fourth call using your own name look like in the cell above?
How many lines of output would we expect if we added another call but left
the definition unchanged?

<details class="dl-answer"><summary>What each line does</summary>

- `def greet(name):` defines a function called `greet`. The line ends with
  a colon, like an `if` or a `for` line. Nothing is printed yet.
- The indented `print` line runs on each function call, rather than
  during the definition.
- `greet("Ada")` calls the function. Python puts `"Ada"` into `name`, and
  runs the indented line.

</details>

A *parameter*, such as `name` in our example, is a name that receives a
value when we call the function. The indented code beneath `def` forms the *function body*.
In a call such as `greet("Ada")`, `"Ada"` is the *argument*, the actual
value associated with the parameter for that call.

A function can accept several parameters, separated by commas. In the
next example, each call supplies two positional arguments. What happens
when those arguments appear in the opposite order?

```python exec
id: defining-a-function-3
def describe_pet(pet_name, animal):
    print(pet_name + " is a " + animal + ".")

describe_pet("Rex", "dog")
describe_pet("dog", "Rex")
```

```predict
type: text

What will the last line print?
```

Python matches positional arguments to parameters in order. The first
argument is associated with `pet_name` and the second with `animal`.
Reversing them in the second call therefore produces `dog is a Rex.`
The parameter names communicate meaning to us as programmers; the
positions determine which value each receives.

### Your turn

<div class="dl-world" data-world="secret-messages">

A Caesar shift of 3 moves each letter three places along the alphabet.
A becomes D. Near the end we wrap back to the start, so Z becomes C.

Could we write a function called `print_code_table(shift)` that works
for any shift? We’d like one line for each letter of the alphabet,
with the original letter and its coded partner side by side.

The cell below gives us space to define the function and compare two
calls, using shifts of 3 and 13. What would happen if the shift were 26?

```python exec
id: your-turn-1--secret-messages
# Your print_code_table function

# Call it with 3, then 13
```

```hint
In the Secret messages version of
[Repeating steps with loops](tutorial:repeating-yourself), a loop
prints a table for a shift of 3. Where in that loop could we use
`shift` in place of `3`?
```

```solution
def print_code_table(shift):
    for position in range(26):
        letter = chr(position + ord("A"))
        moved = chr((position + shift) % 26 + ord("A"))
        print(letter, moved)

print_code_table(3)
print_code_table(13)
---
The 3 became the parameter `shift`, so one function prints the table for
any shift.
```

</div>

<div class="dl-world" data-world="pixel-art">

A square pattern is useful at several sizes. In the cell below, could
we write a function `draw_square(size)` that displays a square of `#`,
with `size` rows and `size` characters on each row? Calls with 3 and 5
give us two examples to compare. How many lit pixels would each square
contain?

```python exec
id: your-turn-1--pixel-art
# Your draw_square function

# Call it with 3, then 5
```

```hint
One loop, `size` times round, printing a row. `"#" * size` is a row.
```

```solution
def draw_square(size):
    for row in range(size):
        print("#" * size)

draw_square(3)
draw_square(5)
---
Everything that changes from one square to the next is the parameter,
`size`.
```

</div>

## Giving a value back: return

So far, our functions have displayed messages or pictures. A function
can also *return* a value, making its result available to the code that
called it. In the following example, `square` returns the result of a
calculation.

```python exec
id: functions-reusable-algorithms-2
def square(n):
    return n ** 2

result = square(7)
print(result)
print(square(12))
```

The expression `square(7)` evaluates to 49, just as `int("42")` evaluates
to 42. We can associate that result with a name, display it, or use it in
a larger expression. What value would `square(7) + square(12)` give?

When Python reaches a `return`, that particular function call ends and
control passes back to the caller. The next cell has two possible return
paths. Which one do you expect each of the three calls to take?

```python exec
id: giving-a-value-back-1
def larger(a, b):
    if a > b:
        return a
    return b

print(larger(3, 8))
print(larger(10, 2))
print(larger(5, 5))
```

For `larger(10, 2)`, `a > b` is `True`, so the function returns 10 and
stops. The same comparison is `False` for `larger(5, 5)`, so execution
continues to the last line and the function returns `b`, which is 5.

### Your turn

The example calls below serve as test cases for your function. We can
record our expected results in the prediction column and compare them
with the actual results of our code. A useful test set includes ordinary
inputs as well as cases where the behaviour might differ.

<div class="dl-world" data-world="secret-messages">

Our goal in the cell below is to create `encode(message, shift)`, a tool
that other programs can use. For messages consisting of English capital
letters, spaces and punctuation, its returned string should follow two
rules:

- Each letter from A to Z moves `shift` places along the alphabet, wrapping
  round after Z.
- Every space or punctuation mark stays in its original position.

Why might the empty message and a message containing Z be especially
useful test cases?

```python exec
id: your-turn-2--secret-messages
def encode(message, shift):
    ...
```

```inputs
guess: yes
encode("HELLO", 3)
encode("ZOO", 1)
encode("HI THERE", 13)    # with a space
encode("", 5)             # an empty message
```

```hint
What does `encode("HELLO", 3)` have to give back? Which part of that do you
already know how to build, one letter at a time?
```

```hint
after: 12 errors
title: some steps
Start with an empty accumulator, `coded = ""`. Loop over the message, one
character at a time. A capital gets the shift; anything else is added as it
is. The function returns `coded` at the end.
```

```solution
def encode(message, shift):
    coded = ""
    for character in message:
        if character.isupper():
            position = ord(character) - ord("A")
            coded = coded + chr((position + shift) % 26 + ord("A"))
        else:
            coded = coded + character
    return coded
---
Every piece of this is from an earlier page: the shift, the `if`, the loop,
the accumulator. The function gives them one name.
```

</div>

<div class="dl-world" data-world="pixel-art">

A checkerboard can be described by a rule for any integer coordinates:
`#` where the column and row add up to an even number, and `.` where
they add up to an odd number. Could we express that rule as a function
`checker(x, y)` returning a single character? The cases below include a
negative coordinate. Does the pattern extend beyond the visible picture?

```python exec
id: your-turn-2--pixel-art
def checker(x, y):
    ...
```

```inputs
guess: yes
checker(0, 0)
checker(1, 0)
checker(3, 5)
checker(-1, 0)     # a column off the left edge
```

```hint
`(x + y) % 2` is 0 when the sum is even. Which pixel goes with which?
```

```solution
def checker(x, y):
    if (x + y) % 2 == 0:
        return "#"
    return "."
---
The return value describes one pixel. Another function can use that value
to build a whole picture, as we will explore in a later section.
```

</div>

## Return or print?

What should a function do with the result of a calculation? Perhaps we
want to display the value immediately, or perhaps another part of our
program needs the value for a further calculation. The next cell defines
two functions that both double a number but handle their results
differently.

```python exec
id: return-or-print-1
def double_and_return(n):
    return n * 2

def double_and_print(n):
    print(n * 2)

double_and_return(5)
double_and_print(5)
```

```predict
type: text

What output do you expect beneath the cell? There is space to record
each expected line, or "nothing" if you expect no output.
```

Only the second call displays a line. The expression
`double_and_return(5)` produces the value 10, which the caller discards.
The call to `double_and_print(5)` displays 10 as part of its own body.
A displayed value and a returned value serve different purposes.

In the next cell, we associate the result of each call with a name.
What do you expect `a` and `b` to refer to? Which one can we use in a
further calculation?

```python exec
id: return-or-print-2
a = double_and_print(5)
b = double_and_return(5)
print("a is", a)
print("b is", b)
print("b + 1 is", b + 1)
```

Calling `double_and_print(5)` displays 10. The function then reaches the
end of its body and returns `None`, a special Python value representing
the absence of a result. Consequently, `a` refers to `None`, whereas `b`
refers to the integer 10.

| | `print` inside the function | `return` inside the function |
|---|---|---|
| Who sees the value? | a person, on the screen | the code that called the function |
| Can the caller store or calculate with the value? | no | yes |
| What does the call return? | `None` | the value |

Returning a value gives the calling code several possibilities: displaying
the result, storing the result under a name or using the value in another
calculation. A function designed
specifically to display information may reasonably use `print()` instead.
Some functions even do both, though separating calculation from display
often makes our code easier to reuse.

### Your turn

The next cell brings the two ideas together. What does `add_postage(20)`
display, and what value does it return to the multiplication expression?
After investigating the original behaviour, our goal is to make
`add_postage` usable in calculations so that the final line displays 48.

```python exec
id: your-turn-4
def add_postage(price):
    print(price + 4)

total = add_postage(20) * 2
print(total)
```

```predict
type: choice

What will the cell do?

- It prints 48
  - Postage of 4 makes 24, and doubling 24 gives 48.
- It prints 24, then 48
  - The function shows its own 24, and then the last line shows the doubled total.
- It prints 24, then stops with an error
  - The function shows its 24 itself. After that, `total` needs a value from the call.
- It stops with an error before it prints anything
  - Python may find the problem before the function shows anything.
```

```inputs
total
```

```hint
What does `add_postage(20)` give back? Can `None` be multiplied by 2?
```

```solution
def add_postage(price):
    return price + 4

total = add_postage(20) * 2
print(total)
---
With `print`, the function showed 24 and gave back `None`, so `None * 2`
stopped with a `TypeError`. With `return`, the call stands for 24, and the
last line can use it.
```

## Functions as input-output machines

In mathematics, a function associates each input in its domain with
*exactly one output*. For example, $f(x) = x^2$ gives 9 for both 3 and −3.
Different inputs can share an output, but the same input always has the
same output. Our Python functions `square` and `larger` behave this way
for ordinary real numeric inputs.

A Python function can also depend on information beyond its arguments.
In the next cell, the two calls both use a price of 50. What else might
influence their results?

```python exec
id: functions-as-input-output-machines-1
discount_rate = 0.10

def with_discount(price):
    return price - price * discount_rate

print(with_discount(50))
discount_rate = 0.25
print(with_discount(50))
```

The same argument, 50, produces 45.0 and then 37.5. The calculation also
reads `discount_rate`, a *variable*{.term} outside the function. Its
changing value explains the different results.

A *pure function* depends only on its inputs for its result and has no
side effects (changes to the outside world, such as modifying a shared
list or printing). Passing the rate as a second parameter would make
this calculation independent of the global variable. How could we
rewrite the definition and both calls in the cell above to achieve that?
Can we reproduce the two original results using the new function?

The set of allowed inputs to a mathematical function is its *domain*.
For real-valued squaring, any real number is an appropriate input; for
$f(x) = 1/x$, zero is excluded. A Python function also has assumptions
about its arguments. What should our discount function do with a rate of
0, 1 or 1.5? Deciding which inputs make sense is part of designing a
function, not just testing its syntax.

### Your turn

Some functions have an *inverse*: a function that recovers the original
input from the output. For example, on non-negative real numbers, taking
the square root undoes squaring. The two worlds below offer operations
whose inverses we can investigate.

<div class="dl-world" data-world="secret-messages">

A cipher is useful only if its intended recipient can recover the
message. For the alphabet and messages we've been working with, could
we define `decode(message, shift)` as the inverse of `encode`? The goal
is to reuse `encode` rather than reproduce its loop.

One test case below encodes a word and then decodes it. How could we
choose additional messages and shifts to investigate whether we always
recover the original?

```python exec
id: your-turn-5--secret-messages
def decode(message, shift):
    ...
```

```inputs
guess: yes
decode("KHOOR", 3)
decode(encode("OTTER", 5), 5)
decode("URYYB", 13)
```

```hint
Moving back 3 places is the same as moving forward by how many? What does
`encode` do when you give it a negative shift?
```

```solution
def encode(message, shift):
    coded = ""
    for character in message:
        if character.isupper():
            position = ord(character) - ord("A")
            coded = coded + chr((position + shift) % 26 + ord("A"))
        else:
            coded = coded + character
    return coded

def decode(message, shift):
    return encode(message, -shift)
---
`decode` is one line, because `encode` already does the work. (The solution includes a definition of `encode`, so the example can
run independently.) And
`decode(encode("OTTER", 5), 5)` gives back `OTTER`: the inverse undoes
the function.
```

</div>

<div class="dl-world" data-world="pixel-art">

When we mirror a picture left to right, column 0 goes to the last
column, and the last goes to column 0. For a picture `width` pixels wide,
can you write `mirror(x, width)`, which returns the column that `x` moves
to? The third case below mirrors a column twice. Which column would you
expect as the result?

```python exec
id: your-turn-5--pixel-art
def mirror(x, width):
    ...
```

```inputs
guess: yes
mirror(0, 8)
mirror(7, 8)
mirror(mirror(3, 8), 8)
```

```hint
In a picture 8 wide, the columns are 0 to 7. Column 0 goes to 7, and
column 1 to 6. What do the two numbers in each pair add up to?
```

```solution
def mirror(x, width):
    return width - 1 - x
---
Mirroring twice puts every column back where it was, so `mirror` is its
own inverse: `mirror(mirror(3, 8), 8)` is 3 again.
```

</div>

## Functions that use other functions

A function can call another function inside its own body. How many times
does `sum_of_squares` call `square`?

```python exec
id: functions-that-use-other-functions-1
def square(n):
    return n ** 2

def sum_of_squares(a, b):
    return square(a) + square(b)

def hypotenuse(a, b):
    return sum_of_squares(a, b) ** 0.5

print(sum_of_squares(3, 4))
print(hypotenuse(3, 4))
```

`sum_of_squares` calls `square` twice. `hypotenuse` then uses
`sum_of_squares`, and takes the square root with `** 0.5`. This is
Pythagoras' theorem. In a triangle with a square corner and sides 3 and 4,
the longest side is 5.

Each function has a separate responsibility. We can test `square` first,
then check that `sum_of_squares` combines its results correctly, and
finally examine `hypotenuse`. If the error lies in a shared function,
correcting it can fix every caller that depends on that behaviour.

Consider a failing test for `hypotenuse(3, 4)`. Which smaller tests would
help us identify the source of the problem?

### Your turn

<div class="dl-world" data-world="secret-messages">

A code-breaker can search all 26 possible shifts. In the next cell,
`try_every_shift(message)` will combine our earlier decoding function
with a loop. The result should be a string containing 26 lines, each
with a shift followed by a space and its candidate decoded message.
The escape sequence `"\n"` represents a new line within a string.

Which candidate makes sense for `"WKLV LV D VHFUHW"`? Could a shorter
message such as `"AB"` have several plausible decodings?

```python exec
id: your-turn-7--secret-messages
def try_every_shift(message):
    ...

print(try_every_shift("WKLV LV D VHFUHW"))
```

```inputs
try_every_shift("AB")
try_every_shift("")     # an empty message
```

```hint
An accumulator, `attempts = ""`. One loop over the shifts 0 to 25. For each
shift, add the shift, a space, `decode(message, shift)` and `"\n"`. The
shift is a number, so `str(shift)` turns it into text.
```

```solution
def encode(message, shift):
    coded = ""
    for character in message:
        if character.isupper():
            position = ord(character) - ord("A")
            coded = coded + chr((position + shift) % 26 + ord("A"))
        else:
            coded = coded + character
    return coded

def decode(message, shift):
    return encode(message, -shift)

def try_every_shift(message):
    attempts = ""
    for shift in range(26):
        attempts = attempts + str(shift) + " " + decode(message, shift) + "\n"
    return attempts

print(try_every_shift("WKLV LV D VHFUHW"))
---
One line of the 26 reads as English: shift 3, `THIS IS A SECRET`. The
function returns the lines instead of printing them, so a caller can print
them, search them, or pick one. `decode` and `encode` do the rest.
```

</div>

<div class="dl-world" data-world="pixel-art">

Our `checker` function decides the value of a single pixel. Could we
use it to build `draw_checkerboard(width, height)` in the cell below?
The result should be one string with `height` rows, each containing
`width` pixels and ending with `"\n"` (a new line).

A rectangular checkerboard is a useful test: how would we notice if our
program accidentally used `width` for both dimensions?

```python exec
id: your-turn-7--pixel-art
def draw_checkerboard(width, height):
    ...

print(draw_checkerboard(8, 4))
```

```inputs
draw_checkerboard(4, 2)
draw_checkerboard(1, 1)
```

```hint
An accumulator, `picture = ""`. One loop for the rows, and inside it one
for the columns, adding `checker(x, y)` for each pixel. After each row,
add `"\n"`.
```

```solution
def checker(x, y):
    if (x + y) % 2 == 0:
        return "#"
    return "."

def draw_checkerboard(width, height):
    picture = ""
    for y in range(height):
        for x in range(width):
            picture = picture + checker(x, y)
        picture = picture + "\n"
    return picture

print(draw_checkerboard(8, 4))
---
The function returns a string representing the picture, leaving the
calling code free to display, store or transform the result. `checker`
determines each pixel, while `draw_checkerboard` assembles the rows.
```

</div>

## Scope: where variables live

A name's *scope* determines where in our code we can refer to it directly.
A name assigned inside a function normally has *local scope*, with a
separate local binding for each call.

The last line of the next cell is a *comment*{.term}, so Python skips the
line. What would happen if we removed the comment marker?

```python exec
id: scope-where-variables-live-1
def calculate_area(radius):
    pi = 3.14159
    area = pi * radius ** 2
    return area

result = calculate_area(5)
print(result)

# What happens if this line runs? Delete the # at its start to find out.
# print(area)
```

We can investigate the prediction by removing the `#` at the start of
the final line in the cell above. In this example Python raises a
`NameError`, because `area` is local to `calculate_area`. The returned
number, however, is available outside the function through `result`.

Local scope gives functions separate workspaces. We can use the same
name for unrelated local values in different functions. Parameters are
local too: the name `radius` in this example belongs to `calculate_area`.

A name assigned at the top level of a module has *global scope* within
that module. A function can read that name when it is not shadowed by a
local name. Earlier, `discount_rate` was an example of a global variable.
Using parameters for the values a calculation needs makes its dependencies
clear and can help us test or reuse the function independently.

What happens when a function assigns a value to a local name with the
same spelling as a global name? What do you think this cell prints?

```python exec
id: scope-where-variables-live-2
count = 0

def set_count():
    count = 10
    print("inside:", count)

set_count()
print("outside:", count)
```

The assignment `count = 10` creates a local binding, which shadows the
global name within this function. The global `count` still refers to 0.
Python has mechanisms for assigning to outer names and changing shared
objects, but in this example we can make the flow of values explicit:
a function could return a new count, and the caller could store that
result with `count = new_count()`.

### Your turn

We can design our own experiment with three separate bindings called
`total`. The first cell is for two functions, each using a local `total`
for a different calculation. One might sum the integers from 1 to `n`;
another might calculate the sum of three prices.

The second cell is for testing our predictions:

1. A global assignment of `total = 1000` establishes a starting value.
2. Calls to both functions let us observe their individual results.
3. Displaying the global `total` lets us see whether either call changed
the global binding.

What results would convince us that the three names refer to independent
values?

```python exec
id: your-turn-9
# Two functions that both use 'total' inside them
```

```python exec
id: your-turn-10
# Call both, then print the global total
```

## Looking back

How does returning a value help us investigate a function? Think of the
comparison tables on this page. Could those tables compare the returned
values with our expectations if the function only displayed its answer?

<div class="dl-world" data-world="secret-messages">

A challenge: our search produces 26 candidates, and so far a person
chooses which one makes sense. Can we use the frequency of E to rank the
candidates automatically? The starting point below suggests keeping the
shift with the highest count of E's.

Once we have a working program, we can encrypt messages of our own with
known shifts and investigate whether our decoder recovers the originals. What happens for a very
short message or an English sentence with no E's? Could two candidates
have the same score? A frequency-based method is a heuristic: a useful
guess, rather than a guarantee of the correct answer.

```python challenge
# Which shift gives the decoding with the most E's?
def encode(message, shift):
    coded = ""
    for character in message:
        if character.isupper():
            coded = coded + chr((ord(character) - ord("A") + shift) % 26 + ord("A"))
        else:
            coded = coded + character
    return coded

message = "WKH HDJOH KDV ODQGHG DW WKUHH"
best_shift = 0
# Try every shift, count the E's, and keep the best.
print(best_shift, encode(message, -best_shift))
```

</div>

<div class="dl-world" data-world="pixel-art">

A challenge: could the same drawing function generate several different
patterns? In the cell below, `draw_picture` delegates the decision about
each pixel to `pixel_at`. One possible design is a border, with `#` on
the edge and `.` inside.

How would you test that rule on a picture only one pixel wide, or one
with different width and height? Once the border works, you could invent
a different rule for `pixel_at` while keeping the drawing function intact.

```python challenge
# Draw a border: "#" on the edge of the picture, "." inside.
def pixel_at(x, y, width, height):
    return "."

def draw_picture(width, height):
    picture = ""
    for y in range(height):
        for x in range(width):
            picture = picture + pixel_at(x, y, width, height)
        picture = picture + "\n"
    return picture

print(draw_picture(8, 5))
```

</div>

As our programs grow, functions allow us to separate responsibilities,
test pieces independently and combine them into larger solutions. This
approach is an important part of *modular programming*. Next,
[Lists and looping over them](tutorial:lists-and-sequences) keeps
many values together, and our functions start to work on whole lists.

## Where to read more

Python Software Foundation. *The Python Tutorial — Defining Functions.*
<https://docs.python.org/3/tutorial/controlflow.html#defining-functions>.
The official reference covers `def`, `return`, parameters and further
possibilities such as default parameter values.

Downey, A. B. (2015). *Think Python: How to Think Like a Computer Scientist*
(2nd ed.). Green Tea Press. Free at <https://greenteapress.com/wp/think-python-2e/>.
Chapter 3 covers defining and calling functions, and chapter 6 covers
functions that return a value, at greater length than this page.

CrashCourse (2017). *Programming Basics: Statements & Functions: Crash
Course Computer Science #12.*
<https://www.youtube.com/watch?v=l26oaHV7D40>. This video explains
statements, then functions that return a value, in a small game. About eleven minutes.
