---
title: "Charts: choosing the right chart for your data — Practice"
practice_for: pictures-worth-numbers
year: "2026-2027"
version: 2026.12.16.1
worlds:
  exoplanets: Planets around other stars, and the ways they were found.
  dinosaurs: Dinosaurs and their fossils, what has been found, where, and how old it is.
  book-characters: The people in six novels, chapter by chapter.
  games-of-chance: Dice, cards and coins, and the games people play with them.
datasets: [exoplanets, dinosaur-finds, book-characters]
---

# Charts: choosing the right chart for your data — Practice

Two companies have 23% and 27% of a market. Which chart would make
the gap easiest to see? As you work through these examples, it's worth
asking what you'd like a reader to be able to compare.

## Tools

The `bars()` function draws a labelled bar chart. It returns `ax`, the
part of the figure where the bars are drawn, so you can change the
chart later. For example, you could save the result as `ax` and add a
horizontal line at 15 tickets with `ax.axhline(15)`.

```python exec
id: tools-1
import matplotlib.pyplot as plt


def bars(labels, values, title="", ylabel=""):
    """Draw a labelled bar chart, and return its axes."""
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(labels, values)
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", alpha=0.3)
    return ax


bars(["Mon", "Tue", "Wed", "Thu", "Fri"], [12, 19, 8, 22, 15],
     title="Support tickets", ylabel="tickets")
```

## Choosing a chart

More than one chart may work. For the last example, imagine you want
to compare four companies whose shares are close together.

```question
id: charts-which-chart
type: fill-in-the-blank

- Sales in each of six regions: a {bar chart|line chart|histogram|scatter plot}.
- Visits to a website on each day of a year: a {line chart|bar chart|histogram|scatter plot}.
- Height against weight for 200 people: a {scatter plot|line chart|bar chart|histogram}.
- The spread of exam marks in a class: a {histogram|bar chart|line chart|scatter plot}.
- The market share of four companies: a {bar chart|pie chart|line chart|histogram}.
```

**1.** How would a bar chart help you compare the two shares of 23%
and 27%?

<details class="dl-answer"><summary>answer</summary>

With bars that start at zero, you can compare the heights directly.
The gap of four percentage points can be hard to judge from two slices
of a pie, especially if they're on opposite sides.

</details>

**2.** Suppose you draw a line joining the sales figures for Leinster,
Munster and Connacht. What would happen if you changed the order of the
provinces?

<details class="dl-answer"><summary>answer</summary>

You could turn a rise into a fall just by swapping the positions of
two provinces. The sales figures have stayed the same. A line suggests
a sequence, which makes sense for sales over time. Here a bar for each
province lets us compare the figures in any order.

</details>

**3.** A bar chart and a histogram can look very similar. What would
you look for on the horizontal axis to tell them apart?

<details class="dl-answer"><summary>answer</summary>

On a bar chart you might see a category for each school. On a
histogram of exam marks, each bar covers a range of marks, called a
*bin*. The bins follow one another in numerical order. Their bars
usually touch, though an empty bin can leave a gap.

</details>

**4.** You have five years of monthly sales for three products. How
could you show when one product overtook another? What if you wanted
to compare how quickly sales grew?

<details class="dl-answer"><summary>answer</summary>

With three labelled lines on the same axes, a crossing shows where
the order changed. To compare growth from different starting points,
you could plot each product's percentage change since the first month,
provided each had some sales that month.

</details>

## Reading charts

**5.** A news graphic compares the number of planets found by two
telescopes. One found twice as many and gets a circle twice as wide.
How do the areas of the two circles compare?

<details class="dl-answer"><summary>answer</summary>

The larger circle covers four times the area. Doubling the width also
doubles the height. A bar chart offers a way to show the same counts
with bars of equal width, one twice as tall as the other.

</details>

**6.** If you know $x$, you can work out $y = x^2$ exactly. Does that
guarantee a strong correlation? Here $x$ runs from $-3$ to $3$.

