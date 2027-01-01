---
title: "Venn diagrams: drawing sets and their overlaps"
year: "2026-2027"
version: 2027.01.01.1
worlds:
  games-of-chance: Which patterns of heads and tails are impossible?
  dinosaurs: Which locations have fossil records from more than one period?
  book-characters: Which names appear together in Pride and Prejudice?
datasets: [dinosaur-finds, book-characters]
covers:
  two-circles-from-real-sets:
    covers: [MIT-2.3]
  the-regions-have-names-you-already-know:
    covers: [MIT-2.3]
  three-sets-which-is-where-it-earns-its-place:
    covers: [MIT-2.3]
  outside-a-set:
    covers: [MIT-2.3]
---

# Venn diagrams: drawing sets and their overlaps

Two circles overlap on the screen. Could the sets they represent
have nothing in common?

Let’s start with two dice, one red and one blue. We write the red
die first, so `(2, 6)` and `(6, 2)` are different outcomes. There
are 36 ordered pairs. An **event** is a set of outcomes, such as
rolling a double or getting a total of 8. We will use the picture to
check which outcomes belong to one event, both events, or neither.

The first cell builds both sets and draws a **Venn diagram**.
Each circle represents a set. You can follow the two `if` tests
near the top of the cell and leave the drawing code for later.

```python exec
id: venn-two-events
import matplotlib.pyplot as plt

outcomes = set()
for first in range(1, 7):
    for second in range(1, 7):
        outcomes.add((first, second))

doubles = set()
eights = set()
for pair in outcomes:
    if pair[0] == pair[1]:
        doubles.add(pair)
    if pair[0] + pair[1] == 8:
        eights.add(pair)


def draw_two(left, right, left_name, right_name):
    """Draw two overlapping circles, with how many elements are in each part."""
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.add_patch(plt.Circle((-0.5, 0), 1.3, fill=False, linewidth=2))
    ax.add_patch(plt.Circle((0.5, 0), 1.3, fill=False, linewidth=2))
    ax.text(-1.3, 0, str(len(left - right)), ha="center", fontsize=16)
    ax.text(0, 0, str(len(left & right)), ha="center", fontsize=16)
    ax.text(1.3, 0, str(len(right - left)), ha="center", fontsize=16)
    ax.text(-1.3, 1.5, left_name, ha="center")
    ax.text(1.3, 1.5, right_name, ha="center")
    ax.set_xlim(-2.4, 2.4)
    ax.set_ylim(-1.8, 2.1)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig


draw_two(doubles, eights, "a double", "adds up to 8")
print(len(doubles), "doubles,", len(eights), "ways to make 8, and in both:", len(doubles & eights))
```

```predict
type: number

There are six doubles and five ways to make 8. The last
number counts rolls in both sets. What number will Python print?
```

Which pair belongs in the middle? Compare the numbers on the
printed line with the three numbers inside the circles.

<details class="dl-answer"><summary>Reading the diagram from left to right</summary>

Five outcomes are doubles only, one is in both sets and four
make 8 without being doubles. The shared roll is `(4, 4)`.
To recover the six doubles on the printed line, add the five
on the left to the one in the middle.

</details>

`draw_two` keeps the circles the same size and in the same place.
The numbers tell us how many outcomes belong in each region.

## Python's own sets

In [Sets: building them from sorted lists](tutorial:sets-as-sorted-lists)
we wrote functions to work with sets. Python’s built-in `set`
lets us express the same operations with symbols.

| On the sets page | Python's `set` |
|---|---|
| `make_set(items)` | `set(items)` |
| `is_member(s, x)` | `x in s` |
| `union(a, b)` | <code>a &#124; b</code> |
| `intersection(a, b)` | `a & b` |
| `difference(a, b)` | `a - b` |
| `symmetric_difference(a, b)` | `a ^ b` |
| `is_subset(a, b)` | `a <= b` |

`set()` makes an empty set. `s.add(x)` puts `x` in the set and
has no effect if `x` is already there. A set has no fixed order.
For these pairs, `sorted(s)` gives us a list in order.

## Two circles, from real sets

In each of the next two diagrams, one region inside the circles
has a count of zero. Where would you put the zero for a double
and an odd total? How about a double six and any double?

```python exec
id: venn-no-overlap
# A double, and an odd total: a double always adds up to an even number.
odd_totals = set()
for pair in outcomes:
    if (pair[0] + pair[1]) % 2 == 1:
        odd_totals.add(pair)
draw_two(doubles, odd_totals, "a double", "an odd total")
```

