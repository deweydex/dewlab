---
title: "Charts: choosing the right chart for your data"
year: "2026-2027"
version: 2026.09.26.1
worlds:
  exoplanets: Planets around other stars, and the ways they were found.
  dinosaurs: Dinosaurs and their fossils, what has been found, where, and how old it is.
  book-characters: The people in six novels, chapter by chapter.
  games-of-chance: Dice, cards and coins, and the games people play with them.
datasets: [exoplanets, dinosaur-genera, book-characters]
covers:
  why-draw-the-data:
    covers: [MIT-5.10]
  choosing-the-right-chart:
    covers: [MIT-5.10]
  writing-reusable-plotting-functions:
    covers: [PDP-LO8]
  how-a-chart-can-mislead:
    covers: [MIT-5.10]
  numbers-and-a-chart-together:
    covers: [MIT-5.12]
---

# Charts: choosing the right chart for your data

One year astronomers announced 260 planets. The next year they
announced 245. How could two bar charts of those figures make
the fall look small in one and dramatic in the other?

On the [Statistics](tutorial:making-sense-of-data) page, a histogram
showed two peaks in the sizes of planets. An average alone couldn't
tell us that. Here we'll explore how to choose a chart for a question,
reuse the code that draws it and check the impression it gives.

## Why draw the data?

Can four datasets have the same averages and the same spread, and still
look nothing like each other?

In 1973 the statistician Francis Anscombe put together four sets of
eleven points, each with an $x$ and a $y$ value. They're known as
*Anscombe's quartet*. The cell prints the means of $x$ and $y$ for
each set, then plots the points. Which set would you feel most
comfortable drawing a straight line through?

```python exec
id: why-visualise-1
import matplotlib.pyplot as plt

datasets = {
    "I":   {"x": [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5],
            "y": [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]},
    "II":  {"x": [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5],
            "y": [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]},
    "III": {"x": [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5],
            "y": [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]},
    "IV":  {"x": [8, 8, 8, 8, 8, 8, 8, 19, 8, 8, 8],
            "y": [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]},
}

for name in datasets:
    xs = datasets[name]["x"]
    ys = datasets[name]["y"]
    print(name, " mean x", round(sum(xs) / len(xs), 2), " mean y", round(sum(ys) / len(ys), 2))

fig, axes = plt.subplots(2, 2, figsize=(9, 7))
for ax, name in zip(axes.flat, datasets):
    ax.scatter(datasets[name]["x"], datasets[name]["y"])
    ax.set_title("Dataset " + name)
    ax.set_xlim(3, 20)
    ax.set_ylim(2, 14)
plt.tight_layout()
```

The means are almost identical. So are the standard deviations and a
measure called *correlation*. It ranges from $-1$ to $1$. The closer
it is to $1$ or $-1$, the more closely the points follow a straight
line, sloping upwards for $1$ and downwards for $-1$. A value near
zero suggests little straight-line pattern. There could still be a
curve.

In I the points lie loosely around a line. In II they trace a curve.
In III a single point stands out from an otherwise close fit. Now
imagine covering the rightmost point in IV. All the remaining points
have the same $x$ value. What would be left of the upward trend?

To put the four plots together, `plt.subplots(2, 2)` makes a grid.
Matplotlib calls each place to draw in that grid an *Axes*. The loop
uses one for each dataset, with the same scales throughout.

## Choosing the right chart

What would you like to find out about the planets? The same table of
data can give us several quite different charts.

| Chart | What it shows | A question it answers |
|---|---|---|
| Histogram | How one set of numbers is spread out | What sizes are planets? |
| *Bar chart* | Amounts compared across categories | How many planets did each method find? |
| *Line chart* | A trend along something ordered, often time | How many planets were announced each year? |
| *Scatter plot* | How two sets of numbers relate | Do planets with longer years tend to be larger? |
| *Pie chart* | The parts of a whole | What share of planets did each method find? |

A pie chart can show that one method accounts for most discoveries.
If you also want to compare two smaller shares, the lengths of bars
can be easier to judge than the angles of slices.

### A bar chart

Which methods have found the most planets? Each method is a category,
so we can give it a bar of its own. Drawing the bars horizontally with
`plt.barh` leaves room for long names.