```python exec
id: charts-zero-correlation
import statistics

xs = list(range(-3, 4))
ys = [x * x for x in xs]
print(ys)
print("correlation:", statistics.correlation(xs, ys))
```

```predict
type: number
tolerance: 0.05

What correlation will it print?
```

<details class="dl-answer"><summary>why</summary>

It prints 0.0. As $x$ increases from $-3$ to 0, $y$ falls from 9 to 0.
Then it climbs back to 9. Correlation measures how closely the points
follow a straight line. Here the two sides of the curve balance each
other out.

</details>

## Making them

**7.** Can you plot $y = x^2$ and $y = 2^x$ on one pair of axes, for $x$
from 0 to 10, with a legend? Where do they cross?

```python exec
id: charts-two-curves
import matplotlib.pyplot as plt

xs = list(range(11))
```

```hint
Use `plt.plot(xs, [x ** 2 for x in xs], label="x squared")`, the same
for `2 ** x`, then `plt.legend()`.
```

```solution
import matplotlib.pyplot as plt

xs = list(range(11))
plt.plot(xs, [x ** 2 for x in xs], label="x squared")
plt.plot(xs, [2 ** x for x in xs], label="2 to the power x")
plt.legend()
plt.grid(alpha=0.3)
---
The lines meet at $x = 2$ and $x = 4$. Those crossings can be hard to
see on this scale. Try `plt.xlim(0, 5)` and `plt.ylim(0, 35)` for a closer
look.

By $x = 10$, $x^2$ is 100 and $2^x$ is 1,024. Each increase of 1 in $x$
doubles $2^x$. That repeated doubling is an example of *exponential*
growth.
```

**8.** Back on the full chart from 0 to 10, what happens when you add
`plt.yscale("log")`? Where has the first point of $y = x^2$ gone?

<details class="dl-answer"><summary>answer</summary>

On a logarithmic scale, doubling a value always takes you the same
distance up the axis. That makes $2^x$ a straight line. The line for
$x^2$ bends and gradually flattens.

At $x = 0$, $x^2$ is zero. Each step down from 1 to 0.1 to 0.01 divides
by ten. You can keep going like that indefinitely without reaching
zero, so there's nowhere on this scale to put the point.

</details>

**9.** How could you write a function to draw a scatter plot on its
own or as one of two plots side by side?

The optional argument `ax` gives the function a place to draw. If the
caller leaves it out, the function should create a chart. In either
case, add the title and axis labels and return `ax`.

```python exec
id: charts-scatter-function
import matplotlib.pyplot as plt


def scatter(xs, ys, title="", xlabel="", ylabel="", ax=None):
    """A labelled scatter plot. Pass ax to draw onto an existing chart."""
    # Your code here


fig, (left, right) = plt.subplots(1, 2, figsize=(9, 4))
scatter([1, 2, 3], [2, 4, 5], title="Left", ax=left)
scatter([1, 2, 3], [5, 3, 1], title="Right", ax=right)
```

```hint
When `ax` is `None`, make one with `fig, ax = plt.subplots()`. Then use
`ax.scatter`, `ax.set_title`, `ax.set_xlabel` and `ax.set_ylabel`, and
return `ax`.
```

```solution
import matplotlib.pyplot as plt


def scatter(xs, ys, title="", xlabel="", ylabel="", ax=None):
    """A labelled scatter plot. Pass ax to draw onto an existing chart."""
    if ax is None:
        fig, ax = plt.subplots()
    ax.scatter(xs, ys)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    return ax


fig, (left, right) = plt.subplots(1, 2, figsize=(9, 4))
scatter([1, 2, 3], [2, 4, 5], title="Left", ax=left)
scatter([1, 2, 3], [5, 3, 1], title="Right", ax=right)
---
Try a third call without `ax`. The two existing calls use the left
and right panels of the same figure. The new one gets a figure of its
own. Returning `ax` lets you make further changes, as with `bars()`.
```

## Your world

**10.** What would you be willing to say about your world on the
evidence of one chart?

<div class="dl-world" data-world="exoplanets">

