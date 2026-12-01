---
title: "Edges in every direction: finding where a picture changes"
year: "2026-2027"
version: 2026.12.01.1
---

# Edges in every direction: finding where a picture changes

In [Kernels at work](tutorial:kernels-at-work), we chose weights that
respond to differences between neighbouring pixels. We could also
arrange the weights to distinguish changes in one direction from
changes in another. How much could we learn about the outlines of
objects by combining those directional responses?

![The practice picture, showing only the edges that run up and down, as thick black bars.](up-and-down-edges.png)

![The cube on a table, drawn as thick black outlines.](the-cube-outline.png)

![The outline of the same cube after smoothing, with no stray dots and thinner lines.](a-clean-outline.png)

We will develop two functions that help us turn those responses into
an outline, then investigate how the same process behaves when we
introduce noise.

## Edges that run one way

Imagine moving along a row of a picture that crosses the vertical
edge of a dark object. The values might be 0, 0, 0, 3, 3, 3.
Although the edge runs vertically, the change in ink occurs as we
move horizontally across it.

A kernel with negative weights on the left and positive weights on
the right can detect that change. If the weights add up to zero,
there will be no response in an area where all the values agree.
Arranging the same weights above and below the centre instead gives
us a kernel that detects changes between rows.

The first cell below constructs a small practice picture containing
two rectangles and a slanted line. The second defines our two
directional kernels.

```python exec
id: practice-1
# PROVIDED. A small picture to practise on: a block, a smaller block and a slanted line.
practice = make_canvas(30, 30)
paint_rectangle(practice, 4, 4, 15, 18)
paint_rectangle(practice, 20, 20, 26, 27)
paint_line(practice, 0.5, 10, 18, 29)
show_picture(practice)
```

```python exec
id: edge-kernels-1
vertical_edges = [[-1, 0, 1],
                  [-1, 0, 1],
                  [-1, 0, 1]]
horizontal_edges = [[-1, -1, -1],
                    [ 0,  0,  0],
                    [ 1,  1,  1]]
```

What parts of the picture would each kernel reveal? In the next
cell, we can apply them separately, comparing our results with
the two images below. As on the earlier kernel page, we will need
to decide how to display negative responses.

![The practice picture with only its up and down edges, as black bars on the left and right of the large block and short strokes on the small one.](up-and-down-edges.png)

![The practice picture with only its across edges, as black bars along the top and bottom of the large block and the small one.](across-edges.png)

```python exec
id: edge-kernels-2
# Your edges, up and down and across
```

```solution
needs: setup/painting/toolkit.py
# PROVIDED. A small picture to practise on: a block, a smaller block and a slanted line.
practice = make_canvas(30, 30)
paint_rectangle(practice, 4, 4, 15, 18)
paint_rectangle(practice, 20, 20, 26, 27)
paint_line(practice, 0.5, 10, 18, 29)
show_picture(practice)

vertical_edges = [[-1, 0, 1],
                  [-1, 0, 1],
                  [-1, 0, 1]]
horizontal_edges = [[-1, -1, -1],
                    [ 0,  0,  0],
                    [ 1,  1,  1]]

show_picture(absolute(convolve(practice, vertical_edges)), darkest=3)
show_picture(absolute(convolve(practice, horizontal_edges)), darkest=3)
---
Both kernels have weights that sum to zero, so a region of constant
ink gives a response of zero. Taking the absolute value turns negative
responses into positive magnitudes, allowing changes in either direction
to appear in the displayed image.
```

Although taking absolute values makes both signs visible, the sign
itself tells us something about the direction of a change. The
next experiment displays the range of signed responses and lets
us compare the picture before and after the absolute-value operation.

```python exec
id: edge-kernels-3
response = convolve(practice, vertical_edges)
print("most negative:", min(min(row) for row in response))
print("most positive:", max(max(row) for row in response))
show_picture(response, darkest=3)                  # the negative numbers vanish
show_picture(absolute(response), darkest=3)
```

```predict
type: choice

What will the cell print for the most negative number?

- 0, because a kernel cannot give a negative number
  - A weight of -1 times a square with ink gives a negative number.
- A negative number, such as -4
- The same as the most positive number, with the sign changed
```

Could we arrange weights to respond to changes across a diagonal
rather than a horizontal or vertical axis? The following kernel
gives us one possibility to explore. How could we construct another
that responds more strongly to the opposite diagonal?

```python exec
id: edge-kernels-4
diagonal = [[ 0,  1,  1],
            [-1,  0,  1],
            [-1, -1,  0]]
show_picture(absolute(convolve(practice, diagonal)), darkest=3)
print(sum(sum(row) for row in diagonal), "is the sum of the weights")
```

## How strong is the edge?