```python exec
id: making-a-bar-chart-1
import matplotlib.pyplot as plt

planets = await load_csv("exoplanets.csv")
by_method = planets.method.value_counts()
top = by_method[:6]

plt.barh(top.index, top.values)
plt.gca().invert_yaxis()
plt.xlabel("planets found")
plt.title("How known planets were found")
```

`value_counts()` counts the planets found by each method and sorts
the counts from largest to smallest. We keep the first six and use
`invert_yaxis()` to put the largest at the top.

Transit accounts for roughly three in every four planets in the whole
file. This method detects the small dip in light when a planet passes
in front of its star.

### A line chart

How has the number of planets announced each year changed? This time
we want the counts in order of year. That's what `sort_index()` does
here, so the line will take us from the earliest year to the latest.

```python exec
id: making-a-line-chart-1
import matplotlib.pyplot as plt

per_year = planets.discovered.value_counts().sort_index()

plt.plot(per_year.index, per_year.values, marker="o")
plt.xlabel("year announced")
plt.ylabel("planets")
plt.title("Planets announced each year")
plt.grid(alpha=0.3)
```

Two peaks stand out. The archive lists 872 planets for 2014 and 1,504
for 2016. In both years astronomers announced large batches of planets
found by the Kepler telescope. The year on the chart tells us when the
discovery was announced. The observations could have taken place much
earlier.

### A scatter plot

Do planets with longer years tend to be larger? On this chart, a point
further right means a longer orbit in days. A point higher up means a
larger radius, measured in multiples of Earth's radius.

Both quantities span a wide range, so both axes use a *logarithmic*
scale. The distance from 1 to 10 is the same as the distance from 10
to 100. Which corner would you expect to have the fewest points?

```python exec
id: making-a-scatter-plot-1
import matplotlib.pyplot as plt

plt.scatter(planets.orbit_days, planets.radius_earths, s=4, alpha=0.3)
plt.xscale("log")
plt.yscale("log")
plt.xlabel("orbit, in days")
plt.ylabel("radius, in Earth radii")
plt.title("Year length against size")
```

```predict
Which corner will be nearly empty?

- Bottom right: small planets with long years
  - They are the hardest to find.
- Top left: large planets with short years
  - Giants that close to their stars seem unlikely.
- None of them
  - Planets come in every size at every distance.
```

The bottom right is sparse. A small planet blocks very little
starlight, and a long orbit gives us fewer chances to catch it passing
in front of its star. This is one way *sampling bias* can show up in
a chart. A gap in our discoveries leaves open the question of how
many such planets are out there.

At the top left are giant planets with short years, often called
*hot Jupiters*. There's also a striking horizontal band near 13 Earth
radii. What could produce so many similar values?

One clue comes from how astronomers find planets. A wobble in a star's
motion gives information about a planet's mass, but leaves its radius
uncertain. The archive estimates some radii from mass. This file
doesn't say which values are estimates, so we'd need more information
to check how much of the band that explains.

```question
id: choosing-a-chart
type: fill-in-the-blank

- How your daily step count changed over a month: a {line chart|bar chart|histogram|scatter plot}.
- The number of bugs found in each of five parts of a program: a {bar chart|line chart|histogram|scatter plot}.
- How long a website takes to answer, over 10,000 requests: a {histogram|bar chart|line chart|scatter plot}.
- Whether people who drink more coffee sleep less: a {scatter plot|histogram|bar chart|line chart}.
```

## Writing reusable plotting functions

Suppose you wanted the same style of bar chart for five different
questions. Which details would you need to supply each time?

Try using those details as the arguments to
`bar_chart(labels, values, title, xlabel)`. The aim is a horizontal
bar chart with the first label at the top.

```python exec
id: writing-reusable-plotting-functions-1
import matplotlib.pyplot as plt


def bar_chart(labels, values, title, xlabel):
    """Draw a labelled horizontal bar chart, first label at the top."""
    # Your code here


by_method = planets.method.value_counts()
bar_chart(by_method.index[:6], by_method.values[:6], "How known planets were found", "planets")
```

```hint
The earlier bar chart uses `plt.barh`, `plt.gca().invert_yaxis()`,
`plt.xlabel` and `plt.title`. Which parameters belong in each call?
Starting with `plt.figure()` gives each chart its own figure.
```

