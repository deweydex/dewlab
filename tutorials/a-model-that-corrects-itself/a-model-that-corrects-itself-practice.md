---
title: "The perceptron: a model that learns from its mistakes — Practice"
practice_for: a-model-that-corrects-itself
year: "2026-2027"
version: 2026.12.26.1
worlds:
  living-systems: Tracks in the snow, a bird's footprint or a fox's pawprint.
  queues-and-crowds: People seen from above, in a row at a counter or in a single-file queue.
  spread: A disease on a map, along a road or out in four directions from a town.
  space-and-physics: Meteor streaks on a camera, along one diagonal or the other.
---

# The perceptron: a model that learns from its mistakes — Practice

The practice gives you three ways to look at the same model.
You can work out a prediction by hand, change how training
runs or investigate when two different labels can describe
the same pixels.

The setup cell builds the lesson's twenty training entries
and calls `fit(train)`. This leaves a trained set of `weights`
and a `bias` for the questions that follow.

```python exec
id: setup-1
import random
from itertools import combinations

PLUS = [0, 1, 0,
        1, 1, 1,
        0, 1, 0]

CROSS = [1, 0, 1,
         0, 1, 0,
         1, 0, 1]

def predict(weights, bias, pixels):
    total = sum(w * p for w, p in zip(weights, pixels)) + bias
    return 1 if total > 0 else 0


def noisy(picture, flips):
    copy = list(picture)
    for i in random.sample(range(9), flips):
        copy[i] = 1 - copy[i]
    return copy


random.seed(1)    # the same twenty pictures as the tutorial
train = []
for _ in range(10):
    train.append((noisy(PLUS, 3), 1))
    train.append((noisy(CROSS, 3), 0))
random.shuffle(train)


def fit(examples, learning_rate=0.5, epochs=10):
    """The tutorial's training loop. Gives back the final weights and bias."""
    weights, bias = [0.0] * 9, 0.0
    for _ in range(epochs):
        for pixels, label in examples:
            error = label - predict(weights, bias, pixels)
            for i in range(9):
                weights[i] += learning_rate * error * pixels[i]
            bias += learning_rate * error
    return weights, bias


weights, bias = fit(train)
```

## A model that starts out wrong

**1.** Every weight is `0.0`, and the bias is `5.0`.

```python exec
id: a-model-that-starts-out-wrong-1
print(predict([0.0] * 9, 5.0, PLUS), predict([0.0] * 9, 5.0, CROSS))
```

```predict
type: choice

What will the cell print?

- 1 1
- 1 0
  - The model knows which picture is which.
- 0 0
```

<details class="dl-answer"><summary>why</summary>

The cell prints `1 1`. Every product is zero and the bias
adds 5.0, so both totals are positive. The 1s give the
label "plus" for both pictures, including the cross.

</details>

**2.** Can you write `predict_label()`, a version of `predict()` that
returns the word `"plus"` or `"cross"` instead of `1` or `0`, without
changing the arithmetic?

```python exec
id: a-model-that-starts-out-wrong-2
def predict_label(weights, bias, pixels):
    """ "plus" or "cross", by the same arithmetic as predict()."""
    # Your code here.
```

```hint
Call `predict()` and turn its answer into a word.
```

```inputs
predict_label(weights, bias, PLUS)
predict_label(weights, bias, CROSS)
predict_label([0.0] * 9, 5.0, CROSS)
```

```solution
def predict_label(weights, bias, pixels):
    """ "plus" or "cross", by the same arithmetic as predict()."""
    return "plus" if predict(weights, bias, pixels) == 1 else "cross"
---
The first two results are "plus" and "cross". The third
uses the starting values from problem 1, all weights zero
and a bias of 5, so the cross also gets "plus". The wrapper
changes the returned label from a number into a word.
```

## Running it again and again

**3.** The tutorial's training loop uses the examples in `train` in the
order they are written.

1. Reverse that order with `list(reversed(train))`.
2. Train a new model from the start, with every weight at zero.
3. Compare the final weights with the tutorial's. Are they the same?

```python exec
id: running-it-again-and-again-1
hint: fit(list(reversed(train))) trains a new model on the reversed list. Print its weights and bias beside weights and bias.
```

