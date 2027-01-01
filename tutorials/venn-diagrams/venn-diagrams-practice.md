---
title: "Venn diagrams: drawing sets and their overlaps — Practice"
practice_for: venn-diagrams
year: "2026-2027"
version: 2027.01.01.1
worlds:
  games-of-chance: Which rolls meet exactly two rules?
  dinosaurs: Which fossil names appear in more than one place?
  book-characters: Can a chapter mention two names without a third?
datasets: [dinosaur-finds, book-characters]
---

# Venn diagrams: drawing sets and their overlaps — Practice

How can a name belong to all three sets, and therefore to all
three pairwise overlaps, but belong to none of the regions marked
**exactly two**?

You could start with a sketch, try the Python function in
problem 5 or explore your world in problem 7.
The last three questions revisit sets and decisions.

## Tools

The names below are labels in three example sets, one per
programming language. `everyone` holds all nine labels.
Run this cell before using the language sets. The printed
list shows the names in both `python` and `sql`.

If you’d like to check an expression, you can add a `print`
line at the end of the cell.

```python exec
id: tools-1
everyone = {"Aoife", "Ben", "Cara", "Dara", "Eoin", "Fiona", "Gearoid", "Hannah", "Iarla"}
python = {"Aoife", "Ben", "Cara", "Dara", "Eoin", "Fiona"}
sql = {"Cara", "Dara", "Eoin", "Gearoid", "Hannah"}
javascript = {"Dara", "Eoin", "Fiona", "Hannah", "Iarla"}


def complement(s):
    return everyone - s


print("python & sql :", sorted(python & sql))
```

## Two sets

```question
id: venn-two-sets-who
type: fill-in-the-blank

- Python but not SQL is the {difference|intersection|union|symmetric difference}, `python - sql`.
- Exactly one of Python and SQL is the {symmetric difference|difference|intersection|union}, `python ^ sql`.
- Neither Python nor SQL is everything outside the {union|intersection|difference|symmetric difference}.
```

<details class="dl-answer"><summary>Checking the three groups</summary>

`python - sql` contains Aoife, Ben and Fiona. The symmetric
difference adds the two names in SQL but outside Python,
Gearoid and Hannah. Only Iarla lies outside both sets.
You can check with `print(complement(python | sql))`.

</details>

**1.** How many regions do two overlapping circles make if we
include the outside? Where would Iarla go?

<details class="dl-answer"><summary>Following one name</summary>

There are four regions. A name can be in the left set only,
the right set only, both or neither. Iarla belongs outside
both circles but still belongs to `everyone`.

</details>

**2.** A telescope records 30 flashes. A red filter picks up
18 and a blue filter picks up 15. Both filters pick up 7 of
the same flashes. How many flashes did neither filter detect?

<details class="dl-answer"><summary>Counting each flash once</summary>

Adding 18 and 15 counts the seven shared flashes twice.
At least one filter picked up $18 + 15 - 7 = 26$ flashes.
That leaves $30 - 26 = 4$ missed by both.

</details>

## Three sets

**3.** How many membership patterns are possible with a third
circle for JavaScript, counting the outside? Which pattern is
missing from the nine names?

<details class="dl-answer"><summary>Adding the third circle</summary>

Each of the four regions splits in two, giving eight possible
patterns. Iarla is inside the JavaScript circle. Every name
appears in at least one set, so the outside region is empty.

</details>

**4.** Which names are in Python or SQL, including both, but
outside JavaScript? Which names are in all three?

<details class="dl-answer"><summary>Two ways to use the centre</summary>

`(python | sql) - javascript` gives Aoife, Ben, Cara and Gearoid.
`python & sql & javascript` gives Dara and Eoin.

**A puzzle with exclusive or.** Does `python ^ sql ^ javascript`
pick out names in exactly one set? Try printing the result in
Tools and look for Dara and Eoin.

</details>

**5.** Can you write `exactly_two(a, b, c)` to return a set
of the elements that belong to exactly two of the three sets?

The last line sorts the result for display. The unfinished
function returns `None`, so running the starter as it stands
gives a `TypeError` when Python tries to sort the result.
**Compare with a solution** also tries two examples with numbers.

```python exec
id: venn-exactly-two
def exactly_two(a, b, c):
    """Return the set of elements that are in exactly two of a, b and c."""
    # Your code here


print(sorted(exactly_two(python, sql, javascript)))
```

```inputs
sorted(exactly_two(python, sql, javascript))
sorted(exactly_two({1, 2}, {2, 3}, {3, 1}))
sorted(exactly_two({1}, {1}, {1}))
```

```hint
Start with `a & b`. Which elements must you remove to leave
only the part outside `c`? You can join the three parts with `|`.
```