```solution
import matplotlib.pyplot as plt


def bar_chart(labels, values, title, xlabel):
    """Draw a labelled horizontal bar chart, first label at the top."""
    plt.figure()
    plt.barh(labels, values)
    plt.gca().invert_yaxis()
    plt.xlabel(xlabel)
    plt.title(title)


planets = await load_csv("exoplanets.csv")
by_method = planets.method.value_counts()
bar_chart(by_method.index[:6], by_method.values[:6], "How known planets were found", "planets")
---
With `plt.figure()` inside the function, two calls in the same cell
produce separate charts. If you decide to change where the first bar
goes, there's now one place to make that change.
```

## How a chart can mislead

The title, the scale and the years we choose can all influence what
someone takes away from a chart. How much difference can one choice
make?

### A bar that does not start at zero

Here are those two counts again, 260 planets announced in 2024 and 245
in 2025. The chart on the left starts at zero. On the right we use
`set_ylim` to show only the part above 240.

```python exec
id: mislead-truncated-axis
import matplotlib.pyplot as plt

years = ["2024", "2025"]
counts = [260, 245]

fig, (left, right) = plt.subplots(1, 2, figsize=(9, 4))
left.bar(years, counts)
left.set_title("Axis from 0")
right.bar(years, counts)
right.set_ylim(240, 262)
right.set_title("Axis from 240")

print("The real ratio:", round(260 / 245, 2))
print("On the right, 2024's bar is drawn", (260 - 240) / (245 - 240), "times as tall")
```

```predict
type: number

On the right, how many times as tall as 2025's bar will 2024's bar be
drawn?
```

The visible part of the 2024 bar spans $260 - 240 = 20$ units. For
2025 it's $245 - 240 = 5$ units. The first bar looks four times as
tall. The actual fall was 15 planets out of 260, about 6%.

When we compare bar lengths, we need to see the bars from zero.
On a line chart we often want to follow small changes in a value.
A narrower range can help with that, provided the scale is clear.

### A window chosen to tell a story

"Planet discoveries collapse by 87%!" Here are the years that headline
might use, and the whole record beside them.

```python exec
id: mislead-chosen-window
import matplotlib.pyplot as plt

per_year = planets.discovered.value_counts().sort_index()
window = per_year.loc[2016:2019]

fig, (left, right) = plt.subplots(1, 2, figsize=(10, 4))
left.plot(window.index, window.values, marker="o")
left.set_title("2016 to 2019")
right.plot(per_year.index, per_year.values, marker="o")
right.set_title("Every year")
print("2016:", per_year[2016], " 2019:", per_year[2019])
```

The count did fall by about 87%, from 1,504 in 2016 to 194 in 2019.
What does the longer record add? The headline starts its comparison
at an exceptional peak. A reader who saw only those four years might
take 2016 for a typical year.

How much of the final year does the file cover?
By {{snapshot: exoplanets}}, the archive already listed 283 planets for
2026, more than the 245 for all of 2025. Even when the last point
is high, the chart needs a note that the year is incomplete.

### Three more

- **Area and length.** Suppose a telescope finds twice as many planets
  as another. If we give it a circle twice as wide, it takes up four
  times the area. What impression would that give?
- **A logarithmic axis without a label.** Equal steps might mean 1, 10,
  100. A reader expecting equal additions could miss a large increase.
- **Correlation mistaken for cause.** Ice cream sales and swimming
  accidents can both rise in hot weather. Temperature is a possible
  *confounder*, a third factor that could help explain why two things
  vary together. The claim about cause may be in the caption.

## Numbers and a chart together

How far away is a typical planet in the archive? Would you give the
same answer using the mean distance as you would using the median?

To see where each falls, try writing `summarise(data, title)`. It
should print the mean, median and standard deviation, then draw a
histogram with dashed lines at the mean and median. The cell includes
`mean`, `median` and `std_dev` from the Statistics page.

```python exec
id: combining-statistics-and-visualisation-1
{{include: setup/data/functions.py}}

import matplotlib.pyplot as plt


def summarise(data, title):
    """Print the centre and spread of data, and draw its histogram."""
    # Your code here


distances = planets.distance_ly.dropna().tolist()
summarise(distances, "Distance from us, in light years")
```

```hint
After printing the three numbers, try `plt.hist(data, bins=50)`.
One call to `plt.axvline(mean(data), linestyle="--", label="mean")`
marks the mean. What would change for the median? `plt.legend()`
shows which line is which.
```

