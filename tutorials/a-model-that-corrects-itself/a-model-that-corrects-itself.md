---
title: "The perceptron: a model that learns from its mistakes"
year: "2026-2027"
version: 2026.12.26.1
covers:
  a-model-that-starts-out-wrong:
    covers: [CMPS-LO7]
  running-it-again-and-again:
    covers: [CMPS-LO7]
    touches: [CMPS-LO11]
  checking-it-against-patterns-it-has-never-seen:
    covers: [CMPS-LO11]
  what-the-model-learned:
    covers: [CMPS-LO7]
  your-world:
    touches: [CMPS-LO7, CMPS-LO11]
worlds:
  living-systems: Tracks in the snow, a bird's footprint or a fox's pawprint.
  queues-and-crowds: People seen from above, in a row at a counter or in a single-file queue.
  spread: A disease on a map, along a road or out in four directions from a town.
  space-and-physics: Meteor streaks on a camera, along one diagonal or the other.
---

# The perceptron: a model that learns from its mistakes

A plus sign and a cross are easy to tell apart on a clean grid.
What happens when some of the pixels change? We'll build a
**perceptron**, a model that uses a weighted score to choose
between two labels. Then we'll let examples change the weights
and check how the resulting model handles other pictures.

## A model that starts out wrong

Here is the task. We want the model to tell a plus sign from a cross.
Each one is drawn on a tiny grid of 3 by 3 pixels, and each pixel is
black or white.

```python exec
id: a-model-that-starts-out-wrong-1
import matplotlib.pyplot as plt

PLUS = [0, 1, 0,
        1, 1, 1,
        0, 1, 0]

CROSS = [1, 0, 1,
         0, 1, 0,
         1, 0, 1]

fig, axes = plt.subplots(1, 2)
axes[0].imshow([PLUS[0:3], PLUS[3:6], PLUS[6:9]], cmap="gray_r")
axes[0].set_title("PLUS")
axes[1].imshow([CROSS[0:3], CROSS[3:6], CROSS[6:9]], cmap="gray_r")
axes[1].set_title("CROSS")
for axis in axes:
    axis.set_xticks([])
    axis.set_yticks([])
```

Each picture is a list of nine numbers, one for each pixel. `PLUS` and
`CROSS` above are two of them. A 1 is a black pixel, and a 0 is a white one.

A *model* is a rule for turning some numbers into a decision. Our model
turns those nine numbers into one decision, in three steps:

1. Multiply each pixel by a number of its own, called its *weight*.
2. Add up all nine results. Then add one more number, called the *bias*.
3. If the total is above zero, decide "plus". Otherwise, decide "cross".

In the code, `predict()` does those three steps. `zip(weights, pixels)`
pairs each weight with its pixel, as in
[Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids).
The last line returns 1 if the total is above zero, and 0 if it is not.

Steps 1 and 2 are the *dot product* from
[Matrix multiplication: rows times columns](tutorial:multiplying-grids).
The weights and the pixels are two lists of the same length, each pair
is multiplied, and the results are added up. So the whole model is one
row of weights, times the picture as a column, plus the bias.

What label will each picture receive when all the weights and
the bias are zero?

```python exec
id: a-model-that-starts-out-wrong-2
def predict(weights, bias, pixels):
    """1 means "plus", 0 means "cross"."""
    total = sum(w * p for w, p in zip(weights, pixels)) + bias
    return 1 if total > 0 else 0


weights = [0.0] * 9
bias = 0.0

print(predict(weights, bias, PLUS))
print(predict(weights, bias, CROSS))
```

Both calls print `0`. All nine products and the bias are zero,
so both pictures get a total of zero. The rule assigns totals
of zero to "cross". At this point any picture would get that label.

### Your turn

Try changing only `weights[1]`, the weight for the top-middle
pixel, to `1.0`. Predict which of the two totals will change.
You can check by calling `predict()` on both pictures again.

```python exec
id: a-model-that-starts-out-wrong-3
hint: PLUS has a 1 in the top-middle position; CROSS has a 0 there. A weight of 1.0 on that one pixel is enough to push the total for PLUS above zero without moving CROSS's total at all.
```