Each directional kernel measures a different component of the change
in ink around a pixel. If we apply both kernels, we obtain a pair of
numbers at each valid window position: one describes the horizontal
change and the other the vertical change.

We can interpret the pair $(a,b)$ as the components of a vector.
Its length, given by $\sqrt{a^2+b^2}$, provides a measure of how
strongly the picture changes near that position, regardless of
direction.

Our function `combine(first, second)` should return a new canvas
whose values are these magnitudes. The two input canvases should
have the same non-empty rectangular shape, and their values should
describe responses at corresponding positions.

```python exec
id: combine-1
toolkit: yes
expect: combine([[3, 0]], [[4, 0]]) == [[5.0, 0.0]]
import math
def combine(first, second):
    """A new canvas where each square is the length of the pair (a, b), with a from the first canvas and b from the second."""
    # Inputs: two canvases of the same size. Returns: a new canvas of that size.
    # How is the length of a pair found? Which function in math helps?
    # Which of your functions makes a blank canvas?
    ...
```

```python toolkit-reference
for: combine-1
import math
def combine(first, second):
    result = make_canvas(len(first), len(first[0]))
    for row in range(len(first)):
        for column in range(len(first[0])):
            a = first[row][column]
            b = second[row][column]
            result[row][column] = math.sqrt(a * a + b * b)     # the length of the pair (a, b)
    return result
```

```hint
after: 3 errors
The pair (3, 4) has the length 5. What does your function give for the
squares of two canvases that hold 3 and 4?
```

```solution
import math
def combine(first, second):
    result = make_canvas(len(first), len(first[0]))
    for row in range(len(first)):
        for column in range(len(first[0])):
            a = first[row][column]
            b = second[row][column]
            result[row][column] = math.sqrt(a * a + b * b)     # the length of the pair (a, b)
    return result
---
The two responses describe changes along the horizontal and vertical
axes. Treating them as the components of a vector, we can use
Pythagoras to calculate its magnitude. The sign of either component
does not affect that magnitude.
```

Once we have a picture of edge strengths, we can choose how much
change counts as an edge. A *threshold* converts a range of numbers
into a decision: values at or above the chosen level become one,
and the remaining values become zero.

How could we express that decision in a function that returns
a new canvas, leaving the original strengths available for other
experiments?

```python exec
id: threshold-1
toolkit: yes
expect: threshold([[1, 2, 3]], 2) == [[0, 1, 1]] and threshold([[5]], 6) == [[0]]
def threshold(canvas, level):
    """A new canvas of 0 and 1. A square becomes 1 where the original number is at least level."""
    # Returns: a new canvas of 0 and 1.
    # In words: a square becomes 1 where the original number is at least level, and stays 0 elsewhere.
    ...
```

```python toolkit-reference
for: threshold-1
def threshold(canvas, level):
    result = make_canvas(len(canvas), len(canvas[0]))
    for row in range(len(canvas)):
        for column in range(len(canvas[0])):
            if canvas[row][column] >= level:
                result[row][column] = 1
    return result
```

```hint
after: 3 errors
A square that equals the level should become 1. Does yours, or does it
need to be bigger?
```

```solution
def threshold(canvas, level):
    result = make_canvas(len(canvas), len(canvas[0]))
    for row in range(len(canvas)):
        for column in range(len(canvas[0])):
            if canvas[row][column] >= level:
                result[row][column] = 1
    return result
---
Using `>= level` includes a value exactly equal to the threshold.
The output contains ones and zeros, while the original magnitudes
remain available for another choice of threshold.
```

The three images below illustrate the difference between displaying
the strengths themselves and keeping only the responses above a
chosen threshold. Which details would you expect to disappear as
the threshold increases?

![The strength of the edges in the practice picture, in black and grey outlines.](edge-strength.png)

![The same edges kept where the strength reaches 1, as a thick black outline.](strength-at-1.png)

![The same edges kept where the strength reaches 3, as a thinner outline with gaps at the corners.](strength-at-3.png)

```python exec
id: strength-1
# Your strength picture, and your outlines
```

```solution
needs: setup/painting/toolkit.py
# PROVIDED. A small picture to practise on: a block, a smaller block and a slanted line.
practice = make_canvas(30, 30)
paint_rectangle(practice, 4, 4, 15, 18)
paint_rectangle(practice, 20, 20, 26, 27)
paint_line(practice, 0.5, 10, 18, 29)
show_picture(practice)

vertical_edges = [[-1, 0, 1],
                  [-1, 0, 1],
                  [-1, 0, 1]]
horizontal_edges = [[-1, -1, -1],
                    [ 0,  0,  0],
                    [ 1,  1,  1]]

across = convolve(practice, vertical_edges)
up = convolve(practice, horizontal_edges)
strength = combine(across, up)
print("strongest edge:", round(max(max(row) for row in strength), 2))
show_picture(strength, darkest=3)
show_picture(threshold(strength, 1))
show_picture(threshold(strength, 3))
---
The two directional responses are combined before choosing a threshold.
The lower threshold includes both weak and strong responses, whereas
the higher threshold retains only the stronger ones. Some genuine
edges may disappear along with the weaker responses.
```