<details class="dl-answer"><summary>answer</summary>

No. Both get every training example right in the end, but they end with
different weights.

| pixel | tutorial's order | reversed order |
|---|---|---|
| top-left | `-2.0` | `-1.0` |
| top-middle | `+0.5` | `+1.0` |
| top-right | `-1.5` | `-2.0` |
| mid-left | `+1.0` | `+1.5` |
| mid-right | `+2.5` | `+2.0` |
| bottom-left | `-1.5` | `-1.0` |
| bottom-middle | `+1.5` | `+1.0` |
| bottom-right | `-1.0` | `-2.0` |

The centre, `+0.5`, and the bias, `+0.5`, are the same in both. Every
arm of the plus is still positive, and every corner of the cross is
still negative. Only the sizes changed.

The order changes the weights because an early update can
change the next prediction. Both sets of weights fit the
training entries. If you also use the tutorial's test cell to score them on
its held-back set, the original order gets 141 of 149 and the
reverse order gets 145 of 149. Which order looks better
depends on the cases we use to check the model.

</details>

**4.** Predict how changing the learning rate from `0.5`
to `2.0` affects the weights and bias. Try both settings
with `fit()`, then compare their labels for a clean shape
and a blank picture.

```python exec
id: running-it-again-and-again-2
hint: Think back to what the tutorial found with 0.05. What does the learning rate do to every weight, when they all start at zero?
```

<details class="dl-answer"><summary>answer</summary>

At rate 2.0 the weights and bias are four times the values
at rate 0.5. For example, the right arm weight grows from
2.5 to 10.0 and the bias grows from 0.5 to 2.0.

Each total scales by four, so both positive totals stay
positive and zero still gives label 0. The clean plus and
the blank picture both receive label 1 at either rate.
The blank picture is a useful check because its total
depends only on the bias.

</details>

**5.** Can you write `accuracy(weights, bias, examples)`? It returns the
share of the examples, each a `(pixels, label)` pair, that the model
gets right.

```python exec
id: running-it-again-and-again-3
def accuracy(weights, bias, examples):
    """The share of (pixels, label) pairs the model gets right."""
    # Your code here.
```

```hint
Count the pairs where `predict(weights, bias, pixels) == label`, and
divide by `len(examples)`.
```

```inputs
accuracy(weights, bias, train)
accuracy([0.0] * 9, 0.0, train)
accuracy(weights, bias, [(PLUS, 1), (CROSS, 0)])
```

```solution
def accuracy(weights, bias, examples):
    """The share of (pixels, label) pairs the model gets right."""
    right = sum(1 for pixels, label in examples if predict(weights, bias, pixels) == label)
    return right / len(examples)
---
The trained model gets all twenty training entries right.
The zero-weight, zero-bias model labels all twenty as
crosses, so ten happen to match. The 50% score is a useful
comparison because the training list has ten of each label.
```

## Checking it against patterns it has never seen

**6.** The two clean pictures, `PLUS` and `CROSS`, with no pixels
flipped, are in neither `train` nor the tutorial's `test`. What does the
trained model say about them?

```python exec
id: checking-it-against-patterns-it-has-never-seen-1
print(predict(weights, bias, PLUS), predict(weights, bias, CROSS))
```

```predict
type: choice

What will the cell print?

- 1 0
- 0 1
- 1 1
  - The model never saw a clean picture.
```

<details class="dl-answer"><summary>why</summary>

It prints `1 0`. The two totals, including the bias, are
$+6.5$ for the plus and $-5.0$ for the cross. The two clean
pictures receive their assigned labels. This check covers
two pictures outside the three-flip test set.

</details>

**7.** What does the model predict for a picture that is all zeros, with
no pixels lit at all? Do the arithmetic by hand first.

```python exec
id: checking-it-against-patterns-it-has-never-seen-2
print(predict(weights, bias, [0] * 9))
```

```predict
type: number

What will the cell print?
```

<details class="dl-answer"><summary>why</summary>

It prints `1`, "plus". Every term is `weight * 0`, so the total is only
the bias, `+0.5`, which is greater than `0`. For a blank picture, the
bias alone decides. A blank picture is neither shape, and the model has
no way to say so: it can only ever answer "plus" or "cross".

