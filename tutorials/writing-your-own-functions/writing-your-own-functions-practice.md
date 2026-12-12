---
title: "Writing your own functions — Practice"
practice_for: writing-your-own-functions
year: "2026-2027"
version: 2026.11.30.1
worlds:
  secret-messages: Codes and hidden messages, the kind spies and puzzle-setters make.
  pixel-art: Pictures made of small squares, the way a screen draws them.
---

# Writing your own functions — Practice

A function gives a calculation or operation a name. We can call the
same function with different arguments and combine several functions
to make larger calculations.

These problems explore what happens during a call, the
relationship between arguments and results, and ways to
investigate a function independently of a larger program.
The guess column offers space to record expected results.

## 1. Three ways to write wave

Consider the three snippets below. Which ones define a
function? Which ones cause its body to run?

(a)

```python
def wave():
    print("Hi!")
```

(b)

```python
def wave():
    print("Hi!")

wave()
wave()
```

(c)

```python
def wave():
    print("Hi!")

wave
```

<details class="dl-answer"><summary>answer</summary>

The first snippet only defines a function. The second also calls that
function twice, displaying "Hi!" twice.

In the third, the final expression refers to the function
itself. An interactive cell may display a representation such
as `<function wave at 0x...>`, but the body has not run.
The parentheses in the second example make the calls.

</details>

## 2. The wrong number of arguments

This function introduces a pet using two pieces of information.

```python exec
id: defining-and-calling-1
def describe_pet(pet_name, animal):
    print(pet_name + " is a " + animal + ".")

describe_pet("Tom", "cat")
```

What would happen with each of these calls?

- `describe_pet("cat", "Tom")`
- `describe_pet("Tom")`
- `describe_pet("Tom", "cat", "grey")`

<details class="dl-answer"><summary>answer</summary>

The first displays "cat is a Tom." The two positional
arguments are assigned to the *parameters*{.term} in the
order in which they appear.

The remaining calls raise a `TypeError`: one supplies
too few arguments and the other supplies too many.
The exception message gives us information about the
function and its expected arguments.

</details>

## 3. Called too soon

Our next snippet contains a call before the definition.
What will happen in a fresh session?

```python
shout("hello")

def shout(word):
    print(word + "!")
```

<details class="dl-answer"><summary>answer</summary>

The call raises a `NameError` because the name `shout`
has not yet been defined. The top-level statements run
in order.

Moving the definition before the call changes that. In
a shared interactive session, an earlier cell may already
have associated the name with a function. What would
happen if that earlier function had a different body?

</details>

## 4. Countdown

Imagine a game that displays a countdown before a round.
The function `countdown(start)` should display the
integers from a non-negative starting value down through
1, then display "Go!".

```python exec
id: countdown-1
def countdown(start):
    ...

countdown(3)
```

```hint
A step of −1 makes `range()` count downwards. Which exclusive stopping
value gives us a final number of 1? Where should the `Go!` line appear
relative to the loop body?
```

```solution
def countdown(start):
    for n in range(start, 0, -1):
        print(n)
    print("Go!")

countdown(3)
---
The stop value is 0, so the loop reaches 1. If `print("Go!")` lines up
with `print(n)`, it becomes part of the loop, and `Go!` appears after
every number.
```

What should somebody see for a starting value of zero?
That example can help us check where the final message
belongs.

## 5. Is it even

We would like a function that another piece of code
can use to make a decision about an integer.
`is_even(n)` should return a Boolean indicating
whether the integer is even.

```python exec
id: is-it-even-1
def is_even(n):
    ...
```

```inputs
guess: yes
is_even(4)
is_even(7)
is_even(0)
is_even(-2)
```

```solution
def is_even(n):
    return n % 2 == 0
---
The expression `n % 2 == 0` already produces a Boolean, so we can return
the result directly. An `if` with `return True` and `return False` would
express the same decision.
```

Could we use our function to select the even numbers
in a collection? How would we investigate its behaviour
for negative integers?

