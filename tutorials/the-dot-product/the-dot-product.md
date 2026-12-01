---
title: "The dot product: multiply in pairs, then add"
year: "2026-2027"
version: 2026.12.01.1
---

# The dot product: multiply in pairs, then add

Suppose we want to combine several numbers from a picture, giving
each number a different influence on the result. If we have a row
of three values and a corresponding row of three *weights*, we can
multiply each value by its weight, then add the products. For
example, the lists `[1, 2, 3]` and `[4, 5, 6]` give

$$1\times4+2\times5+3\times6=32.$$

We call this calculation the *dot product*. The two lists have the
same length, and the result is a single number whose meaning depends
on how we interpret the two lists. Dot products appear throughout
linear algebra, graphics and machine learning; in the next few
tutorials, we will use them to calculate new values from the pixels
of an existing picture.

## The function

In [Repeating steps with loops](tutorial:repeating-yourself), we
developed calculations that accumulate a sum. Our function
`dot(first, second)` will accumulate a sum of products instead,
using the values at the same position in two equally long lists
of numbers. For two empty lists, the sum is zero.

How could we express the calculation so that the same function
works regardless of the length of the lists?

```python exec
id: dot-1
toolkit: yes
expect: dot([1, 2, 3], [4, 5, 6]) == 32 and dot([0.5, 0.5], [10, 20]) == 15 and dot([], []) == 0
def dot(first, second):
    """Multiply the two lists in pairs and add up the products."""
    # Inputs: two lists. What must be true about their lengths?
    # Returns: one number. What type is it?
    # What should the total start at?
    ...
```

```python toolkit-reference
for: dot-1
def dot(first, second):
    total = 0
    for index in range(len(first)):
        total = total + first[index] * second[index]
    return total
```

```hint
after: 3 errors
Work out `dot([1, 2], [3, 4])` on paper: $1 \times 3 + 2 \times 4$.
Which line of your function does each multiplication, and where does the
total collect them?
```

```solution
def dot(first, second):
    total = 0
    for index in range(len(first)):
        total = total + first[index] * second[index]
    return total
---
Each iteration multiplies the values at one position and adds the
product to the running total. Starting with zero also gives us the
empty dot product, whose sum has no terms.

The implementation assumes equal lengths: a shorter second list raises
an `IndexError`, whereas a longer one leaves some values unused. If our
function were used with lists whose lengths had not already been
checked, we could add an explicit check for that assumption.
```

We can also investigate a property of the calculation: exchanging
the two lists should leave the result unchanged for ordinary
integer values. Why would that follow from the way we multiply
corresponding pairs?

## What do the weights do?

The individual numbers in one list can determine which information
we obtain from the other. In the following experiments, the first
list contains our chosen weights. Before running the cell, we can
work out what information each set of weights will give us.

```python exec
id: dot-2
print(dot([1, 2, 3], [4, 5, 6]))        # 4 + 10 + 18
print(dot([1, 0, 0], [7, 8, 9]))        # a 1 picks out one number
print(dot([1, 1, 1], [7, 8, 9]))        # all 1s add the numbers up
print(dot([0.5, 0.5], [10, 20]))        # weights that add to 1 give an average
```

```predict
type: number

What is the last number the cell prints? It is the dot product of `[0.5,
0.5]` with `[10, 20]`.
```

```predict
type: choice

What does the dot product of `[1, 0, 0]` with `[7, 8, 9]` give?

- 0
  - Zeros are in the list, so everything is cancelled.
- 7
  - A 1 picks out one number, and the 0s remove the rest.
- 24
```

With weights of 1, each value contributes to the sum in its
entirety, while a weight of zero removes that value's contribution.
We can therefore select a single value by giving just that position
a weight of 1.

When the weights are non-negative and add up to 1, the result is
a *weighted average*. Equal weights give the ordinary arithmetic
mean; unequal weights give some values more influence than others.
What happens if we allow negative weights? Could a dot product
give us the difference between two values, or tell us whether
neighbouring pixels have the same brightness?

## Looking back

We have one operation that can express several different
calculations, depending on the weights we supply. What weights
would give us the mean of five numbers, and what weights would
give us the difference between the last number and the first?

Our challenge is to develop a function that calculates the mean
of a non-empty list using `dot()`. We would need to construct
the appropriate weights from the length of the list. Could we
compare its result with the averaging function from the
programming tutorials?

```python challenge
# An average, using dot.
numbers = [4, 8, 6, 2]
```

On [A window on a picture](tutorial:a-window-on-a-picture),
we will move a collection of weights across a canvas, using
the same dot product at each position to examine the surrounding
pixels.

## Where to read more

Grant Sanderson (3Blue1Brown) (2016). *Essence of Linear Algebra,
Chapter 9: Dot products and duality.*
<https://www.youtube.com/watch?v=LyGKycYT2v0>. A geometric
interpretation of dot products and their relationship to vectors.