We can now apply the same operations to the cube from the previous
series. Instead of choosing a threshold by appearance alone, we
could compare the number of retained squares at several levels.

![The cube on a table drawn as thick black outlines.](the-cube-outline.png)

```python exec
id: strength-2
picture = cube_picture()
# Your outline of the cube
```

```solution
needs: setup/painting/toolkit.py
picture = cube_picture()
vertical_edges = [[-1, 0, 1],
                  [-1, 0, 1],
                  [-1, 0, 1]]
horizontal_edges = [[-1, -1, -1],
                    [ 0,  0,  0],
                    [ 1,  1,  1]]
across = convolve(picture, vertical_edges)
up = convolve(picture, horizontal_edges)
strength = combine(across, up)
show_picture(threshold(strength, 3))
for level in [0.5, 2, 4, 6]:
    outline = threshold(strength, level)
    print(level, "keeps", sum(sum(row) for row in outline), "squares")
---
For each threshold, summing the binary outline counts the retained
squares. Increasing the threshold cannot increase that count, since
any square retained at the higher level also satisfies the lower one.
```

## Edges in a noisy picture

A camera may introduce small variations in the values of neighbouring
pixels, even when those pixels represent the same surface. Since an
edge kernel responds to changes in the picture, it may detect these
variations as well as the boundaries of objects.

In the series on chance, we used averaging to make noise less
visible. Here we will try a smoothing kernel that gives greater
weight to pixels near the centre of its window, while keeping the
sum of all the weights at one.

How would smoothing affect the outline of our noisy cube? The two
pictures below use the same noise and threshold, but the second
has been smoothed before finding its edges.

![The outline of the noisy cube, with many stray black dots around it.](a-noisy-outline.png)

![The outline of the same cube after smoothing, with no stray dots and thinner lines.](a-clean-outline.png)

```python exec
id: noisy-edges-1
picture = cube_picture()
smooth = [[1 / 16, 2 / 16, 1 / 16],
          [2 / 16, 4 / 16, 2 / 16],
          [1 / 16, 2 / 16, 1 / 16]]
# Your noisy cube and its two outlines
```

```solution
needs: setup/painting/toolkit.py
picture = cube_picture()
vertical_edges = [[-1, 0, 1],
                  [-1, 0, 1],
                  [-1, 0, 1]]
horizontal_edges = [[-1, -1, -1],
                    [ 0,  0,  0],
                    [ 1,  1,  1]]
smooth = [[1 / 16, 2 / 16, 1 / 16],
          [2 / 16, 4 / 16, 2 / 16],
          [1 / 16, 2 / 16, 1 / 16]]
noisy = [row[:] for row in picture]
add_noise(noisy, 0.1, 5)
across = convolve(noisy, vertical_edges)
up = convolve(noisy, horizontal_edges)
show_picture(threshold(combine(across, up), 3))          # edges of the noisy picture

cleaned = convolve(noisy, smooth)
across = convolve(cleaned, vertical_edges)
up = convolve(cleaned, horizontal_edges)
show_picture(threshold(combine(across, up), 3))          # blur first, then find the edges
---
Smoothing distributes the contribution of an isolated speck across
its neighbours, reducing the abrupt changes that an edge kernel would
otherwise detect. Genuine edges also become less abrupt, however, so
smoothing changes the strength and shape of their responses. Using the
same threshold on both images lets us compare that trade-off.
```

We could repeat the experiment at different noise probabilities and
thresholds. A comparison with the outline of the original cube might
help us distinguish unwanted specks from genuine edges that were
lost through smoothing.

## Looking back

We have constructed an outline through several related calculations:
smoothing, finding directional changes, combining the responses and
choosing a threshold. Which of those operations could be combined
into a single kernel? Consider the size of the neighbourhood needed
when we apply two three-by-three kernels in succession.

As another challenge, we could investigate the direction of the
change at each position using `math.atan2(up, across)`. The resulting
angle describes the direction of greatest change, which is
perpendicular to the edge itself. How could we identify the parts
of the picture where the edge runs nearly vertically, ignoring
positions whose response is too weak to give a useful direction?

```python challenge
# Edge directions. Your toolkit has convolve, combine and threshold.
picture = cube_picture()
```

## Where to read more

Wikipedia. *Sobel operator.*
<https://en.wikipedia.org/wiki/Sobel_operator>. A related family
of directional kernels, with an explanation of how their responses
can be used to calculate edge strength and direction.