## Running it again and again

To train the model, we show it pictures alongside their
assigned labels. The label records the original shape.
When `predict()` gives a different label, we adjust the
weights and bias. The **learning rate** sets the size of
each adjustment.

Our training pictures come from the two clean grids.
`noisy()` switches three distinct pixels per picture, from
black to white or white to black. The cell makes ten examples
of each label and shuffles the list. Repeated pictures are
possible because each call draws a new set of positions.

```python exec
id: running-it-again-and-again-1
import random

random.seed(1)    # the same twenty pictures every time the cell runs


def noisy(picture, flips):
    """A copy of picture with `flips` different pixels switched."""
    copy = list(picture)
    for i in random.sample(range(9), flips):
        copy[i] = 1 - copy[i]
    return copy


train = []    # pairs of (pixels, label): 1 = plus, 0 = cross
for _ in range(10):
    train.append((noisy(PLUS, 3), 1))
    train.append((noisy(CROSS, 3), 0))
random.shuffle(train)

print(train[0])
print(train[1])
```

The update uses `error = label - guess`. A missed plus gives
`+1` and a missed cross gives `-1`. The update multiplies that
difference by the learning rate and the pixel value.

Follow the first mistake in the supplied run. The first two
examples are crosses, so the weights and bias stay at zero.
The third example has label 1 and pixels
`[0, 1, 1, 0, 1, 1, 0, 0, 0]`. The starting prediction is
0, so `error` is 1. At rate 0.5, the four weights at indices
1, 2, 4 and 5 each go up by 0.5. The other weights stay put.
The bias goes up by 0.5 as well.

```python exec
id: running-it-again-and-again-2
weights = [0.0] * 9
bias = 0.0
learning_rate = 0.5
accuracy = []    # the share of train it got right, in each epoch

for epoch in range(1, 11):
    correct = 0
    for pixels, label in train:
        guess = predict(weights, bias, pixels)
        error = label - guess
        if error != 0:
            for i in range(9):
                weights[i] += learning_rate * error * pixels[i]
            bias += learning_rate * error
        else:
            correct += 1
    accuracy.append(correct / len(train))

print(accuracy)
plt.figure()
plt.plot(range(1, 11), accuracy, marker="o")
plt.ylim(0, 1.05)
plt.xlabel("epoch")
plt.ylabel("share of train right")
plt.title("Learning, one pass at a time")
```

One pass through the twenty entries is an **epoch**. The
chart counts predictions made during each pass, just before
the possible updates. In epoch 1, 12 of the 20 predictions
are correct. The count reaches 19 in epoch 5, dips to 18 in
epoch 6 and reaches 20 in epoch 7. The first pass with no
updates is epoch 7. There are 21 updates in all.

The lab bench asks a different question. After each epoch it
holds the weights and bias fixed and checks all twenty entries.
Already after epoch 6, that end-of-pass check gives 20 out of 20.

During **training**, labelled examples can change the weights
and bias. During prediction, the fitted model uses those
numbers to choose a label for a picture.

### Your turn

Try a learning rate of `0.05` and compare the list of scores
with the run at `0.5`. Before running, predict whether the
first pass with no updates will come earlier, later or at the
same point. Afterwards, compare the bias and one weight.

```python exec
id: running-it-again-and-again-3
hint: Copy the training loop into this cell and change the learning_rate line. After the loop, print(weights) and compare the numbers with the tutorial's.
```

The plotted counts match in these two runs. The first
mistake-free pass is epoch 7 in both. The new weights and
bias are about one tenth of the original values.

Starting from zero, multiplying the learning rate by a
positive number scales every weight, the bias and the total
by the same factor in exact arithmetic. The threshold stays
at zero, so the label stays the same. Python's rounding can
affect a total very close to zero. This argument uses the
particular update rule and starting values in our experiment.

## Checking it against patterns it has never seen

The fitted model gets all twenty training entries right.
To see how the rule handles other pictures, we keep the
weights and bias fixed. The next cell builds a **test set**
of pictures that did not appear during training.

