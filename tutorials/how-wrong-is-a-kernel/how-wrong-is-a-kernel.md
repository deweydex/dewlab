---
title: "How wrong is a kernel? Scoring a guess"
year: "2026-2027"
version: 2026.12.01.1
---

# How wrong is a kernel? Scoring a guess

So far, we have chosen a kernel by considering the mathematical
properties of its weights and the effect we want them to have.
Suppose we reverse that process: given a picture and a desired
result, could we develop a method that finds suitable weights
for us?

![The practice picture's up and down edges, as black bars on each side of the large block.](the-mystery-result.png)

![A grey version of the practice picture's edges, with bars at the sides of the large block but also faint marks in the middle.](the-best-guess.png)

The second picture was made using a kernel selected from a
thousand random candidates. To understand how we might select
such a kernel, we first need a way to measure the difference
between its output and the desired result.

## A score for a guess

Imagine two canvases of the same size, with a value at each
position describing the response of a kernel. We could subtract
each desired value from the corresponding value in our guess
and add up those differences. Would that sum necessarily tell
us how far apart the pictures are? Consider two differences
of 3 and -3.

Squaring each difference before adding prevents the signs
from cancelling. Dividing by the number of positions gives
us the *mean squared error*. For canvases $A$ and $B$ of
height $h$ and width $w$, we can write the calculation as

$$\frac{1}{hw}\sum_{r=0}^{h-1}\sum_{c=0}^{w-1}(A_{r,c}-B_{r,c})^2.$$

Our function `score(first, second)` should calculate this
quantity for two non-empty rectangular canvases of the same
size. What score would we expect if every corresponding pair
of numbers agreed?

```python exec
id: score-1
toolkit: yes
expect: score([[1, 2]], [[1, 4]]) == 2 and score([[1]], [[1]]) == 0
def score(first, second):
    """The average of the squared difference at every square of two canvases of the same size. 0 means they match exactly."""
    # Inputs: two canvases of the same size. Returns: one number. What type is it?
    # In words: the average of the squared difference at every square.
    # Why do we square the difference? What is the score of two canvases that match exactly?
    ...
```

```python toolkit-reference
for: score-1
def score(first, second):
    total = 0
    for row in range(len(first)):
        for column in range(len(first[0])):
            difference = first[row][column] - second[row][column]
            total = total + difference * difference
    return total / (len(first) * len(first[0]))        # the average squared difference
```

```hint
after: 3 errors
For `[[1, 2]]` and `[[1, 4]]` the differences are 0 and -2, the squares
are 0 and 4, and the average is 2. What does your function give?
```

```solution
def score(first, second):
    total = 0
    for row in range(len(first)):
        for column in range(len(first[0])):
            difference = first[row][column] - second[row][column]
            total = total + difference * difference
    return total / (len(first) * len(first[0]))        # the average squared difference
---
Squaring the differences gives non-negative terms, so errors with
opposite signs cannot cancel. Larger differences contribute more to
the total than smaller ones. Dividing by the number of pixels gives
the mean squared error, one kind of loss function used in machine
learning.
```

The next cell supplies a practice picture and a target response.
We know the kernel used to make the target, which gives us
a way to check our later experiments. During the search itself,
however, our program will use only the original picture and
the target values, rather than the known weights.

The display uses absolute values to show the negative responses
as ink. Our score will compare the signed responses themselves,
so two pictures that look alike after taking absolute values
might still have a large score.

![The practice picture's up and down edges, as black bars on each side of the large block.](the-mystery-result.png)

```python exec
id: mystery-1
# PROVIDED. A small picture to practise on: a block, a smaller block and a slanted line.
practice = make_canvas(30, 30)
paint_rectangle(practice, 4, 4, 15, 18)
paint_rectangle(practice, 20, 20, 26, 27)
paint_line(practice, 0.5, 10, 18, 29)
show_picture(practice)

# PROVIDED. A hidden kernel has been used on the practice picture. We keep only what it made.
target = convolve(practice, [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])   # the hidden kernel
show_picture(absolute(target), darkest=3)
```

We can begin with two deliberately chosen candidates: the
identity kernel and the directional kernel used to construct
our target. The following cell calculates a score for each.
What do you expect those scores to tell us?

```python exec
id: guess-1
guess = [[0, 0, 0],
         [0, 1, 0],
         [0, 0, 0]]
print(score(convolve(practice, guess), target))
guess = [[-1, 0, 1],
         [-1, 0, 1],
         [-1, 0, 1]]
print(score(convolve(practice, guess), target))
```

```predict
type: number

What is the last number the cell prints? It is the score of the kernel
that finds up and down edges.
```

How sensitive is the score to a change in one of the weights?
The next cell gives us a candidate in which one row of the
original kernel has been replaced by zeros. We could compare
that candidate with another in which all the original weights
are multiplied by a common factor.

```python exec
id: guess-2
guess = [[-1, 0, 1],
         [-1, 0, 1],
         [ 0, 0, 0]]                              # one row of the right answer is missing
print(score(convolve(practice, guess), target))
```

## Guessing at random

We now have a way to compare any two candidate kernels, so
could we use random sampling to search for suitable weights?
Python's `random.uniform(-1, 1)` supplies a number from the
interval between -1 and 1. We can use a separate random choice
for each weight in a square kernel.

Our function `random_kernel(size, seed)` should produce a
new grid of the requested positive integer size. As in the
previous series, keeping the seed fixed lets us reproduce a
particular candidate when we want to investigate its behaviour.

```python exec
id: random-kernel-1
toolkit: yes
expect: len(random_kernel(3, 1)) == 3 and all(len(r) == 3 for r in random_kernel(3, 1)) and all(-1 <= w <= 1 for r in random_kernel(3, 1) for w in r) and random_kernel(3, 1) == random_kernel(3, 1) and random_kernel(3, 1) != random_kernel(3, 2)
import random
def random_kernel(size, seed):
    """A size-by-size kernel whose weights are random decimals between -1 and 1. The same seed gives the same kernel."""
    # Returns: a kernel, which is a list of lists. How many rows and columns does it have?
    # Every weight is a random decimal between -1 and 1 (random.uniform gives one).
    # Where does random.seed belong, so that a seed gives the same kernel every time?
    ...
```

```python toolkit-reference
for: random-kernel-1
import random
def random_kernel(size, seed):
    random.seed(seed)
    kernel = []
    for row in range(size):
        kernel.append([random.uniform(-1, 1) for column in range(size)])    # uniform gives a decimal in a range
    return kernel
```

```hint
after: 3 errors
A 3 by 3 kernel is a list of 3 lists with 3 numbers each. Print
`random_kernel(3, 1)` twice. Are the two the same? Print it with the
seed 2. Is that different?
```

```solution
import random
def random_kernel(size, seed):
    random.seed(seed)
    kernel = []
    for row in range(size):
        kernel.append([random.uniform(-1, 1) for column in range(size)])    # uniform gives a decimal in a range
    return kernel
---
The seed is set once, before the construction of the kernel begins.
For each row, the comprehension creates a new list of weights, with
a separate call to `random.uniform()` for each position.
```

Rather than choosing a kernel ourselves, we can evaluate a
series of random candidates and remember the one that has
produced the lowest score so far. The function
`best_of_random(canvas, target, tries, seed)` should return
both the selected three-by-three kernel and its score.
We assume at least one attempt and a target whose dimensions
match the result of applying such a kernel.

Which information do we need to retain from one iteration to
the next? If two searches begin with the same seed, what
should happen to the best score when we allow the second
search more attempts?

```python exec
id: best-of-random-1
toolkit: yes
expect: (lambda p, t: best_of_random(p, t, 20, 1)[1] <= best_of_random(p, t, 1, 1)[1] and len(best_of_random(p, t, 5, 1)[0]) == 3)([[1, 2, 3, 4], [5, 6, 7, 8], [9, 1, 2, 3], [4, 5, 6, 7]], [[1, 1], [1, 1]])
import random
def best_of_random(canvas, target, tries, seed):
    """Try `tries` random kernels. Return the best kernel and its score against target."""
    # Returns: two things, the best kernel found and its score. A function can return a pair.
    # In words: make a random kernel, convolve it with the canvas, and score the result against target.
    # Do it tries times, and keep the best. Which seed should each try use, so that the kernels differ?
    ...
```

```python toolkit-reference
for: best-of-random-1
import random
def best_of_random(canvas, target, tries, seed):
    best_kernel = random_kernel(3, seed)
    best_score = score(convolve(canvas, best_kernel), target)
    for attempt in range(1, tries):
        kernel = random_kernel(3, seed + attempt)
        kernel_score = score(convolve(canvas, kernel), target)
        if kernel_score < best_score:
            best_kernel = kernel
            best_score = kernel_score
    return best_kernel, best_score
```

```hint
after: 3 errors
More tries can only keep or improve the best score, because you keep the
best so far. Does yours get worse with more tries? Where do you update
the best?
```

```solution
import random
def best_of_random(canvas, target, tries, seed):
    best_kernel = random_kernel(3, seed)
    best_score = score(convolve(canvas, best_kernel), target)
    for attempt in range(1, tries):
        kernel = random_kernel(3, seed + attempt)
        kernel_score = score(convolve(canvas, kernel), target)
        if kernel_score < best_score:
            best_kernel = kernel
            best_score = kernel_score
    return best_kernel, best_score
---
The first candidate provides our initial best kernel and score.
Subsequent candidates replace that pair only when their scores are
lower. With the same starting seed, increasing the number of tries
extends the sequence of candidates, so the best score can improve
or remain unchanged but cannot increase.
```

The following example lets us compare the best scores after
ten, a hundred and a thousand candidates. We can also display
the response of the selected kernel, perhaps looking for
areas where the image resembles the target but still contains
unwanted marks.

![A grey version of the practice picture's edges, with bars at the sides of the large block but also faint marks in the middle.](the-best-guess.png)

```python exec
id: best-guess-1
# Your best random kernel, and its picture
```

```solution
needs: setup/painting/toolkit.py
# PROVIDED. A small picture to practise on: a block, a smaller block and a slanted line.
practice = make_canvas(30, 30)
paint_rectangle(practice, 4, 4, 15, 18)
paint_rectangle(practice, 20, 20, 26, 27)
paint_line(practice, 0.5, 10, 18, 29)
show_picture(practice)
# PROVIDED. A hidden kernel has been used on the practice picture. We keep only what it made.
target = convolve(practice, [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])

for tries in [10, 100, 1000]:
    kernel, kernel_score = best_of_random(practice, target, tries, 1)
    print(tries, "tries: best score", round(kernel_score, 3))
show_picture(absolute(convolve(practice, kernel)), darkest=3)
---
There are nine weights to choose, and many different combinations
can give similar results on this particular picture. Consequently,
a kernel that differs considerably from the original weights may
still achieve a relatively low score. We could compare the two kernels
on another picture to investigate whether the agreement persists.
```

The score tells us how well the kernel matches this particular
target, but does not directly tell us whether we have recovered
the original weights. Could we compare the candidate's output
on another picture with the output of the known directional
kernel? We might also investigate the effect of using a
different starting seed.

## Looking back

Random search gives us a baseline against which to compare
other ways of selecting weights. Although we retain the best
candidate, its weights do not influence the distribution of
the next candidate. Could we use the information from a good
guess to choose where to search next?

For our challenge, we could start with a random kernel and
generate candidates by changing its weights by small random
amounts. How would we decide whether to retain a change,
and how could we compare the results fairly with our original
random search?

```python challenge
# Guessing near the best guess. Your toolkit has score, random_kernel and convolve.
import random
```

In [A kernel that learns](tutorial:a-kernel-that-learns), we will
develop ways of changing the weights using information about
their effect on the score.

## Where to read more

Wikipedia. *Random search.*
<https://en.wikipedia.org/wiki/Random_search>. An introduction
to optimisation through random candidates, and a starting point
for comparing search strategies.