```python exec
id: venn-inside
# Double sixes, and doubles.
draw_two({(6, 6)}, doubles, "double six", "a double")
```

The first diagram reads **6, 0, 18**. Doubling a whole number
always gives an even total. The circles overlap on the page
even though no roll belongs to both sets.

The second reads **0, 1, 5**. Every double six is a double,
so nothing belongs to the left set alone. We can recognise a
**subset** from that zero without drawing one circle inside
the other.

## The regions have names you already know

Each part of the two-circle diagram matches an operation:

| Region | Operation | Python |
|---|---|---|
| Only in the left circle | difference | `doubles - eights` |
| The overlap | intersection | `doubles & eights` |
| Only in the right circle | difference the other way | `eights - doubles` |
| All three parts together | union | <code>doubles &#124; eights</code> |

```python exec
id: venn-regions
print("doubles - eights :", sorted(doubles - eights))
print("doubles & eights :", sorted(doubles & eights))
print("eights - doubles :", sorted(eights - doubles))
print("doubles | eights :", len(doubles | eights), "outcomes")
```

```predict
type: number

What count will the last line print for a double **or** a total
of 8, including rolls that satisfy both conditions?
```

<details class="dl-answer"><summary>Counting the shared roll</summary>

Adding 6 and 5 counts `(4, 4)` twice. We can subtract the
extra copy, or add the three regions once each, $5 + 1 + 4$.
Both routes give 10. The rule is **inclusion-exclusion**.

$$|A \cup B| = |A| + |B| - |A \cap B|$$

</details>

### Your turn

Where are the rest of the 36 outcomes? Can you replace the two
empty sets below so `exactly_one` holds rolls in just one circle
and `neither` holds rolls outside both?

The cell prints two counts. **Compare with a solution** checks
the actual pairs in `exactly_one` and the size of `neither`.

```python exec
id: venn-exactly-one-and-neither
exactly_one = set()
neither = set()

print(len(exactly_one), "in exactly one;", len(neither), "in neither")
```

```inputs
sorted(exactly_one)
len(neither)
```

```hint
Which region do you need to leave out of the union for exactly
one? For neither, start with `outcomes` and remove the union.
```

```solution
exactly_one = doubles ^ eights
neither = outcomes - (doubles | eights)

print(len(exactly_one), "in exactly one;", len(neither), "in neither")
---
The two outer parts give $5 + 4 = 9$ rolls in exactly one set.
There are $36 - 10 = 26$ outside both. With the one in the
middle, we have $9 + 1 + 26 = 36$.

For two sets, `^` means **exclusive or**. A roll belongs to one
set or the other, with the shared roll left out. Try `(4, 4)`
and `(2, 6)` as checks. Where would `(1, 2)` go?
```

## Three sets, which is where it earns its place

Let’s widen the second event from a total of exactly 8 to
**at least 8**. We’ll keep doubles on the left and add a third
circle below for an even first die.

Where would you place `(5, 5)` and `(6, 6)`? The first cell on
the page provides `outcomes`, `doubles` and the drawing library.

```python exec
id: venn-three-events
at_least_8 = set()
first_even = set()
for pair in outcomes:
    if pair[0] + pair[1] >= 8:
        at_least_8.add(pair)
    if pair[0] % 2 == 0:
        first_even.add(pair)


def draw_three(a, b, c, names):
    """Draw three overlapping circles, with how many elements are in each part."""
    fig, ax = plt.subplots(figsize=(6, 5.5))
    for (x, y) in [(-0.6, 0.35), (0.6, 0.35), (0, -0.7)]:
        ax.add_patch(plt.Circle((x, y), 1.2, fill=False, linewidth=2))
    regions = {
        (-1.25, 0.75): a - b - c,
        (1.25, 0.75): b - a - c,
        (0, -1.45): c - a - b,
        (0, 0.85): (a & b) - c,
        (-0.75, -0.4): (a & c) - b,
        (0.75, -0.4): (b & c) - a,
        (0, 0.0): a & b & c,
    }
    for (x, y), members in regions.items():
        ax.text(x, y, str(len(members)), ha="center", va="center", fontsize=15)
    for (x, y), name in zip([(-1.5, 1.75), (1.5, 1.75), (0, -2.2)], names):
        ax.text(x, y, name, ha="center", fontsize=11)
    ax.set_xlim(-2.6, 2.6)
    ax.set_ylim(-2.6, 2.3)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig


draw_three(doubles, at_least_8, first_even, ["a double", "at least 8", "first die even"])
```