There are 84 choices of three pixels to flip for each clean
shape. `combinations(range(9), 3)` lists those choices.
The cell skips any picture already in `train`. Different
flips from the two shapes give distinct images here, since
the shapes differ at eight pixels and the two sets of flips
can account for at most six differences.

```python exec
id: checking-it-against-patterns-it-has-never-seen-1
from itertools import combinations

seen = [pixels for pixels, label in train]
test = []
for shape, label in [(PLUS, 1), (CROSS, 0)]:
    for spots in combinations(range(9), 3):
        pixels = list(shape)
        for i in spots:
            pixels[i] = 1 - pixels[i]
        if pixels not in seen:
            test.append((pixels, label))

test_correct = sum(1 for pixels, label in test if predict(weights, bias, pixels) == label)
print(len(test), "pictures it never saw")
print(test_correct, "of them right:", f"{test_correct / len(test):.2f}")
```

The printout gives 141 correct labels out of 149 test pictures,
about 95%. The training list has twenty entries, including
one repeated picture. Removing the nineteen distinct training
pictures from the 168 possibilities leaves 149.

The test score describes new pictures generated by the same
three-flip rule. A check on other kinds of changes would need
a different set of test pictures.

### Your turn

You could inspect the eight mistakes by collecting the
`(pixels, label)` pairs in `test` for which
`predict(weights, bias, pixels) != label`. Sketch one
picture in rows of three and compare its assigned label
with the output. Which black pixels push the total
towards the predicted label?

```python exec
id: checking-it-against-patterns-it-has-never-seen-2
hint: Each picture is nine numbers, read in rows of three. After three flips, some pictures are hard for a person to call too.
```

## What the model learned

We can read the weights directly. What do you expect the plus-sign
pixels to look like?

```python exec
id: what-the-model-actually-learned-1
labels = [
    "top-left", "top-middle", "top-right",
    "mid-left", "centre", "mid-right",
    "bottom-left", "bottom-middle", "bottom-right",
]
for name, w in zip(labels, weights):
    print(f"{name:>13}: {w:+.2f}")
print(f"{'bias':>13}: {bias:+.2f}")
```

Each shape has four pixels that the other shape does not have.

- All four of the plus sign's arms have a positive weight at the end:
  top-middle, mid-left, mid-right and bottom-middle. When one of these
  is lit, it pulls the total up, towards "plus".
- All four of the cross's corners have a negative weight at the end. When
  one of these is lit, it pulls the total down, towards "cross".

The two arms with weights $+2.5$ and $+0.5$ play the same role
in the clean plus. Their weights record different histories
of corrections. The practice lets you try the same examples
in reverse order and compare the final weights.

Both clean shapes have a black centre pixel. The centre
still changes during training because many examples have
a 1 there. It goes up ten times and down nine, ending at
$+0.5$. A positive weight raises the total when that pixel
is black. The final label depends on the sum of all the
active weights and the bias.

## Your world

Choose a pair of shapes and fit the same kind of model.
The cell makes twenty training entries with exactly two
pixels flipped per picture. Its test set contains the
remaining two-flip examples. In some worlds, the same
image can appear twice with different labels.

Can you write `train_perceptron(examples, learning_rate=0.5,
epochs=10)`? Use the training loop above, start at zero and
return the weights and bias. The comparison rows use
`score()` to count correct labels on the training and test
sets separately. The last row gives the size of the test set.

<div class="dl-world" data-world="living-systems">

Tracks in fresh snow: a bird's footprint, three toes shaped like a Y, or
a fox's pawprint, four pads at the corners.

