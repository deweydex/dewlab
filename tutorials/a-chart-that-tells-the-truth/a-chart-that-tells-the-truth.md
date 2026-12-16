---
title: "Make it: a chart that tells the truth, and one that lies"
year: "2026-2027"
version: 2026.12.16.1
worlds:
  exoplanets: Planets around other stars, and the ways they were found.
  dinosaurs: Dinosaurs and their fossils, what has been found, where, and how old it is.
  book-characters: The people in six novels, chapter by chapter.
  games-of-chance: Dice, cards and coins, and the games people play with them.
datasets: [exoplanets, dinosaur-genera, dinosaur-finds, book-characters]
---

# Make it: a chart that tells the truth, and one that lies

How could you make a small change look dramatic without changing a
single number? In this project you'll use the same data to make two
charts. One gives a fair answer to a question you care about. The other
invites a reader to draw the wrong conclusion.

Part of the experiment is in the writing. What could a newspaper say
under each chart, and how much of that claim would the figures support?

## A first step

The exoplanet archive lists 260 planets announced in 2024 and 245 in
2025. How big a fall does that look like in each chart?

```python exec
id: a-first-step-1
import matplotlib.pyplot as plt

labels = ["2024", "2025"]
values = [260, 245]

fig, (true_chart, false_chart) = plt.subplots(1, 2, figsize=(9, 4))
true_chart.bar(labels, values)
true_chart.set_title("Axis from zero")
false_chart.bar(labels, values)
false_chart.set_ylim(240, max(values) + 2)
false_chart.set_title("Axis cut")
```

On the right, the scale starts at 240. Only the last 20 units of one bar
and the last 5 of the other are visible. One looks four times as tall,
though the count fell by just 15 planets, about 6%.

You can try the same trick with two different positive counts from your
world. Change `labels` and `values` together. In `set_ylim`, replace
`240` with a number above zero and just below the smaller count so
that part of each bar stays in view.

## Make it yours

Here are four things to bring together in your project.

1. **A chart that tells the truth.** Which comparison would help a reader
   answer your question? Give the chart a title, label the axes with
   units where needed and say where the data came from.
2. **A chart that lies.** Keep the numbers accurate. You might change the
   scale, choose a particular stretch of time or leave out a group.
3. **A caption for each chart.** What might a reader take away from each
   one? Try putting that into a single sentence.
4. **A limit to each claim.** Even a carefully drawn chart can leave
   something out. Who or what might be missing from the data? Could
   chance or another explanation account for the pattern?

<div class="dl-world" data-world="exoplanets">

Do we tend to find more distant planets now than we did twenty years
ago? You could compare the median distance of the planets announced
each year. What happens to the story if you start in 2016, when the
Kepler telescope accounted for so many discoveries?

Or you could explore the sizes of planets. The archive estimates some
radii from mass. This file doesn't say which ones, so what could you
claim about how precisely we know those sizes?

```python exec
id: make-it-yours-1--exoplanets
import matplotlib.pyplot as plt

planets = await load_csv("exoplanets.csv")
print(planets.columns.tolist())
print(len(planets), "planets")
```

</div>

<div class="dl-world" data-world="dinosaurs">

Where have people found dinosaur fossils? A map of the finds could
help, especially if the caption explains what each dot represents.
What would a reader infer if you called the same map *Where dinosaurs
lived*?

For a question about time, the other table records when scientists
named each genus. How would a comparison across decades look if you
included the 2020s without saying how much of the decade had passed?

```python exec
id: make-it-yours-1--dinosaurs
import matplotlib.pyplot as plt

genera = await load_csv("dinosaur-genera.csv")
finds = await load_csv("dinosaur-finds.csv", keep_default_na=False)
print(genera.columns.tolist())
print(finds.columns.tolist())
```

</div>

<div class="dl-world" data-world="book-characters">

Whose name comes up most often in a novel of your choice? The table
counts mentions of selected names in each chapter. You could compare
the whole book with a chapter where a different name comes first.

What would change if your caption called the most frequently named
person the most important character? A narrator can tell an entire
story using "I" without adding a single mention to their own count.

```python exec
id: make-it-yours-1--book-characters
import matplotlib.pyplot as plt

characters = await load_csv("book-characters.csv")
print(list(characters.book.unique()))
print(characters.head())
```

</div>

<div class="dl-world" data-world="games-of-chance">

In this game the first player wins with a total of 7 or more on two
dice. The second player wins with anything less. Does each player have
the same chance? It might help to count the ways to roll exactly 7.

The code keeps a running count of the first player's wins. You could
record that count after the first ten games as well as at the end.
What impression would someone get if they saw only the first ten?

Or try a game of your own. Which results would you want to see before
agreeing to play?

```python exec
id: make-it-yours-1--games-of-chance
import random
import matplotlib.pyplot as plt


def play_once():
    """One game: say whether the first player won. Change the rule."""
    total = random.randint(1, 6) + random.randint(1, 6)
    return total >= 7


wins = 0
for game in range(10_000):
    if play_once():
        wins = wins + 1
print("The first player won", wins, "of 10,000 games")
```

</div>

## If you want more

- Swap charts with someone and let them decide which one misleads.
  What gave it away?
- Could you keep the same axes and labels and change the impression
  entirely through your choice of data?
- How much could the result change with a different sample? You might
  plot the means of many samples to find out.
- Find a chart in a newspaper or online. What would help you check the
  claim in its caption?

## Show somebody

You could talk someone through the pair or write a few lines for
yourself.

- What question did you choose, and how does the first chart help
  answer it?
- What did you change to mislead the reader? How could they check?
- Which caption was harder to check against the evidence? How would you
  rewrite it now?