```solution
{{include: setup/data/functions.py}}

import matplotlib.pyplot as plt


def summarise(data, title):
    """Print the centre and spread of data, and draw its histogram."""
    print(title)
    print("  mean   ", round(mean(data), 1))
    print("  median ", round(median(data), 1))
    print("  sd     ", round(std_dev(data), 1))
    plt.figure()
    plt.hist(data, bins=50)
    plt.axvline(mean(data), color="red", linestyle="--", label="mean")
    plt.axvline(median(data), color="green", linestyle="--", label="median")
    plt.title(title)
    plt.legend()


planets = await load_csv("exoplanets.csv")
distances = planets.distance_ly.dropna().tolist()
summarise(distances, "Distance from us, in light years")
---
The mean distance is about 2,322 light years, almost twice the
median of 1,172. The standard deviation is about 4,031 light years.

Which part of the histogram accounts for that gap between the lines?
A long tail stretches past 20,000 light years. Those distant planets
pull the mean to the right, while the median still marks the halfway
point in the ordered list.
```

## Go further: the central limit theorem

Over many rolls of a fair die, you'd expect six bars of roughly equal
height. For the sum of two dice, the bars form the triangle we saw on
the [Probability](tutorial:what-are-the-chances) page. What shape do
you expect for the sum of ten?

```python exec
id: clt-dice
import random
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(11, 3.5))
for ax, dice in zip(axes, [1, 2, 10]):
    totals = []
    for trial in range(10_000):
        total = 0
        for die in range(dice):
            total = total + random.randint(1, 6)
        totals.append(total)
    ax.hist(totals, bins=range(dice, 6 * dice + 2))
    ax.set_title(str(dice) + " dice")
plt.tight_layout()
```

With ten dice the totals cluster around 35. There's a rounded peak in
the middle, with fewer and fewer rolls towards either end.

What happens if we start with something quite different? Planet radii
have two peaks. Here we pick 50 planets at random from those with a
recorded radius and find their mean radius. We repeat that 2,000
times. Each value going into this histogram is the mean of a whole
sample.

```python exec
id: clt-sample-means
import random
import matplotlib.pyplot as plt

radii = planets.radius_earths.dropna().tolist()
sample_means = []
for trial in range(2000):
    sample = random.sample(radii, 50)
    sample_means.append(sum(sample) / 50)

plt.hist(sample_means, bins=40)
plt.xlabel("mean radius of 50 planets")
plt.ylabel("samples")
print("The mean of all the radii:", round(sum(radii) / len(radii), 2))
```

The sample means usually form a single bell shape around 5.88 Earth
radii, the mean for all the recorded radii. Most samples give an
estimate close to that figure. A few come out a whole Earth radius
or more either side of it.

The *central limit theorem* helps explain why this shape turns up so
often. Imagine drawing values independently from the same population,
one with a finite mean and standard deviation. As we take larger
samples, the distribution of their means approaches a bell shape.
Here a planet can only be picked once in a sample, so the draws aren't
quite independent. The approximation works well because we pick only
50 out of more than 6,000.

If you changed the sample size from 50 to 100 in both places, would
you expect the means to spread out or cluster more tightly?

## Go further: the 68–95–99.7 rule

A *normal distribution* has a particular symmetric bell shape. About
68% of its values lie within one standard deviation of the mean,
about 95% within two and about 99.7% within three. This is the
*68–95–99.7 rule*.

How well does the rule describe the sample means? What about the time
each planet takes to orbit its star? The cell prints the shares as
decimals, so 68% appears as 0.68.

```python exec
id: rule-68-95-99
{{include: setup/data/functions.py}}


def share_within(data, how_many_sds):
    """The share of values within how_many_sds standard deviations of the mean."""
    centre = mean(data)
    spread = std_dev(data)
    inside = [value for value in data if abs(value - centre) < how_many_sds * spread]
    return len(inside) / len(data)


orbits = planets.orbit_days.dropna().tolist()
for k in [1, 2, 3]:
    print(k, "sd:  sample means", round(share_within(sample_means, k), 3),
          "  orbits", round(share_within(orbits, k), 4))
```

The shares for the sample means should be close to 0.68, 0.95 and
0.997. The exact figures vary with the samples.

For the orbits, about 99.9% are already within *one* standard
deviation of the mean. How can so many be "close"? The longest orbit
in the file is 402 million days. With a value that far out, even one
standard deviation covers over 5 million days. The bell-shaped model
is a poor fit here.