```python exec
id: your-world-1--living-systems
BIRD = [1, 0, 1,
        0, 1, 0,
        0, 1, 0]    # a bird's footprint: label 1

FOX = [1, 0, 1,
       0, 0, 0,
       1, 0, 1]    # a fox's pawprint: label 0

random.seed(1)
world_train = []
for _ in range(10):
    world_train.append((noisy(BIRD, 2), 1))
    world_train.append((noisy(FOX, 2), 0))
random.shuffle(world_train)

world_seen = [pixels for pixels, label in world_train]
world_test = []
for shape, label in [(BIRD, 1), (FOX, 0)]:
    for spots in combinations(range(9), 2):
        pixels = list(shape)
        for i in spots:
            pixels[i] = 1 - pixels[i]
        if pixels not in world_seen:
            world_test.append((pixels, label))


def score(weights, bias, examples):
    """How many of the examples the model gets right."""
    return sum(1 for pixels, label in examples if predict(weights, bias, pixels) == label)


def train_perceptron(examples, learning_rate=0.5, epochs=10):
    """The training loop, as a function: returns the weights and the bias."""
    # Your code here.
```

```hint
Start with `weights = [0.0] * 9` and `bias = 0.0`. Then the loop from
"Running it again and again", without the accuracy list. End with
`return weights, bias`.
```

```inputs
score(*train_perceptron(world_train), world_train)
score(*train_perceptron(world_train), world_test)
len(world_test)
```

```solution
def train_perceptron(examples, learning_rate=0.5, epochs=10):
    """The training loop, as a function: returns the weights and the bias."""
    weights = [0.0] * 9
    bias = 0.0
    for _ in range(epochs):
        for pixels, label in examples:
            error = label - predict(weights, bias, pixels)
            for i in range(9):
                weights[i] += learning_rate * error * pixels[i]
            bias += learning_rate * error
    return weights, bias
---
The model gets 20 out of 20 training entries and 43 out of
50 test entries right. There are two distinct test images
with both labels, accounting for four entries. For example,
`[1, 0, 1, 0, 0, 0, 0, 0, 0]` is two flips from either
clean track. A single label for that image earns one point
out of two.
```

</div>

<div class="dl-world" data-world="queues-and-crowds">

People seen from above: standing in a row along a counter, or waiting
one behind the other in a single-file queue.

```python exec
id: your-world-1--queues-and-crowds
ROW = [0, 0, 0,
       1, 1, 1,
       0, 0, 0]    # people in a row: label 1

QUEUE = [0, 1, 0,
         0, 1, 0,
         0, 1, 0]    # people in a single-file queue: label 0

random.seed(1)
world_train = []
for _ in range(10):
    world_train.append((noisy(ROW, 2), 1))
    world_train.append((noisy(QUEUE, 2), 0))
random.shuffle(world_train)

world_seen = [pixels for pixels, label in world_train]
world_test = []
for shape, label in [(ROW, 1), (QUEUE, 0)]:
    for spots in combinations(range(9), 2):
        pixels = list(shape)
        for i in spots:
            pixels[i] = 1 - pixels[i]
        if pixels not in world_seen:
            world_test.append((pixels, label))


def score(weights, bias, examples):
    """How many of the examples the model gets right."""
    return sum(1 for pixels, label in examples if predict(weights, bias, pixels) == label)


def train_perceptron(examples, learning_rate=0.5, epochs=10):
    """The training loop, as a function: returns the weights and the bias."""
    # Your code here.
```

```hint
Start with `weights = [0.0] * 9` and `bias = 0.0`. Then the loop from
"Running it again and again", without the accuracy list. End with
`return weights, bias`.
```

```inputs
score(*train_perceptron(world_train), world_train)
score(*train_perceptron(world_train), world_test)
len(world_test)
```

```solution
def train_perceptron(examples, learning_rate=0.5, epochs=10):
    """The training loop, as a function: returns the weights and the bias."""
    weights = [0.0] * 9
    bias = 0.0
    for _ in range(epochs):
        for pixels, label in examples:
            error = label - predict(weights, bias, pixels)
            for i in range(9):
                weights[i] += learning_rate * error * pixels[i]
            bias += learning_rate * error
    return weights, bias
---
The model gets 19 out of 20 training entries and 46 out of
52 test entries right. Try printing `world_train[7]` and
`world_train[15]`. The same image has label 1 in one entry
and label 0 in the other. A rule using only the pixels has
to give the same answer for both, so at most 19 training
entries can match.
```