Each year from 1995 onwards, what share of the newly announced planets
did astronomers find by transit? A transit happens when a planet passes
in front of its star as seen from Earth, dimming the light we receive.

The comparison with `"Transit"` gives `True` or `False` for each planet.
Taking the mean counts each `True` as 1 and each `False` as 0. Can you
plot the resulting shares as a line chart?

```python exec
id: charts-world--exoplanets
import matplotlib.pyplot as plt

planets = await load_csv("exoplanets.csv")
recent = planets[planets.discovered >= 1995]
transit_share = (recent.method == "Transit").groupby(recent.discovered).mean()
print(transit_share.loc[2014:2018].round(2))
```

```hint
`transit_share.index` is the years and `transit_share.values` the
shares. `plt.plot` joins them.
```

```solution
import matplotlib.pyplot as plt

planets = await load_csv("exoplanets.csv")
recent = planets[planets.discovered >= 1995]
transit_share = (recent.method == "Transit").groupby(recent.discovered).mean()
print(transit_share.loc[2014:2018].round(2))

plt.plot(transit_share.index, transit_share.values, marker="o")
plt.ylim(0, 1)
plt.xlabel("year announced")
plt.ylabel("share found by transit")
---
In 2014 the share was about 0.93, or 93 in every 100 planets announced.
In 2016 it reached 0.95. Both years saw large batches of discoveries
from the Kepler telescope. In 2015 the share was closer to 0.64.

The axis runs from 0 to 1, the full range of possible shares. What
else would you need to know to work out how many planets each share
represents?
```

</div>

<div class="dl-world" data-world="dinosaurs">

How far north or south were the fossils in this file found? A histogram
of latitude can cover the whole range from the South Pole at −90° to
the North Pole at 90°. What share of the finds are north of the equator?

```python exec
id: charts-world--dinosaurs
import matplotlib.pyplot as plt

finds = await load_csv("dinosaur-finds.csv", keep_default_na=False)
print(len(finds), "finds")
```

```hint
`plt.hist(finds.lat, bins=36, range=(-90, 90))` gives bins five degrees
wide. `(finds.lat > 0).mean()` is the share north of the equator.
```

```solution
import matplotlib.pyplot as plt

finds = await load_csv("dinosaur-finds.csv", keep_default_na=False)
print(len(finds), "finds")
print("north of the equator:", round((finds.lat > 0).mean(), 2))

plt.hist(finds.lat, bins=36, range=(-90, 90))
plt.xlabel("latitude, degrees")
plt.ylabel("finds")
---
In the copy saved on {{snapshot: dinosaur-finds}}, about 88% of the
finds are north of the equator. Most fall between 30° and 55° north.

What could explain that concentration? We're looking at places where
people have found fossils. It matters where the right rocks are exposed
and where people have looked. The coordinates also give us today's
locations, and the continents have moved since those dinosaurs lived.
```

</div>

<div class="dl-world" data-world="book-characters">

Whose name comes up most often in one of these novels? The cell starts
with *Frankenstein*. You can replace `"frankenstein"` with any title in
the printed list.

A horizontal bar chart could show the total mentions of each name,
with the largest count at the top. Would you expect the main character
to come first?

```python exec
id: charts-world--book-characters
import matplotlib.pyplot as plt

characters = await load_csv("book-characters.csv")
print(list(characters.book.unique()))
book = characters[characters.book == "frankenstein"]
```

```hint
`book.groupby("character").mentions.sum().sort_values()` gives the
totals, smallest first. `plt.barh` draws the first at the bottom, so the
largest is at the top.
```

```solution
import matplotlib.pyplot as plt

characters = await load_csv("book-characters.csv")
print(list(characters.book.unique()))
book = characters[characters.book == "frankenstein"]
totals = book.groupby("character").mentions.sum().sort_values()
print(totals)

plt.barh(totals.index, totals.values)
plt.xlabel("times named")
---
In *Frankenstein*, Elizabeth comes first with 92 mentions, followed by
Clerval and Justine. Victor tells much of the story, yet his name
appears only 28 times. Every time he calls himself "I", the count
stays the same.

Who's missing from the chart altogether? The creature has no name of
his own, so there's no row for him. That's a reason to be careful about
using the number of mentions as a measure of a character's importance.
```