## Your world

What could a chart tell you about your world? As you read it, look for
one detail you'd want to check before writing a caption.

<div class="dl-world" data-world="exoplanets">

Are we finding planets further away than we used to? The cell groups
planets by the year their discovery was announced and works out the
median distance for each year. Can you plot those medians as a line,
using a logarithmic scale for distance?

```python exec
id: charts-your-world--exoplanets
import matplotlib.pyplot as plt

planets = await load_csv("exoplanets.csv")
median_distance = planets.groupby("discovered").distance_ly.median()
print(median_distance.loc[2014:2019])
```

```hint
The years are in `median_distance.index` and the distances in
`median_distance.values`. Try `plt.yscale("log")` after `plt.plot`.
```

```solution
import matplotlib.pyplot as plt

planets = await load_csv("exoplanets.csv")
median_distance = planets.groupby("discovered").distance_ly.median()
print(median_distance.loc[2014:2019])

plt.plot(median_distance.index, median_distance.values, marker="o")
plt.yscale("log")
plt.xlabel("year announced")
plt.ylabel("median distance, light years")
---
In the copy saved on {{snapshot: exoplanets}}, the median is about 50
light years in 1995. It's over 2,000 in 2014 and 2016, then about 400
in 2017. Would a single rising or falling line tell that story?

It helps to know which planets contributed to each point. The 1995
figure comes from one planet. In 2016 alone the archive lists more
than 1,500, many found by Kepler as it watched one patch of sky. The
telescopes we use and where we point them influence which planets
make it into the sample.
```

</div>

<div class="dl-world" data-world="dinosaurs">

How many dinosaur genera did scientists name each decade? A genus is
a group of related species. The code takes the year from `named_by`
and groups the names by decade.

Can you give each decade a bar? How much time does the last bar cover?

```python exec
id: charts-your-world--dinosaurs
import matplotlib.pyplot as plt

genera = await load_csv("dinosaur-genera.csv")
decades = {}
for name in genera.named_by:
    year = int(name.strip("()")[-4:])
    decade = year // 10 * 10
    if decade not in decades:
        decades[decade] = 0
    decades[decade] = decades[decade] + 1
print(sorted(decades.items())[-4:])
```

```hint
Use `plt.bar(list(decades.keys()), list(decades.values()), width=8)`.
The width of 8 years leaves a gap between the ten-year bars.
```

```solution
import matplotlib.pyplot as plt

genera = await load_csv("dinosaur-genera.csv")
decades = {}
for name in genera.named_by:
    year = int(name.strip("()")[-4:])
    decade = year // 10 * 10
    if decade not in decades:
        decades[decade] = 0
    decades[decade] = decades[decade] + 1
print(sorted(decades.items())[-4:])

plt.bar(list(decades.keys()), list(decades.values()), width=8)
plt.xlabel("decade named")
plt.ylabel("genera")
---
In the copy saved on {{snapshot: dinosaur-genera}}, the count climbs
from 66 in the 1970s to 457 in the 2010s. The next bar reaches 254.
Would it be fair to say the pace of naming new genera has nearly
halved?

The bar for the 2010s covers ten years. The one for the 2020s covers
less than seven. You could label the 2020s as incomplete, or compare
the same number of full years at the start of each decade.
```

</div>

<div class="dl-world" data-world="book-characters">

Can a character be absent from a scene and still get more mentions
than most of the people in it? In *Pride and Prejudice*, how often are
Mr Darcy and Mr Wickham named in each chapter?

Try plotting both lines on the same chart, with a legend. The table
includes a row even when a name never occurs in a chapter, so what
does `len(darcy)` count?

```python exec
id: charts-your-world--book-characters
import matplotlib.pyplot as plt

characters = await load_csv("book-characters.csv")
pride = characters[characters.book == "pride-and-prejudice"]
darcy = pride[pride.character == "Darcy"]
wickham = pride[pride.character == "Wickham"]
print(len(darcy), "chapters")
```

```hint
Use `plt.plot(darcy.chapter, darcy.mentions, label="Darcy")`, the same
for Wickham, then `plt.legend()`.
```