## 6. Factorial

In our work with loops, we calculated a particular
factorial. Now we want a reusable function,
`factorial(n)`, that returns $n!$ for any non-negative
integer.

```python exec
id: factorial-1
def factorial(n):
    ...
```

```inputs
guess: yes
factorial(5)
factorial(1)
factorial(0)
```

```hint
What initial value suits a product accumulator? The choice also
determines the result when the loop runs zero times.
```

```solution
def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result = result * i
    return result
---
`factorial(0)` gives 1: the loop does not run, and the function returns
the starting value. Mathematicians define $0!$ as 1 too, which is one
reason to start the accumulator at 1.
```

One way to check a new result is to compare it with a
previous one. What relationship should hold between
`factorial(6)` and `factorial(5)`?

## 7. Found, or not found

The function below checks whether a positive integer
has a divisor between 2 and one less than itself.

```python exec
id: found-or-not-found-1
def has_factor(n):
    for d in range(2, n):
        if n % d == 0:
            return True
    return False
```

```inputs
guess: yes
has_factor(9)
has_factor(7)
has_factor(2)
```

How many candidate divisors does the function examine for each input
before returning?

<details class="dl-answer"><summary>why</summary>

For 9, the first two candidates are 2 and 3. The second
is a divisor, so the function returns `True`.

For 7, all five candidates from 2 to 6 fail, so the
function reaches its final return. For 2, the range is
empty and the final return runs immediately.

In both of the latter cases the result is `False`,
although the amount of work differs.

</details>

## 8. One step too far in

A second version of the function has a different
indentation on its final line.

```python exec
id: one-step-too-far-in-1
def has_factor(n):
    for d in range(2, n):
        if n % d == 0:
            return True
        return False
```

```inputs
guess: yes
has_factor(9)
has_factor(15)
has_factor(7)
```

```solution
def has_factor(n):
    for d in range(2, n):
        if n % d == 0:
            return True
    return False
---
Indented inside the loop, `return False` runs on the first number that
does not divide, so 9 looked as if it had no factor after trying only 2.
"Found it" can be answered inside the loop, but "not found" only after the
loop has tried everything.
```

Which example would distinguish these versions?
Can we make an input on which the faulty version
returns neither of the intended Boolean values?

## 9. Half of ten

Our next function performs a calculation and displays
a value. We then store the result of calling the
function.

```python exec
id: half-of-ten-1
def half(n):
    print(n / 2)

result = half(10)
print(result)
```

```predict
type: text

What will the last line print?
```

<details class="dl-answer"><summary>why</summary>

The first output is 5.0, displayed by the function's
body. The second is `None`: reaching the end of the
function without a return statement gives that result
to its caller.

The two outputs tell us about different operations.

</details>

## 10. Print a print

Here one call to `print()` is the argument of another.

```python exec
id: print-a-print-1
print(print("hi"))
```

```predict
type: text

What will the last line print?
```

<details class="dl-answer"><summary>why</summary>

Python evaluates the inner call first, displaying "hi" and returning
`None`. The outer call receives `None` and displays that value.

The result of calling a function and the effect it has
on the output are distinct.

</details>

## 11. Two rooms

A calculation of floor area could become part of a
larger calculation. We want to add the results of
`floor_area(4, 3)` and `floor_area(5, 2)`.

```python exec
id: two-rooms-1
def floor_area(length, width):
    print(length * width)
```

```inputs
guess: yes
floor_area(4, 3) + floor_area(5, 2)
```

```solution
def floor_area(length, width):
    return length * width
---
22. With `print`, each call shows its own area and gives back `None`, and
`None + None` stops with a `TypeError`. A function that returns its answer
can be part of a bigger calculation.
```

What would become possible if we had a collection of
room dimensions rather than just two rooms?

## 12. Which are pure

A *pure function* produces a result determined by its
arguments and has no observable side effects. Consider
the following definitions for ordinary numeric inputs:

- (a) `def double(x): return x * 2`
- (b) `def price_with_tax(price): return price * (1 + tax_rate)`,
  where `tax_rate` is a variable outside the function
- (c) `def roll(): return random.randint(1, 6)`
- (d) `def area(r): return 3.14159 * r * r`

Which ones meet that definition?

<details class="dl-answer"><summary>answer</summary>

For these inputs, (a) and (d) are pure. The result of
(b) depends on a value that may change independently
of its argument. The result of (c) can vary between
calls.

Printing and modifying shared data are examples of
side effects. Such operations are useful in many
programs, but a pure calculation can be investigated
without arranging external state.

Could we redesign the second function so that its
result depends entirely on its *arguments*{.term}?

</details>

## 13. Its own inverse

Some transformations undo themselves when performed
twice. That relationship gives us a property to test.

<div class="dl-world" data-world="secret-messages">

Our function `reverse(message)` should return a
string with its characters in reverse order.

```python exec
id: its-own-inverse-1--secret-messages
def reverse(message):
    ...
```

```inputs
guess: yes
reverse("RETTO")
reverse(reverse("OTTER"))
reverse("")
```

```solution
def reverse(message):
    backwards = ""
    for letter in message:
        backwards = letter + backwards
    return backwards
---
Reversing a message twice recovers the original message. The function
`reverse` is therefore its own inverse. ROT13, a Caesar shift of 13, is another: 13 and 13 make the
whole 26.
```

Can we use the same test for every message of a
collection? An empty string and a palindrome give
us two interesting examples.

</div>

<div class="dl-world" data-world="pixel-art">

A grayscale negative replaces a brightness with
the difference between 255 and that brightness.
We want a function `invert(brightness)` that
performs this calculation.

```python exec
id: its-own-inverse-1--pixel-art
def invert(brightness):
    ...
```

```inputs
guess: yes
invert(0)
invert(200)
invert(invert(200))
```

```solution
def invert(brightness):
    return 255 - brightness
---
Black becomes white, and white black. Inverting twice gives back the
brightness you started with, so `invert` is its own inverse.
```

For integer brightness values, there are just 256
possible inputs. Could we check the inverse property
for every one of them?

</div>

## 14. Outside the domain

The function below calculates the reciprocal of
a number.

```python
def reciprocal(x):
    return 1 / x
```

For real numeric inputs, which value is outside
the *domain*{.term} of this calculation?

<details class="dl-answer"><summary>answer</summary>

Zero has no reciprocal. Calling `reciprocal(0)`
raises a `ZeroDivisionError`.

A function's contract can describe its supported inputs
and the behaviour a caller can expect at their boundaries.
[Designing and testing good functions](tutorial:building-reusable-tools)
will develop that idea.

</details>

## 15. Counting primes

We can combine functions to describe a more
complicated decision. The next cell uses the
earlier factor-checking operation in a function
that identifies prime integers.

```python exec
id: functions-that-use-other-functions-2
def has_factor(n):
    for d in range(2, n):
        if n % d == 0:
            return True
    return False

def is_prime(n):
    if n < 2:
        return False
    return not has_factor(n)

print(is_prime(7), is_prime(9), is_prime(1))
```

What role does the condition involving 2 play?

Now that we have this tool, our task is to count the
primes below 50, storing the result as `count`.

```python exec
id: counting-primes-1
count = 0

print(count)
```

```inputs
count
```

```solution
count = 0
for n in range(1, 50):
    if is_prime(n):
        count = count + 1
print(count)
---
15: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43 and 47. Without
`if n < 2`, `is_prime(1)` would say `True`, because `range(2, 1)` is empty
and `has_factor(1)` finds nothing. But 1 is not a prime.
```

Could we use the same function to examine the gaps
between successive primes rather than count them?

## 16. Distance on a map

Imagine two points on a flat map. We know their
coordinates, $(x_1,y_1)$ and $(x_2,y_2)$, and want
the straight-line distance between them.

We can express this calculation as
`distance(x1, y1, x2, y2)`, using Pythagoras.