</div>

<div class="dl-world" data-world="games-of-chance">

The code finds the chance of each total in two ways. It counts all
36 equally likely outcomes for two fair dice, then simulates 1,000
rolls.

Can you show both results on one chart? Use a bar for each exact
probability and a dot for the share of rolls that gave that total.
Which dot is furthest from the top of its bar?

```python exec
id: charts-world--games-of-chance
import itertools
import random
import matplotlib.pyplot as plt

outcomes = list(itertools.product(range(1, 7), repeat=2))
totals = list(range(2, 13))
counted = [len([roll for roll in outcomes if sum(roll) == total]) / 36 for total in totals]

rolled = {}
for total in totals:
    rolled[total] = 0
for roll in range(1000):
    total = random.randint(1, 6) + random.randint(1, 6)
    rolled[total] = rolled[total] + 1
```

```hint
Use `plt.bar(totals, counted)` for the bars, then
`plt.plot(totals, [rolled[t] / 1000 for t in totals], "o", color="black")`
for the dots, with `"o"` meaning dots and no line.
```

```solution
import itertools
import random
import matplotlib.pyplot as plt

outcomes = list(itertools.product(range(1, 7), repeat=2))
totals = list(range(2, 13))
counted = [len([roll for roll in outcomes if sum(roll) == total]) / 36 for total in totals]

rolled = {}
for total in totals:
    rolled[total] = 0
for roll in range(1000):
    total = random.randint(1, 6) + random.randint(1, 6)
    rolled[total] = rolled[total] + 1

plt.bar(totals, counted, label="counted")
plt.plot(totals, [rolled[t] / 1000 for t in totals], "o", color="black", label="rolled")
plt.xlabel("total of two dice")
plt.ylabel("share")
plt.legend()
---
The biggest gap can move from one total to another each time you run
the simulation. The same gap can also look quite different depending
on the height of the bar. Five extra rolls are a much larger share
of the 28 or so twos we'd expect than of the 167 or so sevens.

What happens if you try 100,000 rolls? Remember to change the number
you divide by as well. As the number of rolls grows, the shares tend
to settle closer to the exact probabilities. That's the law of large
numbers.
```

</div>

## From earlier

**11.** From *Statistics*. A few very long waits give a histogram a
long tail to the right. Where would you expect to see the mean wait
in relation to the median?

<details class="dl-answer"><summary>answer</summary>

I'd expect the mean to be further right. Imagine doubling just the
longest wait. The total waiting time goes up, and so does the mean.
The wait in the middle of the ordered list stays where it was.

</details>

**12.** From *Probability*. In the example of a million people taking
a medical test, 99 people who had the condition tested positive and 1
tested negative. Of those without the condition, 9,999 tested positive
and 989,901 tested negative.

Imagine a bar for each of those four groups. If you wanted to know
what share of the positive results were correct, which bars would
you need? How easily could you compare them?

<details class="dl-answer"><summary>answer</summary>

The bar for 989,901 takes up almost the full height of the chart. The
two bars we need, 99 and 9,999, barely rise above the axis.

A second chart titled *People who tested positive* could show just
those two groups. Of the 10,098 people who tested positive, 99 had the
condition. That's just under 1%.

</details>

**13.** From *Counting*. Draw a bar chart of $C(10, k)$ for $k$ from 0 to
10. What shape is it, and where have you seen it before?

<details class="dl-answer"><summary>answer</summary>

The bars climb from 1 to 252 at $k = 5$ and fall back to 1 in the
same steps. These are the entries in row 10 of Pascal's triangle,
counting the top as row 0.

Each entry counts the ways to get exactly $k$ heads in ten coin
tosses. With a fair coin and independent tosses, dividing each count
by $2^{10}$ gives the probability of that many heads. The heights
change, but the shape of the chart stays the same.

</details>