```solution
def exactly_two(a, b, c):
    """Return the set of elements that are in exactly two of a, b and c."""
    return ((a & b) - c) | ((a & c) - b) | ((b & c) - a)


print(sorted(exactly_two(python, sql, javascript)))
---
The sorted list is `['Cara', 'Fiona', 'Hannah']`. Each name
comes from a different pair. Removing the third set from each
pair leaves out Dara and Eoin.

The number examples give `[1, 2, 3]` and `[]`. In the last
example, 1 belongs to all three sets. It survives `a ^ b ^ c`
because each membership switches the result between in and out.
That expression keeps elements in one **or three** sets.
```

**6.** A survey of 100 people asks about email, messaging and
phone calls. The totals are 60 for email, 45 for messaging and
40 for calls. The pairs include anyone who uses all three.

- 30 use email and messaging.
- 20 use email and calls.
- 15 use messaging and calls.
- 10 use all three.

How many use at least one? How many use exactly two?

<details class="dl-answer"><summary>Where the ten go</summary>

For at least one, inclusion-exclusion gives

$$60 + 45 + 40 - 30 - 20 - 15 + 10 = 90.$$

We counted each person in the centre three times, then
subtracted them three times. Adding 10 brings them back once.

For exactly two, remove the centre from each pair. The three
remaining regions give $(30-10) + (20-10) + (15-10) = 35$.

</details>

**7.** Choose a world. Each cell builds three sets. You can
sketch the regions or add `print` lines to the cell to check
your reasoning. For a list in order, try `print(sorted(answer))`
after assigning your set to `answer`.

<div class="dl-world" data-world="games-of-chance">

The two dice give ordered pairs. Our three tests are an even
total, a total of at least 10 and a double. How many rolls pass
exactly two tests?

The cell builds the sets without printing them. If you have
your function from problem 5, you can add
`print(sorted(exactly_two(even, high, double)))`. Where do
`(5, 5)` and `(4, 6)` end up?

```python exec
id: venn-world--games-of-chance
rolls = {(a, b) for a in range(1, 7) for b in range(1, 7)}
even = {r for r in rolls if (r[0] + r[1]) % 2 == 0}
high = {r for r in rolls if r[0] + r[1] >= 10}
double = {r for r in rolls if r[0] == r[1]}
```

```solution
rolls = {(a, b) for a in range(1, 7) for b in range(1, 7)}
even = {r for r in rolls if (r[0] + r[1]) % 2 == 0}
high = {r for r in rolls if r[0] + r[1] >= 10}
double = {r for r in rolls if r[0] == r[1]}
two = ((even & high) - double) | ((even & double) - high) | ((high & double) - even)
print(len(two), sorted(two))
---
Six rolls qualify. The doubles from `(1, 1)` to `(4, 4)` have
even totals below 10. The other two rolls are `(4, 6)` and
`(6, 4)`. Both total 10 and neither is a double.

Every double has an even total, so a high double like `(5, 5)`
passes all three tests. No double can pass just the high and
double tests.
```

</div>

<div class="dl-world" data-world="dinosaurs">

Which dinosaur genera turn up in records from more than one
of the United States, China and Argentina?

The cell takes the first word of each fossil name as the
**genus**, a group of closely related species. The plural is
*genera*. The three printed numbers count distinct genera in
each country. Could those totals alone tell us which countries
share a genus?

Try comparing the sets in pairs. A genus recorded in all three
would also belong to every pair.

```python exec
id: venn-world--dinosaurs
finds = await load_csv("dinosaur-finds.csv", keep_default_na=False)


def genera_in(code):
    """The genera found in one country: the first word of each find's name."""
    names = finds[finds.country_code == code]["name"]
    return {name.split()[0] for name in names}


us = genera_in("US")
china = genera_in("CN")
argentina = genera_in("AR")
print(len(us), len(china), len(argentina))
```

```solution
finds = await load_csv("dinosaur-finds.csv", keep_default_na=False)


def genera_in(code):
    """The genera found in one country: the first word of each find's name."""
    names = finds[finds.country_code == code]["name"]
    return {name.split()[0] for name in names}


us = genera_in("US")
china = genera_in("CN")
argentina = genera_in("AR")
print(sorted(us & china))
print(us & argentina, china & argentina)
---
The copy saved on {{snapshot: dinosaur-finds}} gives 271, 403
and 188 genera. The US and China share eight names, including
`Stegosaurus`. Each intersection with Argentina gives `set()`.

The data note under the cell tells you whether you used live
records or the saved copy. An empty intersection here means
we found no shared names in those records. How could a new
find change the overlap without changing the list for the US?
```

</div>

<div class="dl-world" data-world="book-characters">

In *Pride and Prejudice*, which chapters mention Mr Collins
and Charlotte without mentioning Lady Catherine? Which mention
Lady Catherine but neither of the other two?