</details>

## What the model learned

**8.** Imagine extending the model to ten pixels, with a
tenth weight starting at zero. The tenth pixel is zero in
every training picture. What value will its weight have
at the end?

<details class="dl-answer"><summary>answer</summary>

The weight stays at `0.0`. The change is
`learning_rate * error * pixel`, and the last factor is
zero for the tenth pixel in every example.

The centre pixel in the nine-pixel model has the same value
in both clean shapes. It can still move a weight during
training. Whenever a picture has a black centre and the
model makes a mistake, the centre contributes to the update.

</details>

**9.** In your own words, what is the difference between the *model*
and the *training* in this tutorial?

<details class="dl-answer"><summary>answer</summary>

`predict()` uses the current weights and bias to assign a
label. `fit()` runs that rule on labelled examples and
updates the weights and bias after a mismatch. When we
evaluate with a fixed set of weights, the predictions
leave those numbers alone.

</details>

## Your world

**10.** Some images can come from either clean shape.
Choose a world and write `could_be_both(shape_a, shape_b,
flips)`. It returns how many **distinct** pictures can be
made from both shapes by flipping exactly `flips` pixels.
This counts possibilities across all flips. The lesson's
test list counts entries after removing training pictures.

<div class="dl-world" data-world="living-systems">

```python exec
id: your-world-1--living-systems
BIRD = [1, 0, 1,
        0, 1, 0,
        0, 1, 0]    # a bird's footprint

FOX = [1, 0, 1,
       0, 0, 0,
       1, 0, 1]    # a fox's pawprint


def could_be_both(shape_a, shape_b, flips):
    """How many pictures both shapes can become, with this many pixels flipped."""
    # Your code here.
```

```hint
Make a set of every picture one shape can become:
`combinations(range(9), flips)` gives every choice of pixels to flip.
Store each picture as a `tuple`, because a list cannot go in a set. Do
the same for the other shape, and count what the two sets share with
`&`.
```

```inputs
could_be_both(BIRD, FOX, 1)
could_be_both(BIRD, FOX, 2)
could_be_both(PLUS, CROSS, 3)
```

```solution
def could_be_both(shape_a, shape_b, flips):
    """How many pictures both shapes can become, with this many pixels flipped."""
    def made_from(shape):
        pictures = set()
        for spots in combinations(range(9), flips):
            pixels = list(shape)
            for i in spots:
                pixels[i] = 1 - pixels[i]
            pictures.add(tuple(pixels))
        return pictures
    return len(made_from(shape_a) & made_from(shape_b))
---
With one flip there are no shared images. With two flips
there are six. The clean tracks differ in four positions.
Choose any two of those four to flip in the bird's track.
Flipping the other two in the fox's track gives the same
image. That gives six choices for the shared grid.

The clean plus and cross differ at eight pixels, so three
flips from each cannot produce the same image.
```

</div>

<div class="dl-world" data-world="queues-and-crowds">

```python exec
id: your-world-1--queues-and-crowds
ROW = [0, 0, 0,
       1, 1, 1,
       0, 0, 0]    # people in a row

QUEUE = [0, 1, 0,
         0, 1, 0,
         0, 1, 0]    # a single-file queue


def could_be_both(shape_a, shape_b, flips):
    """How many pictures both shapes can become, with this many pixels flipped."""
    # Your code here.
```

```hint
Make a set of every picture one shape can become:
`combinations(range(9), flips)` gives every choice of pixels to flip.
Store each picture as a `tuple`, because a list cannot go in a set. Do
the same for the other shape, and count what the two sets share with
`&`.
```

```inputs
could_be_both(ROW, QUEUE, 1)
could_be_both(ROW, QUEUE, 2)
could_be_both(PLUS, CROSS, 3)
```

```solution
def could_be_both(shape_a, shape_b, flips):
    """How many pictures both shapes can become, with this many pixels flipped."""
    def made_from(shape):
        pictures = set()
        for spots in combinations(range(9), flips):
            pixels = list(shape)
            for i in spots:
                pixels[i] = 1 - pixels[i]
            pictures.add(tuple(pixels))
        return pictures
    return len(made_from(shape_a) & made_from(shape_b))
---
The counts are zero for one flip and six for two. The lesson
uses only a sample of the possible pictures for training.
Can you sketch one of the six shared grids and explain how
both labels for the same image could enter that sample?

The clean plus and cross differ at eight pixels, so three
flips from each cannot produce the same image.
```