```python exec
id: distance-on-a-map-1
def distance(x1, y1, x2, y2):
    ...
```

```inputs
guess: yes
distance(0, 0, 3, 4)
distance(1, 1, 4, 5)
distance(2, 3, 2, 3)      # the same place
```

```solution
def distance(x1, y1, x2, y2):
    across = x2 - x1
    down = y2 - y1
    return (across ** 2 + down ** 2) ** 0.5
---
The names `across` and `down` describe the coordinate differences,
helping us recognise Pythagoras's theorem in the final expression.
```

What properties should hold if we exchange the
two points, or move both points the same distance
in the same direction?

## 17. Two answers at once

We have used integer division and remainder together
in several calculations. Our function
`divide_with_remainder(a, b)` should return both
values, for a non-negative integer `a` and a
positive integer `b`.

```python exec
id: two-answers-at-once-1
def divide_with_remainder(a, b):
    ...
```

```inputs
guess: yes
divide_with_remainder(17, 5)
divide_with_remainder(5, 17)
```

```solution
def divide_with_remainder(a, b):
    return a // b, a % b
---
A comma between the two values returns both. The caller can keep them
under two names at once: `times, left_over = divide_with_remainder(17, 5)`.
Python's own `divmod(17, 5)` does the same job.
```

How could a caller use those two values to check
the calculation?

## 18. A count inside and outside

Two parts of this program use the same name.
What will happen to the value associated with
the name outside the function?

```python exec
id: scope-1
count = 0

def bump():
    count = 10          # a new, local count
    return count

print(bump(), count)
```

```predict
type: text

What output do you expect?
```

<details class="dl-answer"><summary>why</summary>

The output is `10 0`. The assignment inside `bump()` introduces a local name and leaves the
global binding unchanged.

The caller can use the returned value to make
a change of its own. Later we will examine
another possibility: modifying a mutable object
that both parts of the program can access.

</details>

## 19. One works, one does not

Consider two functions that refer to names
also found outside their bodies.

```python
greeting = "Hello"

def greet(name):
    return greeting + ", " + name

print(greet("Ada"))
```

```python
total = 0

def add(n):
    total = total + n

add(5)
```

Why does one run successfully while the other
raises an exception?

<details class="dl-answer"><summary>answer</summary>

The greeting is displayed successfully. In the
second example, the assignment to `total` causes
Python to treat it as a local name throughout
the function, unless declared otherwise. When
evaluating the right-hand side, Python finds
that the local name has no value and raises an
`UnboundLocalError`.

We could instead make the old total an argument
and return the updated value:

`def add(total, n): return total + n`

The caller could then use
`total = add(total, 5)`. We can trace the
relationships between the names before and
after each call.

</details>

## 20. From earlier: how many times round

The following loop uses integer division to
make successive values smaller. What determines
the number of iterations?

```python exec
id: from-earlier-how-many-times-1
x = 100
steps = 0
while x > 1:
    x = x // 3
    steps = steps + 1
print(steps)
```

```predict
type: number

What output do you expect?
```

<details class="dl-answer"><summary>why</summary>

The successive values are 33, 11, 3 and 1.
The loop therefore runs four times.

</details>

## 21. From earlier: the biggest first

The program below classifies scores. Which
result would it select for 95?

```python
if score >= 60:
    result = "pass"
elif score >= 90:
    result = "distinction"
```

<details class="dl-answer"><summary>answer</summary>

The first condition is true, so the result
is "pass". The second condition is not
evaluated.

To distinguish the two categories with these
comparisons, we could test the higher threshold
first. We would also need to consider scores
below both thresholds.

</details>

## 22. From earlier: two decimal places

What string does the expression
`f"{2 / 3:.2f}"` produce? Does formatting
the result change the value of the underlying
number?

<details class="dl-answer"><summary>answer</summary>

The string is "0.67". Formatting changes the representation for display,
while the stored floating-point approximation to two thirds remains
unchanged.

</details>