The cell builds sets of chapter numbers without printing them.
You could start with `print(sorted(collins & charlotte))`.
Which chapters would you still need to remove?

```python exec
id: venn-world--book-characters
characters = await load_csv("book-characters.csv")
pride = characters[(characters.book == "pride-and-prejudice") & (characters.mentions > 0)]
collins = set(pride[pride.character == "Mr Collins"]["chapter"])
charlotte = set(pride[pride.character == "Charlotte"]["chapter"])
catherine = set(pride[pride.character == "Lady Catherine"]["chapter"])
```

```solution
characters = await load_csv("book-characters.csv")
pride = characters[(characters.book == "pride-and-prejudice") & (characters.mentions > 0)]
collins = set(pride[pride.character == "Mr Collins"]["chapter"])
charlotte = set(pride[pride.character == "Charlotte"]["chapter"])
catherine = set(pride[pride.character == "Lady Catherine"]["chapter"])
print(sorted((collins & charlotte) - catherine))
print(sorted(catherine - collins - charlotte))
---
The two lists are `[20, 24, 25]` and `[58, 61]`.
Here “Lady Catherine alone” means alone among these three names.

Another 15 chapters match all three. You can check with
`print(len(collins & charlotte & catherine))`. The table
counts name matches, so the three people needn’t be in the
same room or even the same scene.
```

</div>

## De Morgan on sets

**8.** Using `everyone` as the full set, compare these two
questions. Which names are outside **both** Python and SQL?
Which are outside **at least one** of the two?

Can you express each answer in two ways, first using one call
to `complement` and then using two?

<details class="dl-answer"><summary>Testing the two laws</summary>

`complement(python | sql)` and
`complement(python) & complement(sql)` both give just Iarla.
A name outside the union must be outside both sets.

`complement(python & sql)` and
`complement(python) | complement(sql)` both give six names.
Only Cara, Dara and Eoin belong to both sets. Everyone else
is missing from at least one.

Try comparing each pair in Tools with `==`. Would checking
the lengths alone be enough?

</details>

## Where it runs out

**9.** Four circles can’t show all 16 membership patterns.
Suppose we want to know which names occur in all four sets.
How could you show the answer without circles?

<details class="dl-answer"><summary>Reading across a table</summary>

Give each name a row and each set a column. Mark each entry
yes or no. The rows with four yeses give `a & b & c & d`.
What would a row for a name in exactly two sets look like?

</details>

## One longer one

**10.** A support team can put several labels on the same
ticket. Of 250 tickets, 120 have a hardware label, 95 software
and 60 network. The pair counts include 10 tickets with all
three labels.

- 30 have hardware and software.
- 25 have hardware and network.
- 20 have software and network.

How many tickets have at least one label? How many have none?
How many have only the hardware label?

<details class="dl-answer"><summary>Checking the hardware count two ways</summary>

At least one label appears on $120 + 95 + 60 - 30 - 25 - 20 + 10 = 210$
tickets. That leaves $250 - 210 = 40$ with none.

Of the 120 hardware tickets, 20 have software as their only
extra label, 15 have network as their only extra label and 10
have both extra labels. So
$120 - 20 - 15 - 10 = 75$ have hardware alone.

Using the original pair counts gives $120 - 30 - 25 + 10 = 75$.
Why do we add 10 here when we subtracted 10 in the first check?

</details>

## From earlier

**11.** For sets, `a <= b` asks whether every member of `a`
also belongs to `b`. The cell checks both directions for doubles
and rolls with an even total. Can one roll settle the question
in either direction?

```python exec
id: venn-from-earlier-subset
rolls = {(a, b) for a in range(1, 7) for b in range(1, 7)}
double = {r for r in rolls if r[0] == r[1]}
even = {r for r in rolls if (r[0] + r[1]) % 2 == 0}
print(double <= even, even <= double)
```

```predict
Which pair of values will Python print, in order?

- True False
  - Every double has an even total. Which roll shows why the reverse fails?
- True True
  - What happens if you try the roll `(2, 4)` in each set?
- False False
  - Could a double ever have an odd total?
```

**12.** How many cards in a standard 52-card deck are hearts
or aces, including cards that are both?

<details class="dl-answer"><summary>One card in two sets</summary>

There are 13 hearts and four aces. Subtract the ace of hearts
once to get $13 + 4 - 1 = 16$. How would the count change if
we wanted exactly one of the two properties?

</details>

**13.** For real numbers `x`, does `x > 2 and x < 8` describe
the intersection or the union of the two sets? What changes
if we replace `and` with `or`?

<details class="dl-answer"><summary>Trying the endpoints</summary>

`and` gives the intersection, all numbers strictly between
2 and 8. Neither endpoint passes both tests.

With `or`, even 2 passes because it’s below 8, and 8 passes
because it’s above 2. Every real number satisfies at least
one test, so the union is the whole real line.

</details>