The seven counts cover the inside of the circles. An eighth
region lies outside all three. Can you find the missing count
using just the seven numbers and the total of 36?

Both rolls are doubles with totals above 8. Only `(6, 6)` has
an even first die, so it joins `(4, 4)` in the centre. The
`(5, 5)` roll sits just above them.

Suppose we want a double or a total of at least 8, **and** the
first die must be odd. Which regions would you keep?

```python exec
id: venn-double-or-high-but-odd
print(sorted((doubles | at_least_8) - first_even))
```

We keep the two top circles but leave out every part of the
bottom circle. The three remaining counts give $2 + 5 + 1 = 8$.
The printed list lets us check each pair.

The seven inside counts add up to 26, leaving 10 outside.
For example, `(1, 2)` misses all three circles.

**A different route.** The next cell starts with two overlaps
in `first`. In `second` it combines the other two sets before
looking for doubles. Try tracing a roll that belongs to all
three sets through both expressions.

```python exec
id: venn-two-expressions
first = (doubles & at_least_8) | (doubles & first_even)
second = doubles & (at_least_8 | first_even)
print(first == second)
```

```predict
What will `print(first == second)` show?

- True
  - Which parts of the doubles circle do both expressions keep?
- False
  - The centre appears in both overlaps in `first`. Can a set keep two copies?
```

<details class="dl-answer"><summary>Tracing both expressions</summary>

Python prints `True`. Both sets contain the doubles that also
meet at least one of the other conditions. A union keeps just
one copy of each roll, even in the centre. You can check the
members with `print(sorted(first))`.

This is the **distributive law** for sets. Here $A$ means doubles,
$B$ means totals of at least 8 and $C$ means an even first die.

$$A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$$

</details>

### Your turn

Choose a question about coin tosses, fossils or chapters. Run
the first cell on the page and the three-circle cell above so
`draw_three` is available. The diagram shows counts. Can you
replace `answer = set()` with an expression for the **members**
of the regions you need?

You can add `print(sorted(answer))` at the end of the cell or
use **Compare with a solution** to check the list.

<div class="dl-world" data-world="games-of-chance">

In three coin tosses, `"HHT"` means two heads followed by a tail.
The circles mark a head first, at least two heads, and three
matching tosses. Which two regions inside the circles must be empty?

For `answer`, collect the outcomes with at least two heads where
the three tosses don’t all match.

```python exec
id: venn-your-world--games-of-chance
tosses = set()
for a in "HT":
    for b in "HT":
        for c in "HT":
            tosses.add(a + b + c)

first_heads = set()
two_heads = set()
all_same = set()
for toss in tosses:
    if toss[0] == "H":
        first_heads.add(toss)
    if toss.count("H") >= 2:
        two_heads.add(toss)
    if toss[0] == toss[1] == toss[2]:
        all_same.add(toss)

draw_three(first_heads, two_heads, all_same, ["first is heads", "two or more heads", "all the same"])
answer = set()
```

```inputs
sorted(answer)
```

```solution
tosses = set()
for a in "HT":
    for b in "HT":
        for c in "HT":
            tosses.add(a + b + c)

first_heads = set()
two_heads = set()
all_same = set()
for toss in tosses:
    if toss[0] == "H":
        first_heads.add(toss)
    if toss.count("H") >= 2:
        two_heads.add(toss)
    if toss[0] == toss[1] == toss[2]:
        all_same.add(toss)

answer = two_heads - all_same
print(sorted(answer))
---
We get `['HHT', 'HTH', 'THH']`. Each has exactly two heads.

The bottom circle holds only `HHH` and `TTT`. The first is
inside both top circles and the second is outside both. So the
two regions where the bottom circle meets just one top circle
must be empty.

Two outcomes lie outside all three. Can you find both before
trying `print(sorted(tosses - (first_heads | two_heads | all_same)))`?
```

</div>

<div class="dl-world" data-world="dinosaurs">

Could a fossil find be too hard to date for any of the circles?
The cell groups location codes by the age of the rock, in
millions of years ago. A larger number means older rock.

The cell uses 251.9 to 201.4 for the Triassic, 201.4 to 145 for
the Jurassic and 145 to 66 for the Cretaceous. The **whole**
age range of a find must fit within a period. A range of 150
to 140 crosses a boundary. Which sets would that row contribute to?

For `answer`, find codes with a qualifying Triassic or Jurassic
record, or both, and no qualifying Cretaceous record. Each code
counts once per set, however many finds qualify.