</div>

<div class="dl-world" data-world="spread">

A disease on a map of towns: spreading along a road, or out from one
town in four directions.

```python exec
id: your-world-1--spread
ROAD = [0, 0, 0,
        1, 1, 1,
        0, 0, 0]    # along a road: label 1

FOUR_WAYS = [0, 1, 0,
             1, 1, 1,
             0, 1, 0]    # out in four directions: label 0

random.seed(1)
world_train = []
for _ in range(10):
    world_train.append((noisy(ROAD, 2), 1))
    world_train.append((noisy(FOUR_WAYS, 2), 0))
random.shuffle(world_train)

world_seen = [pixels for pixels, label in world_train]
world_test = []
for shape, label in [(ROAD, 1), (FOUR_WAYS, 0)]:
    for spots in combinations(range(9), 2):
        pixels = list(shape)
        for i in spots:
            pixels[i] = 1 - pixels[i]
        if pixels not in world_seen:
            world_test.append((pixels, label))


def score(weights, bias, examples):
    """How many of the examples the model gets right."""
    return sum(1 for pixels, label in examples if predict(weights, bias, pixels) == label)


def train_perceptron(examples, learning_rate=0.5, epochs=10):
    """The training loop, as a function: returns the weights and the bias."""
    # Your code here.
```

```hint
Start with `weights = [0.0] * 9` and `bias = 0.0`. Then the loop from
"Running it again and again", without the accuracy list. End with
`return weights, bias`.
```

```inputs
score(*train_perceptron(world_train), world_train)
score(*train_perceptron(world_train), world_test)
len(world_test)
```

```solution
def train_perceptron(examples, learning_rate=0.5, epochs=10):
    """The training loop, as a function: returns the weights and the bias."""
    weights = [0.0] * 9
    bias = 0.0
    for _ in range(epochs):
        for pixels, label in examples:
            error = label - predict(weights, bias, pixels)
            for i in range(9):
                weights[i] += learning_rate * error * pixels[i]
            bias += learning_rate * error
    return weights, bias
---
The model gets 20 out of 20 training entries and 29 out of
45 test entries right. Five distinct test images appear with
both labels, giving ten entries. A rule using only the pixels
must miss at least five of the 45 entries. The fitted model
misses sixteen, so conflicting labels account for part of
the gap. Try checking the two positions that differ in
the clean patterns.
```

</div>

<div class="dl-world" data-world="space-and-physics">

A camera records two diagonal streaks. `LEFT` runs between
the top-left and bottom-right corners. `RIGHT` runs between
the other pair. These names mark the diagonals. A still
image on its own gives no direction of travel.

```python exec
id: your-world-1--space-and-physics
LEFT = [1, 0, 0,
        0, 1, 0,
        0, 0, 1]    # a streak falling to the left: label 1

RIGHT = [0, 0, 1,
         0, 1, 0,
         1, 0, 0]    # a streak falling to the right: label 0

random.seed(1)
world_train = []
for _ in range(10):
    world_train.append((noisy(LEFT, 2), 1))
    world_train.append((noisy(RIGHT, 2), 0))
random.shuffle(world_train)

world_seen = [pixels for pixels, label in world_train]
world_test = []
for shape, label in [(LEFT, 1), (RIGHT, 0)]:
    for spots in combinations(range(9), 2):
        pixels = list(shape)
        for i in spots:
            pixels[i] = 1 - pixels[i]
        if pixels not in world_seen:
            world_test.append((pixels, label))


def score(weights, bias, examples):
    """How many of the examples the model gets right."""
    return sum(1 for pixels, label in examples if predict(weights, bias, pixels) == label)


def train_perceptron(examples, learning_rate=0.5, epochs=10):
    """The training loop, as a function: returns the weights and the bias."""
    # Your code here.
```

```hint
Start with `weights = [0.0] * 9` and `bias = 0.0`. Then the loop from
"Running it again and again", without the accuracy list. End with
`return weights, bias`.
```

```inputs
score(*train_perceptron(world_train), world_train)
score(*train_perceptron(world_train), world_test)
len(world_test)
```