```solution
import matplotlib.pyplot as plt

characters = await load_csv("book-characters.csv")
pride = characters[characters.book == "pride-and-prejudice"]
darcy = pride[pride.character == "Darcy"]
wickham = pride[pride.character == "Wickham"]
print(len(darcy), "chapters")

plt.plot(darcy.chapter, darcy.mentions, label="Darcy")
plt.plot(wickham.chapter, wickham.mentions, label="Wickham")
plt.xlabel("chapter")
plt.ylabel("times named")
plt.legend()
---
There are 61 rows for Darcy, one for each chapter. His name comes up
in 50 of them. Wickham's name occurs most often in chapter 16, where
he tells Elizabeth his story about Darcy.

In chapter 18, the Netherfield ball, Darcy is named 41 times and
Wickham 17 times. Wickham doesn't attend the ball. His absence gives
the other characters plenty to talk about. The two lines tell us
something different from a list of guests.
```

</div>

<div class="dl-world" data-world="games-of-chance">

Which total is most likely when you roll three fair dice? The code
works through all $6^3 = 216$ equally likely outcomes. For instance,
$(1, 1, 2)$ and $(1, 2, 1)$ count separately even though they give the
same total.

Can you draw a bar for each total? How many bars share first place?

```python exec
id: charts-your-world--games-of-chance
import itertools
import matplotlib.pyplot as plt

totals = {}
for roll in itertools.product(range(1, 7), repeat=3):
    total = sum(roll)
    if total not in totals:
        totals[total] = 0
    totals[total] = totals[total] + 1
print(len(totals), "different totals")
```

```hint
Use `plt.bar(list(totals.keys()), list(totals.values()))`, then look for
the tallest bars.
```

```solution
import itertools
import matplotlib.pyplot as plt

totals = {}
for roll in itertools.product(range(1, 7), repeat=3):
    total = sum(roll)
    if total not in totals:
        totals[total] = 0
    totals[total] = totals[total] + 1
print(len(totals), "different totals")
print(totals[10], totals[11], totals[3])

plt.bar(list(totals.keys()), list(totals.values()))
plt.xlabel("total of three dice")
plt.ylabel("outcomes, of 216")
---
The two tallest bars are at 10 and 11, with 27 outcomes each. At the
ends there's only one way to make 3 and one way to make 18. The shape
is already rounder than the triangle we saw for two dice. This time
we've counted every outcome, so running the cell again gives exactly
the same heights.
```

</div>

## Good practice

Imagine someone sees your chart on its own. What will they need in
order to read it?

- A title that says what the chart shows, with labels and units where
  needed.
- Bars that start at zero and a clear indication of the scale,
  especially for a logarithmic axis.
- The same scale across charts if readers will compare heights or
  slopes directly.
- A source and date, with a note about any incomplete year or decade.
- A way to tell groups apart even if the colours look alike. Labels,
  line styles and marker shapes can help.

## Looking back

If someone showed you just the four-year chart of planet discoveries,
what would you ask to see next? How would that help you check the claim
of a collapse?

For a different challenge, think back to the wait for a six. Most waits
are short, but a few go on for a long time. What would the histogram
look like if each value were the *mean* wait for a group of players?
You could try groups of 2, 10 and 50 and see when a bell shape begins
to emerge.

```python challenge
import random
import matplotlib.pyplot as plt


def rolls_until_six():
    rolls = 1
    while random.randint(1, 6) != 6:
        rolls = rolls + 1
    return rolls


# For samples of 2, 10 and 50 players: work out 2,000 sample means,
# and draw a histogram of each.
```

In the final project you'll make two charts from the same data in your
world. How much can you change the impression a chart gives while
keeping every number accurate?

## Where to read more

Anscombe, F. J. (1973). *Graphs in Statistical Analysis.* The American
Statistician, 27(1), 17–21. The paper behind the quartet this page opens
with.

Stand-up Maths (2020). *The Datasaurus Dozen.*
<https://www.youtube.com/watch?v=iwzzv1biHv8>. Twelve sets of points with
the same means and spread, which look nothing alike when drawn, and one
of them is a dinosaur. Eight minutes.

Matplotlib development team. *Pyplot Tutorial.*
<https://matplotlib.org/stable/tutorials/pyplot.html>. The official
reference for everything this page's charts do.

CrashCourse (2018). *Charts Are Like Pasta: Data Visualization Part 1:
Crash Course Statistics #5.*
<https://www.youtube.com/watch?v=hEWY6kkBdpo>. Which chart suits which
kind of data, starting with bar charts and pie charts for categories.
About ten minutes.