```python exec
id: venn-your-world--dinosaurs
finds = await load_csv("dinosaur-finds.csv", keep_default_na=False)


def countries(oldest, youngest):
    """The countries with a find whose rock is wholly inside this span of time."""
    inside = finds[(finds.oldest_mya <= oldest) & (finds.youngest_mya >= youngest)]
    return set(inside["country_code"])


triassic = countries(251.9, 201.4)
jurassic = countries(201.4, 145)
cretaceous = countries(145, 66)
draw_three(triassic, jurassic, cretaceous, ["Triassic", "Jurassic", "Cretaceous"])
answer = set()
```

```inputs
sorted(answer)
```

```solution
finds = await load_csv("dinosaur-finds.csv", keep_default_na=False)


def countries(oldest, youngest):
    """The countries with a find whose rock is wholly inside this span of time."""
    inside = finds[(finds.oldest_mya <= oldest) & (finds.youngest_mya >= youngest)]
    return set(inside["country_code"])


triassic = countries(251.9, 201.4)
jurassic = countries(201.4, 145)
cretaceous = countries(145, 66)
answer = (triassic | jurassic) - cretaceous
print(sorted(answer))
---
The range from 150 to 140 fits none of the three periods in
full. Another find could still put the same location in a circle.

In the copy saved on {{snapshot: dinosaur-finds}}, the three
regions above the Cretaceous circle give $3 + 4 + 3 = 10$ codes.

`['CH', 'GL', 'KG', 'LS', 'NA', 'O2', 'PL', 'VE', 'ZM', 'ZW']`

Why say *codes*? The `country_code` column includes `O2`.
You can inspect the record with
`print(finds[finds.country_code == "O2"])`. The saved row
records *Plateosaurus* at latitude 61.51 and longitude 2.17.

The note under the cell tells you which data you used. Live
records can change. A missing code tells us about the records
that passed our test. We can’t conclude that dinosaurs never
lived there in that period.
```

</div>

<div class="dl-world" data-world="book-characters">

Does a chapter have to mention **both** Lydia and Wickham
to be of interest? In *Pride and Prejudice*, let’s first collect
the chapters that mention **either or both**, leaving out any
that mention Mr Bingley. Store those chapter numbers in `answer`.

The table counts names. A character can be mentioned in a letter
without appearing in the scene.

```python exec
id: venn-your-world--book-characters
characters = await load_csv("book-characters.csv")
pride = characters[(characters.book == "pride-and-prejudice") & (characters.mentions > 0)]


def chapters_naming(name):
    """The chapters of Pride and Prejudice that name this character."""
    return set(pride[pride.character == name]["chapter"])


lydia = chapters_naming("Lydia")
bingley = chapters_naming("Mr Bingley")
wickham = chapters_naming("Wickham")
draw_three(lydia, bingley, wickham, ["Lydia", "Mr Bingley", "Wickham"])
answer = set()
```

```inputs
sorted(answer)
```

```solution
characters = await load_csv("book-characters.csv")
pride = characters[(characters.book == "pride-and-prejudice") & (characters.mentions > 0)]


def chapters_naming(name):
    """The chapters of Pride and Prejudice that name this character."""
    return set(pride[pride.character == name]["chapter"])


lydia = chapters_naming("Lydia")
bingley = chapters_naming("Mr Bingley")
wickham = chapters_naming("Wickham")
answer = (wickham | lydia) - bingley
print(sorted(answer))
---
The three regions outside Mr Bingley’s circle that we want
contain $2 + 10 + 3 = 15$ chapters.

`[14, 20, 27, 29, 34, 39, 41, 42, 46, 47, 48, 49, 50, 51, 52]`

For the narrower question, try
`print(sorted((wickham & lydia) - bingley))`. Ten chapters
remain. Of the five we lost, 14 and 20 mention Lydia alone
among the three, while 27, 29 and 34 mention Wickham alone.
```

</div>

## Outside a set

Back to the 36 dice outcomes. The **complement** of a set
contains everything in our chosen collection that lies outside
the set. Here `complement(doubles)` means all rolls except doubles.

Which of these rules would accept `(2, 6)`?

- Reject every double and every roll that adds up to 8.
- Reject a roll only if it’s a double **and** adds up to 8.

```python exec
id: venn-de-morgan
def complement(s):
    """Every outcome of two dice that is not in s."""
    return outcomes - s


print(len(complement(doubles | eights)), "are not (a double or an 8)")
print(len(complement(doubles) & complement(eights)), "are (not a double) and (not an 8)")
print()
print(len(complement(doubles & eights)), "are not (a double and an 8)")
print(len(complement(doubles) | complement(eights)), "are (not a double) or (not an 8)")
```

