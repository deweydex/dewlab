---
title: "A kernel that learns: nudging and following the gradient"
year: "2026-2027"
version: 2026.12.01.1
---

# A kernel that learns: nudging and following the gradient

In [How wrong is a kernel?](tutorial:how-wrong-is-a-kernel), we
developed a way of measuring the difference between a kernel's
output and a target. Our random search retained the best kernel
it encountered, but the weights of that candidate did not help
us decide where to look next. Could we use the changes in the
score to guide the search?

![The practice picture's up and down edges, as black bars, the same as the mystery result.](a-learned-edge-picture.png)

This picture was made using weights calculated by a learning
algorithm. We will explore two ways of finding those weights:
first by experimenting with small changes to individual weights,
then by calculating a direction in which all the weights can move
together. Both approaches use the lists, loops and mathematical
operations we have already developed.

## Nudging

Suppose we begin with a kernel of zeros. Changing one of the
weights will affect every output position whose window contains
a nonzero value at the corresponding location. We could investigate
whether the change improves the score by calculating the output
again and comparing it with the target.

For each weight, we will consider three possible values: its
current value, that value plus a chosen amount, and that value
minus the same amount. Once we have compared their scores, we
retain the best of the three before moving on to the next weight.
Visiting every weight in this way completes one round.

Our function `nudge_kernel(canvas, target, kernel, amount)`
should return a new kernel, preserving the supplied one so that
we can compare the results. How could we construct a copy whose
rows can be changed independently of the original?

```python exec
id: nudge-1
toolkit: yes
expect: (lambda p, k: (lambda t: (lambda new: new is not k and score(convolve(p, new), t) <= score(convolve(p, k), t) and k == [[0, 0, 0], [0, 0, 0], [0, 0, 0]])(nudge_kernel(p, t, k, 0.5)))(convolve(p, [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])))([[0, 0, 1, 1], [0, 0, 1, 1], [0, 0, 1, 1], [0, 0, 1, 1]], [[0, 0, 0], [0, 0, 0], [0, 0, 0]])
def nudge_kernel(canvas, target, kernel, amount):
    """A new kernel. For every weight in turn, keep whichever of the weight as it is, with amount added, and with amount taken away gives the lowest score against target. The kernel that was passed in stays as it was."""
    # Returns: a new kernel. Why must it be a copy, with the old one left as it was?
    # In words: for every weight in turn, find the score with the weight as it is, with amount added,
    # and with amount taken away. Keep whichever gave the lowest score.
    # Which of your functions measures a kernel against a target?
    ...
```

```python toolkit-reference
for: nudge-1
def nudge_kernel(canvas, target, kernel, amount):
    new_kernel = [row[:] for row in kernel]              # a copy, so the old kernel stays as it was
    for row in range(len(kernel)):
        for column in range(len(kernel)):
            original = new_kernel[row][column]
            best_value = original
            best_score = score(convolve(canvas, new_kernel), target)
            for candidate in [original + amount, original - amount]:
                new_kernel[row][column] = candidate
                candidate_score = score(convolve(canvas, new_kernel), target)
                if candidate_score < best_score:
                    best_value = candidate
                    best_score = candidate_score
            new_kernel[row][column] = best_value          # keep whichever of the three was best
    return new_kernel
```

```hint
after: 3 errors
Make a copy of the kernel first, and change the copy. After the call, is
the kernel you passed in still all zeros? Which line changes the copy,
and which changes the original?
```

```solution
def nudge_kernel(canvas, target, kernel, amount):
    new_kernel = [row[:] for row in kernel]              # a copy, so the old kernel stays as it was
    for row in range(len(kernel)):
        for column in range(len(kernel)):
            original = new_kernel[row][column]
            best_value = original
            best_score = score(convolve(canvas, new_kernel), target)
            for candidate in [original + amount, original - amount]:
                new_kernel[row][column] = candidate
                candidate_score = score(convolve(canvas, new_kernel), target)
                if candidate_score < best_score:
                    best_value = candidate
                    best_score = candidate_score
            new_kernel[row][column] = best_value          # keep whichever of the three was best
    return new_kernel
---
Copying each row gives us an independent kernel to modify. For
one weight at a time, the function compares the score at its current
value with the scores at two neighbouring values. Retaining the best
of those three choices ensures that the score cannot increase during
the round.
```

We can now investigate what happens when we begin with nine
zero weights and apply this operation repeatedly. The next cell
supplies our familiar practice picture and its directional edge
response as the target.

Could we carry out thirty rounds, beginning with nudges of 0.5
and halving the amount after every ten rounds? Recording the
score at regular intervals will help us see how the search
progresses, and comparing the resulting weights with the known
kernel gives us another way to investigate the result.

```python exec
id: nudge-2
# PROVIDED. A small picture to practise on: a block, a smaller block and a slanted line.
practice = make_canvas(30, 30)
paint_rectangle(practice, 4, 4, 15, 18)
paint_rectangle(practice, 20, 20, 26, 27)
paint_line(practice, 0.5, 10, 18, 29)
show_picture(practice)

target = convolve(practice, [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])   # the hidden kernel
# Your rounds of nudging
```

```solution
needs: setup/painting/toolkit.py
# PROVIDED. A small picture to practise on: a block, a smaller block and a slanted line.
practice = make_canvas(30, 30)
paint_rectangle(practice, 4, 4, 15, 18)
paint_rectangle(practice, 20, 20, 26, 27)
paint_line(practice, 0.5, 10, 18, 29)
show_picture(practice)
target = convolve(practice, [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])

kernel = [[0, 0, 0],
          [0, 0, 0],
          [0, 0, 0]]
amount = 0.5
for round_number in range(1, 31):
    kernel = nudge_kernel(practice, target, kernel, amount)
    if round_number % 10 == 0:
        amount = amount / 2                               # smaller nudges once we are close
        print(round_number, round(score(convolve(practice, kernel), target), 4))
for row in kernel:
    print([round(weight, 2) for weight in row])
---
Reducing the amount of each nudge allows the search to make finer
adjustments as it progresses. The weights influence one another's
effect on the output, however, so a change to just one weight may
not improve the score even when a simultaneous change to several
weights would. Each round evaluates three candidates for each weight,
including the current value.
```

Instead of finding an edge detector, could the same method
recover an averaging kernel? The next experiment changes the
target but leaves the search procedure essentially the same.

```python exec
id: nudge-3
blurred_target = convolve(practice, [[1 / 9] * 3] * 3)       # the output of a blur
kernel = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
amount = 0.5
for round_number in range(1, 41):
    kernel = nudge_kernel(practice, blurred_target, kernel, amount)
    if round_number % 10 == 0:
        amount = amount / 2
for row in kernel:
    print([round(weight, 2) for weight in row])
```

One useful comparison would be to run the search for the same
number of rounds with several different nudge sizes. When a
search stops improving, how might we distinguish a step that
is too large from a need to change several weights together?

## Which way is downhill?

To decide whether a nudge helps, our function repeatedly
calculates the convolution and its score. Could we instead
use the mathematics of the score to determine how each
weight affects the loss?

Imagine the loss as a height above a landscape of possible
weight values. A *partial derivative* tells us how that
height changes as we vary one weight while holding the others
constant. Collecting all those derivatives gives us the
*gradient* of the loss. A positive component suggests that
a small decrease in the corresponding weight will reduce
the loss; a negative component suggests a small increase.

We can obtain those derivatives from the mean squared error
introduced on the previous page. If there are $N$ output
positions and the response at position $(r,c)$ differs from
the target by $e_{r,c}$, the loss is the sum of the squared
errors divided by $N$.

When the weight $w_{i,j}$ changes, the response at $(r,c)$
changes in proportion to the input value at $(r+i,c+j)$.
The contribution of that output position to the derivative is

$$\frac{2}{N}e_{r,c}\,\mathrm{canvas}_{r+i,c+j}.$$

We obtain the whole derivative by adding those contributions
over every output position. The provided function below
calculates the output once, then accumulates the contributions
to each weight's derivative. We can explore the loops to see
how the indexes connect the output position, the input patch
and the kernel weight.

```python exec
id: gradient-1
toolkit: yes
expect: callable(kernel_gradient)
# PROVIDED. Read this function before you run it.
def kernel_gradient(canvas, target, kernel):
    size = len(kernel)
    output = convolve(canvas, kernel)
    count = len(output) * len(output[0])
    gradient = [[0] * size for row in range(size)]
    for row in range(len(output)):
        for column in range(len(output[0])):
            error = output[row][column] - target[row][column]     # how far this square is from where it should be
            for i in range(size):
                for j in range(size):
                    # the weight at (i, j) met this square of the picture, so it shares the blame in proportion
                    gradient[i][j] = gradient[i][j] + 2 * error * canvas[row + i][column + j] / count
    return gradient
```

Our next function will use the returned gradient to update
the kernel. We will begin with zeros, calculate the gradient
and subtract a chosen multiple of each component from its
corresponding weight. The multiplier is called the *learning
rate*. After each round, we record the score of the new kernel
so that we can investigate how the loss changes.

```python exec
id: train-kernel-1
toolkit: yes
expect: (lambda p: (lambda t: (lambda k, s: len(s) == 50 and s[-1] < s[0] / 10 and abs(k[1][2] - 1) < 0.2)(*train_kernel(p, t, 3, 50, 0.1)))(convolve(p, [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])))([[1 if 2 <= c < 5 and 2 <= r < 6 else 0 for c in range(8)] for r in range(8)])
def train_kernel(canvas, target, size, rounds, rate):
    """Start with a kernel of zeros. For every round, move every weight by rate times its gradient, in the opposite direction. Return the kernel and a list with the score after every round."""
    # Returns: the kernel it learned, and a list with the score after every round.
    # In words: start with a kernel of zeros. For every round, find the gradient, then move every weight
    # by rate times its gradient, in the opposite direction, and save the score.
    # What happens to the learning if rate is very small? If it is very big?
    ...
```

```python toolkit-reference
for: train-kernel-1
def train_kernel(canvas, target, size, rounds, rate):
    kernel = [[0] * size for row in range(size)]
    scores = []
    for round_number in range(rounds):
        gradient = kernel_gradient(canvas, target, kernel)
        for i in range(size):
            for j in range(size):
                kernel[i][j] = kernel[i][j] - rate * gradient[i][j]
        scores.append(score(convolve(canvas, kernel), target))
    return kernel, scores
```

```hint
after: 3 errors
The score should fall as the rounds go on. Print the first and the last.
If it rises, which way are you moving the weights, with the gradient or
against it?
```

```solution
def train_kernel(canvas, target, size, rounds, rate):
    kernel = [[0] * size for row in range(size)]
    scores = []
    for round_number in range(rounds):
        gradient = kernel_gradient(canvas, target, kernel)
        for i in range(size):
            for j in range(size):
                kernel[i][j] = kernel[i][j] - rate * gradient[i][j]
        scores.append(score(convolve(canvas, kernel), target))
    return kernel, scores
---
The gradient is calculated from the current kernel before any of the
weights change. Subtracting the gradient multiplied by the learning
rate moves all the weights together in the direction of decreasing
loss. This is gradient descent, an approach used in many methods
for training neural networks. The size of the step matters: moving
in a downhill direction does not guarantee a lower loss if we move
too far.
```

We can begin with a learning rate of 0.1 and two hundred
rounds, then compare the resulting picture with our target.
What would we expect the scores to look like if the updates
are working as intended?

![The practice picture's up and down edges, as black bars, the same as the mystery result.](a-learned-edge-picture.png)

```python exec
id: train-kernel-2
# Your trained kernel
```

```solution
needs: setup/painting/toolkit.py
# PROVIDED. A small picture to practise on: a block, a smaller block and a slanted line.
practice = make_canvas(30, 30)
paint_rectangle(practice, 4, 4, 15, 18)
paint_rectangle(practice, 20, 20, 26, 27)
paint_line(practice, 0.5, 10, 18, 29)
show_picture(practice)
target = convolve(practice, [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]])

kernel, scores = train_kernel(practice, target, 3, 200, 0.1)
print("score after 1, 10, 100, 200 rounds:", [round(scores[n - 1], 4) for n in [1, 10, 100, 200]])
for row in kernel:
    print([round(weight, 2) for weight in row])
show_picture(absolute(convolve(practice, kernel)), darkest=3)
---
We can compare the printed weights with the directional kernel that
produced the target, as well as examining the scores. Similar output
on this picture is evidence that the kernel has learned the desired
operation here. Applying both kernels to other pictures would help
us investigate how closely their behaviour agrees elsewhere.
```

The learning rate affects how far we move in the direction
suggested by the gradient. A very small rate may require many
rounds, whereas a large rate can carry us beyond the region
where the loss decreases. The next cell lets us compare three
rates with the same starting kernel and number of rounds.

```python exec
id: train-kernel-3
for rate in [0.001, 0.1, 0.5]:
    kernel, scores = train_kernel(practice, target, 3, 100, rate)
    print("rate", rate, "gives score", scores[-1])
```

```predict
type: choice

What will a learning rate of 0.5 give?

- The best score of the three, because it moves furthest
  - A big step can jump past the best weights, and then the next step is
    bigger still.
- A score that blows up
- The same score as 0.1
```

We could also keep the rate fixed and vary the number of rounds.
Rather than judging the result by the last score alone, how
might a graph of the recorded scores help us decide whether
further training is worthwhile?

```python exec
id: train-kernel-4
for rounds in [10, 50, 200, 500]:
    kernel, scores = train_kernel(practice, target, 3, rounds, 0.1)
    print(rounds, "rounds: score", round(scores[-1], 6))
```

## A mystery kernel

We have been testing our methods using a target created by a
kernel whose weights we know. In the next investigation, we
can treat the function that makes the target as a black box:
our learner has access to the original picture and the output,
but does not use the weights inside the function.

![A black and white picture of the practice picture's edges in every direction, as outlines of the blocks and the line.](the-mystery-picture.png)

The target shows changes in several directions. Before training,
we might consider what such a kernel would do in a region of
constant ink, and what arrangement of positive and negative
weights could explain the outlines.

```python exec
id: hidden-1
# PROVIDED. A small picture to practise on: a block, a smaller block and a slanted line.
practice = make_canvas(30, 30)
paint_rectangle(practice, 4, 4, 15, 18)
paint_rectangle(practice, 20, 20, 26, 27)
paint_line(practice, 0.5, 10, 18, 29)
show_picture(practice)

# PROVIDED. Please do not look inside. A hidden kernel changes the picture, and we keep only the result.
def hidden(canvas):
    secret = [[0, 1, 0], [1, -4, 1], [0, 1, 0]]
    return convolve(canvas, secret)

seen = hidden(practice)
show_picture(absolute(seen), darkest=3)
```

The next cell provides space for our investigation. We could
start with six hundred rounds and a rate of 0.25, examining
the learned weights and using the target to calculate their
score.

```python exec
id: hidden-2
# Your learner
```

```solution
needs: setup/painting/toolkit.py
# PROVIDED. A small picture to practise on: a block, a smaller block and a slanted line.
practice = make_canvas(30, 30)
paint_rectangle(practice, 4, 4, 15, 18)
paint_rectangle(practice, 20, 20, 26, 27)
paint_line(practice, 0.5, 10, 18, 29)
show_picture(practice)
# PROVIDED. Please do not look inside. A hidden kernel changes the picture, and we keep only the result.
def hidden(canvas):
    secret = [[0, 1, 0], [1, -4, 1], [0, 1, 0]]
    return convolve(canvas, secret)

seen = hidden(practice)
show_picture(absolute(seen), darkest=3)

kernel, scores = train_kernel(practice, seen, 3, 600, 0.25)
for row in kernel:
    print([round(weight, 2) for weight in row])
print("score:", round(scores[-1], 6))
---
The mystery kernel is a discrete Laplacian: its central weight is
-4, and its four nearest neighbours have weights of 1. Its weights
sum to zero, so a constant region gives no response. We can compare
the learned weights and the final score with those of this known
kernel, rather than judging the result solely by appearance.
```

So far, the target values have been the exact outputs of a
kernel. What if the measurements contained errors? The next
experiment introduces noise into a copy of the target and
trains using those modified values. We can compare the learned
weights with the earlier result, considering why a score of
zero may no longer be possible.

```python exec
id: hidden-3
# PROVIDED. A small picture to practise on: a block, a smaller block and a slanted line.
practice = make_canvas(30, 30)
paint_rectangle(practice, 4, 4, 15, 18)
paint_rectangle(practice, 20, 20, 26, 27)
paint_line(practice, 0.5, 10, 18, 29)
show_picture(practice)

# PROVIDED. Please do not look inside. A hidden kernel changes the picture, and we keep only the result.
def hidden(canvas):
    secret = [[0, 1, 0], [1, -4, 1], [0, 1, 0]]
    return convolve(canvas, secret)

seen = hidden(practice)
show_picture(absolute(seen), darkest=3)

noisy_seen = [row[:] for row in seen]
add_noise(noisy_seen, 0.05, 2)                              # the output was recorded with some error
kernel, scores = train_kernel(practice, noisy_seen, 3, 600, 0.25)
for row in kernel:
    print([round(weight, 2) for weight in row])
print("score:", round(scores[-1], 4))
```

A shift of the picture provides a different kind of mystery.
We could construct a target using a kernel that selects one
of the neighbours of the central pixel, then investigate
whether the learner recovers the chosen weight.

```python exec
id: hidden-4
# Your shift, and your learner
```

```solution
needs: setup/painting/toolkit.py
# PROVIDED. A small picture to practise on: a block, a smaller block and a slanted line.
practice = make_canvas(30, 30)
paint_rectangle(practice, 4, 4, 15, 18)
paint_rectangle(practice, 20, 20, 26, 27)
paint_line(practice, 0.5, 10, 18, 29)
show_picture(practice)

# a different mystery: a picture moved one square to the left, with a hidden shift
shifted = convolve(practice, [[0, 0, 0], [0, 0, 1], [0, 0, 0]])
kernel, scores = train_kernel(practice, shifted, 3, 300, 0.25)
for row in kernel:
    print([round(weight, 2) for weight in row])
---
A weight near 1 to the right of the centre selects the neighbouring
pixel to the right. Relative to the identity kernel's cropped output,
features move one square to the left. Comparing the learned kernel
with this single-weight pattern gives us another way to assess how
well the search recovered the operation.
```

## Looking back

Our learner adjusted weights by comparing the result of a
calculation with a supplied target. This is a small example
of *supervised learning*: the desired outputs give us information
with which to evaluate and improve a model.

A neural network for recognising pictures may contain many
layers of operations and learn thousands or millions of
weights by using gradients of a loss. The idea of using the
loss to guide updates remains related to what we have explored,
although the network's output and target need not be pictures.
For example, what information could we provide as a target
for a model that distinguishes cats from dogs?

For our final challenge, we can choose a picture and a kernel,
construct the corresponding target and let our learner try to
recover the weights. Would a uniform canvas provide enough
information to distinguish all nine weights of a kernel?
We could compare that case with a picture containing edges
and textures, and test the learned operation on a picture
that was not used for training.

```python challenge
# Learn a kernel of your own. Your toolkit has convolve, score and train_kernel.
picture = cube_picture()
```

## Where to read more

Grant Sanderson (3Blue1Brown) (2017). *Gradient descent, how neural
networks learn.* <https://www.youtube.com/watch?v=IHZwWFHWa-w>.
A visual exploration of the loss landscape and gradients in a
network containing many weights.