</div>

<div class="dl-world" data-world="spread">

```python exec
id: your-world-1--spread
ROAD = [0, 0, 0,
        1, 1, 1,
        0, 0, 0]    # along a road

FOUR_WAYS = [0, 1, 0,
             1, 1, 1,
             0, 1, 0]    # in four directions


def could_be_both(shape_a, shape_b, flips):
    """How many pictures both shapes can become, with this many pixels flipped."""
    # Your code here.
```

```hint
Make a set of every picture one shape can become:
`combinations(range(9), flips)` gives every choice of pixels to flip.
Store each picture as a `tuple`, because a list cannot go in a set. Do
the same for the other shape, and count what the two sets share with
`&`.
```

```inputs
could_be_both(ROAD, FOUR_WAYS, 1)
could_be_both(ROAD, FOUR_WAYS, 2)
could_be_both(PLUS, CROSS, 3)
```

```solution
def could_be_both(shape_a, shape_b, flips):
    """How many pictures both shapes can become, with this many pixels flipped."""
    def made_from(shape):
        pictures = set()
        for spots in combinations(range(9), flips):
            pixels = list(shape)
            for i in spots:
                pixels[i] = 1 - pixels[i]
            pictures.add(tuple(pixels))
        return pictures
    return len(made_from(shape_a) & made_from(shape_b))
---
One flip gives two shared images because the two clean
patterns differ at the top-middle and bottom-middle pixels.
For two flips, a shared image changes one of those two
pixels and one of the seven positions the clean shapes
share. That makes fourteen shared images. The lesson's
test list includes five of these images with both labels.

The clean plus and cross differ at eight pixels, so three
flips from each cannot produce the same image.
```

</div>

<div class="dl-world" data-world="space-and-physics">

```python exec
id: your-world-1--space-and-physics
LEFT = [1, 0, 0,
        0, 1, 0,
        0, 0, 1]    # a streak falling to the left

RIGHT = [0, 0, 1,
         0, 1, 0,
         1, 0, 0]    # a streak falling to the right


def could_be_both(shape_a, shape_b, flips):
    """How many pictures both shapes can become, with this many pixels flipped."""
    # Your code here.
```

```hint
Make a set of every picture one shape can become:
`combinations(range(9), flips)` gives every choice of pixels to flip.
Store each picture as a `tuple`, because a list cannot go in a set. Do
the same for the other shape, and count what the two sets share with
`&`.
```

```inputs
could_be_both(LEFT, RIGHT, 1)
could_be_both(LEFT, RIGHT, 2)
could_be_both(PLUS, CROSS, 3)
```

```solution
def could_be_both(shape_a, shape_b, flips):
    """How many pictures both shapes can become, with this many pixels flipped."""
    def made_from(shape):
        pictures = set()
        for spots in combinations(range(9), flips):
            pixels = list(shape)
            for i in spots:
                pixels[i] = 1 - pixels[i]
            pictures.add(tuple(pixels))
        return pictures
    return len(made_from(shape_a) & made_from(shape_b))
---
The counts are zero for one flip and six for two. The two
diagonals share the centre and differ at all four corners.
Try leaving the centre in place and sketching a shared
image with just two corners switched. The same picture
can represent either diagonal after two flips.

The clean plus and cross differ at eight pixels, so three
flips from each cannot produce the same image.
```

</div>

## From earlier

**11.** From [Matrix multiplication: rows times
columns](tutorial:multiplying-grids). `predict()` starts with a dot
product: each pair multiplied, then added up.

```python exec
id: from-earlier-1
print(sum(w * p for w, p in zip([0.5, -1.0, 2.0], [1, 1, 0])))
```

```predict
type: number

What will the cell print?
```

<details class="dl-answer"><summary>why</summary>

It prints `-0.5`: $0.5 \times 1 + (-1.0) \times 1 + 2.0 \times 0$. The
third weight is large, but its pixel is off, so it adds nothing. A
weight only counts when its pixel is lit.

</details>