The first pair of lines gives 26 twice. We need a roll outside
both circles. The second pair gives 35 twice. Only `(4, 4)`
is excluded. So `(2, 6)` passes the second rule only.

Two sets can have the same size but different members. To check
the first pair directly, you can add this line to the cell.

`print(complement(doubles | eights) == (complement(doubles) & complement(eights)))`

How would you adapt the check for the other pair?
[Logic](tutorial:logic-and-truth) explores both rules, known
as **De Morgan’s laws**, using true and false.

## Where the picture stops helping

Each extra set gives us another yes or no for every outcome.
Three sets give $2^3 = 8$ possible patterns of membership.
One pattern is “no” every time, leaving seven inside the circles.

The loop prints the number of **inside** regions a full diagram
would need for each value of `n`. What number do you expect
beside four sets?

```python exec
id: venn-how-many-regions
for n in (2, 3, 4, 5):
    print(n, "sets need", 2 ** n - 1, "regions")
```

Four sets need 15 inside regions, or 16 including the outside.
Can you draw a fourth circle that splits **every** one of the
eight regions in a three-circle diagram?

<details class="dl-answer"><summary>Counting the crossings</summary>

A new circle can cross each of the first three circles at most
twice. That gives at most six crossings. With six crossings the
new circle has six arcs between them. Each arc can split at most
one region. Fewer crossings won’t give us more pieces.

So even counting the outside, we can reach at most $8 + 6 = 14$
regions. We need 16. Other shapes can make a full four-set
diagram. Another option is a table with one yes or no column
for each set.

</details>

## Looking back

A zero in a diagram can raise a question. Does a rule make
the combination impossible, or have we simply found no examples?

The challenge opens in a notebook with a deck of 52 cards. Picture cards are
jacks, queens and kings. Before running the code, look for a
region that must be empty because all hearts are red.

Can you change just the `hearts` test and its label so all seven
inside regions have a non-zero count? Or choose three events
from a different game and see which combinations are possible.

```python challenge
import matplotlib.pyplot as plt


def draw_three(a, b, c, names):
    fig, ax = plt.subplots(figsize=(6, 5.5))
    for (x, y) in [(-0.6, 0.35), (0.6, 0.35), (0, -0.7)]:
        ax.add_patch(plt.Circle((x, y), 1.2, fill=False, linewidth=2))
    regions = {
        (-1.25, 0.75): a - b - c, (1.25, 0.75): b - a - c, (0, -1.45): c - a - b,
        (0, 0.85): (a & b) - c, (-0.75, -0.4): (a & c) - b, (0.75, -0.4): (b & c) - a,
        (0, 0.0): a & b & c,
    }
    for (x, y), members in regions.items():
        ax.text(x, y, str(len(members)), ha="center", va="center", fontsize=15)
    for (x, y), name in zip([(-1.5, 1.75), (1.5, 1.75), (0, -2.2)], names):
        ax.text(x, y, name, ha="center", fontsize=11)
    ax.set_xlim(-2.6, 2.6)
    ax.set_ylim(-2.6, 2.3)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig


ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
deck = set()
for suit in ["clubs", "diamonds", "hearts", "spades"]:
    for rank in ranks:
        deck.add((rank, suit))

hearts = {card for card in deck if card[1] == "hearts"}
pictures = {card for card in deck if card[0] in ["J", "Q", "K"]}
red = {card for card in deck if card[1] in ["hearts", "diamonds"]}
draw_three(hearts, pictures, red, ["hearts", "picture cards", "red"])
```

<details class="dl-hint"><summary>Choosing a different set of cards</summary>

Look for a new set that includes red and black cards, some
picture cards and some other ranks. Would the aces alone work?
What if you included the jacks too?

</details>

The next page, [Logic](tutorial:logic-and-truth), asks what
happens when we combine conditions with `and`, `or` and `not`.

## Where to read more

For a hand-drawn example, try Khan Academy’s
[Visualising Set Operations Using Venn Diagrams](https://www.youtube.com/watch?v=c6TY6fVUlDQ).
Their [Properties of Set Operations Using Venn Diagrams](https://www.youtube.com/watch?v=lWjmbch870g)
uses shading to explore De Morgan’s laws.

Can a set contain itself? Jade Tan-Holmes explores the puzzle
in Up and Atom’s [Russell’s Paradox: A Ripple in the Foundations of Mathematics](https://www.youtube.com/watch?v=xauCQpnbNAM).