```solution
def train_perceptron(examples, learning_rate=0.5, epochs=10):
    """The training loop, as a function: returns the weights and the bias."""
    weights = [0.0] * 9
    bias = 0.0
    for _ in range(epochs):
        for pixels, label in examples:
            error = label - predict(weights, bias, pixels)
            for i in range(9):
                weights[i] += learning_rate * error * pixels[i]
            bias += learning_rate * error
    return weights, bias
---
The model gets 20 out of 20 training entries and 38 out of
50 test entries right. Two distinct test images appear with
both labels. Each pair forces one miss, even if a rule
classified every other image correctly. The centre is shared
by both clean streaks. You could compare the four corner
weights to see how this model scores the two diagonals.
```

</div>

## Lab bench

The lab bench lets you compare the effect of changing one
setting at a time. Each printed training score uses the
weights and bias at the end of that pass. The last line
scores the model on the examples held back from training.

```python exec
id: lab-bench-1
FLIPS = 3             # pixels switched in each messy picture
PER_SHAPE = 10        # messy training pictures of each shape
LEARNING_RATE = 0.5
EPOCHS = 10
SEED = 1              # change it for a different set of training pictures

random.seed(SEED)
lab_train = []
for _ in range(PER_SHAPE):
    lab_train.append((noisy(PLUS, FLIPS), 1))
    lab_train.append((noisy(CROSS, FLIPS), 0))
random.shuffle(lab_train)

lab_weights, lab_bias = [0.0] * 9, 0.0
for epoch in range(1, EPOCHS + 1):
    for pixels, label in lab_train:
        error = label - predict(lab_weights, lab_bias, pixels)
        for i in range(9):
            lab_weights[i] += LEARNING_RATE * error * pixels[i]
        lab_bias += LEARNING_RATE * error
    right = sum(1 for pixels, label in lab_train if predict(lab_weights, lab_bias, pixels) == label)
    print(f"after epoch {epoch}: {right} of {len(lab_train)} training pictures right")

lab_seen = [pixels for pixels, label in lab_train]
lab_test = []
for shape, label in [(PLUS, 1), (CROSS, 0)]:
    for spots in combinations(range(9), FLIPS):
        pixels = list(shape)
        for i in spots:
            pixels[i] = 1 - pixels[i]
        if pixels not in lab_seen:
            lab_test.append((pixels, label))
right = sum(1 for pixels, label in lab_test if predict(lab_weights, lab_bias, pixels) == label)
print(f"never seen: {right} of {len(lab_test)} right")
```

Choose a comparison to investigate.

1. Try `FLIPS = 4`. Look for an image with conflicting labels.
   The clean shapes differ at eight positions, so four flips
   from each can give the same picture.
2. Try `PER_SHAPE = 2` and compare the training and test scores.
   A change in the training set also changes which pictures
   the code holds back. Compare fractions when set sizes differ.
3. Keep the training examples fixed and compare ten passes
   with a hundred. Check the end-of-pass scores and the final
   test score to see whether more passes helped.

## Where to read more

Rosenblatt, F. (1958). *The Perceptron: A Probabilistic Model for
Information Storage and Organization in the Brain.* Psychological
Review, 65(6), 386–408. This is the original paper. The `predict()` rule
and the training loop on this page are a simplified form of the
perceptron it describes, nearly seventy years before this course.

Nielsen, M. (2015). *Neural Networks and Deep Learning*.
<http://neuralnetworksanddeeplearning.com/>. It is a free online book.
Chapter 1 starts from exactly this kind of small example, which you can
check by hand. It moves towards a real handwritten-digit classifier, and
it shows all the arithmetic in between.

Spanning Tree (2025). *Perceptrons: The First Trainable Neural Networks.*
<https://www.youtube.com/watch?v=Ip6RIHwi21c>. Brian Yu tells the story of
Frank Rosenblatt's perceptron, from 1957, and shows how it learns: each
time it gets an example wrong, it moves its weights a little. The video
is about twelve minutes long.
