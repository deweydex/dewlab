---
title: "Sets: building them from sorted lists — Practice"
practice_for: sets-as-sorted-lists
year: "2026-2027"
version: 2026.12.16.1
worlds:
  dinosaurs: Dinosaurs and their fossils, what has been found, where, and how old it is.
  exoplanets: Planets around other stars, and the ways they were found.
  book-characters: The people in six novels, chapter by chapter.
  games-of-chance: Dice, cards and coins, and the games people play with them.
datasets: [dinosaur-genera, exoplanets, book-characters]
---

# Sets: building them from sorted lists — Practice

What changes when we swap the two sets in a calculation?
The first few problems let us explore that on paper and check
with Python. Later you can adapt the merge walk, investigate
your chosen world or use sets to compare two timetables.

## On paper

The cell below uses Python’s built-in sets. The symbols `|`, `&`,
`-` and `^` stand for union, intersection, difference and
symmetric difference. We use `sorted()` so we can read each
result in order.

The first three lines of output check parts (a) to (c) of
problem 1. The last line checks problem 2. What line could you
add to check part (d)?

```python exec
id: set-arithmetic-1
A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7}

print("union       ", sorted(A | B))
print("intersection", sorted(A & B))
print("difference  ", sorted(A - B))
print("symmetric   ", sorted(A ^ B))
```

**1.** With $A = \{1, 2, 3, 4, 5\}$ and $B = \{4, 5, 6, 7\}$, can you find
each of these?

- (a) $A \cup B$
- (b) $A \cap B$
- (c) $A \setminus B$
- (d) $B \setminus A$

<details class="dl-answer"><summary>answer</summary>

(a) $\{1, 2, 3, 4, 5, 6, 7\}$. (b) $\{4, 5\}$. (c) $\{1, 2, 3\}$. (d) $\{6, 7\}$.

In (c) we start with $A$ and remove the shared elements 4 and 5.
In (d) we start with $B$ and remove those same elements. To check
(d) in the cell, we can add `print(sorted(B - A))`. Would switching
$A$ and $B$ change the union or the intersection?

</details>

**2.** The symmetric difference of $A$ and $B$ is written $A \triangle B$.
It holds everything in exactly one of the two sets. What is it here?

<details class="dl-answer"><summary>answer</summary>

$\{1, 2, 3, 6, 7\}$. One way to get there is to combine the two
differences from parts (c) and (d), giving
$(A \setminus B) \cup (B \setminus A)$.

Another is to start with every element in the union and remove
the ones the sets share. That gives $(A \cup B) \setminus (A \cap B)$.
Where can you see 4 and 5 dropping out in each method?

</details>

**3.** How many elements are in $A \cup B$? What would we count
twice if we added $|A|$ and $|B|$?

<details class="dl-answer"><summary>answer</summary>

There are seven elements. Adding the two sizes counts 4 and 5
twice each, so we subtract the size of the overlap once.

$$|A \cup B| = |A| + |B| - |A \cap B| = 5 + 4 - 2 = 7$$

This is the inclusion-exclusion principle. We’ll draw the same
idea in [Venn diagrams](tutorial:venn-diagrams).

</details>

**4.** Is each of these true or false?

```question
id: sets-true-or-false
type: fill-in-the-blank

- $\{1, 2\} \subseteq \{1, 2, 3\}$ is {true|false}.
- $\{1, 2\} \subseteq \{1, 2\}$ is {true|false}.
- $\emptyset \subseteq \{1, 2\}$ is {true|false}.
- $\{1, 2\} \in \{1, 2, 3\}$ is {false|true}.
```

<details class="dl-answer"><summary>why</summary>

The first three are true. Both 1 and 2 appear in the larger set,
and every set is a subset of itself. To disprove
$\emptyset \subseteq \{1, 2\}$, we’d need an element of
$\emptyset$ that’s missing from $\{1, 2\}$. There aren’t any.

The last statement is false. Changing $\subseteq$ to $\in$
changes the question.

- Are 1 and 2 both elements of $\{1, 2, 3\}$? Yes.
- Is the set $\{1, 2\}$ itself one of those three elements? No.
  The three elements are all numbers.

</details>

**5.** How many subsets does a set of 4 elements have? How many does a
set of $n$ elements have?

<details class="dl-answer"><summary>answer</summary>

For each element we can include it or leave it out. Four such
choices give $2 \times 2 \times 2 \times 2 = 16$ subsets, including
the empty set and the whole set.

Each extra element doubles the count. A set of $n$ elements has
$2^n$ subsets. By the time we reach 20 elements, that’s over a
million subsets.

</details>

**6.** What happens when we work out both sides of
$A \cap (B \cup C) = (A \cap B) \cup (A \cap C)$ for three sets
of your choice? Which rule of ordinary algebra does it resemble?

<details class="dl-answer"><summary>answer</summary>

For $A = \{1,2,3\}$, $B = \{2,4\}$ and $C = \{3,5\}$, the left
side is $\{1,2,3\} \cap \{2,3,4,5\} = \{2,3\}$. The right side
is $\{2\} \cup \{3\} = \{2,3\}$.

Why does this work beyond our example? To belong to the left
side, an element must be in $A$ and also in $B$ or $C$ or both.
That puts it in $A \cap B$, in $A \cap C$, or in both. The
right side collects exactly those elements.

This resembles the distributive law $a(b + c) = ab + ac$.
For sets we can swap $\cup$ and $\cap$ throughout the rule
and it still works. Would the same swap work for addition
and multiplication? Try comparing $a + bc$ with $(a+b)(a+c)$.

</details>

## In code

For problems 7 to 9, we’re back to sorted lists with no repeats.
Run the next cell once to make the functions available, including
`make_set`, `intersection` and `is_subset`.

```python exec
id: sets-practice-functions
{{include: setup/sets/functions.py}}

print(union([1, 3, 4, 5], [1, 2, 5, 7, 8]))
```

**7.** If we only want to know how many elements two sets share,
could we count the matches as we go? Let’s write `count_shared(a, b)`
using a merge walk, without building a list of the matches.

```python exec
id: sets-count-shared
def count_shared(a, b):
    """Return how many elements the sorted sets a and b have in common."""
    # Your code here


print(count_shared([1, 3, 4, 5], [1, 2, 5, 7, 8]))
```

```inputs
count_shared([1, 3, 4, 5], [1, 2, 5, 7, 8])
count_shared([1, 2, 3], [4, 5, 6])
count_shared([], [1, 2])
count_shared([1, 2, 3], [1, 2, 3])
```

```hint
Where does `intersection` add an item to the result? What could we
do with a counter at that point?
```

```solution
def count_shared(a, b):
    """Return how many elements the sorted sets a and b have in common."""
    count = 0
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            count = count + 1
            i = i + 1
            j = j + 1
        elif a[i] < b[j]:
            i = i + 1
        else:
            j = j + 1
    return count


print(count_shared([1, 3, 4, 5], [1, 2, 5, 7, 8]))
---
The pointers move just as they do in `intersection`. In the
example, we count one match for 1 and another for 5. Even for a
large overlap we only store the count.

We can also find the size of the union without building it.
In Python, inclusion-exclusion becomes
`len(a) + len(b) - count_shared(a, b)`.
```

**8.** Could `[0, 2, 5]` be a subset of `[1, 2, 3, 4, 5]`?
How much of each list did you need to read to decide?

Our earlier `is_subset` builds the whole intersection. How could
`is_subset_fast(a, b)` stop as soon as it finds an element of `a`
that’s missing from `b`?

```python exec
id: sets-subset-early-stop
def is_subset_fast(a, b):
    """Return True if every element of the sorted set a is in the sorted set b."""
    # Your code here


print(is_subset_fast([2, 5], [1, 2, 3, 4, 5]))
print(is_subset_fast([0, 2, 5], [1, 2, 3, 4, 5]))
```

```inputs
is_subset_fast([2, 5], [1, 2, 3, 4, 5])
is_subset_fast([0, 2, 5], [1, 2, 3, 4, 5])
is_subset_fast([], [1, 2])
is_subset_fast([1, 2], [])
is_subset_fast([5, 6], [1, 2, 3, 4, 5])
```

```hint
If `a[i]` is smaller than `b[j]`, could any of the remaining
values in `b` match it? What if `b` runs out while `a` still
has elements left?
```

```solution
def is_subset_fast(a, b):
    """Return True if every element of the sorted set a is in the sorted set b."""
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            i = i + 1
            j = j + 1
        elif a[i] < b[j]:
            return False
        else:
            j = j + 1
    return i == len(a)


print(is_subset_fast([2, 5], [1, 2, 3, 4, 5]))
print(is_subset_fast([0, 2, 5], [1, 2, 3, 4, 5]))
---
In the second call the first comparison settles it. The smallest
element in `b` is 1, so there’s nowhere for 0 to be.

If the loop finishes without returning `False`, we check
`i == len(a)`. Every match moved `i` on one place. Reaching
the end of `a` means every element found a match. This also
works when `a` was empty from the start.
```

**9.** The next cell prepares two sets for the world you chose.
Which operation will answer the question? You can add your
calculation at the end of the cell.

<div class="dl-world" data-world="dinosaurs">

Two palaeontologists, Othniel Marsh and Edward Drinker Cope,
competed to name dinosaurs. The rivalry became known as the
Bone Wars.

In `dinosaur-genera.csv`, `named_by` tells us who named a genus
and when. A genus is a group of closely related species.
`first_stage` gives us the geological age of its oldest known
fossils. Which of those ages appear in both `marsh_ages` and
`cope_ages`?

```python exec
id: sets-bone-wars--dinosaurs
genera = await load_csv("dinosaur-genera.csv")
marsh = genera[genera.named_by.str.match(r"Marsh \d{4}$", na=False)]
cope = genera[genera.named_by.str.match(r"Cope \d{4}$", na=False)]
print(len(marsh), "genera named by Marsh,", len(cope), "by Cope")

marsh_ages = make_set(marsh["first_stage"].dropna().tolist())
cope_ages = make_set(cope["first_stage"].dropna().tolist())
```

```solution
genera = await load_csv("dinosaur-genera.csv")
marsh = genera[genera.named_by.str.match(r"Marsh \d{4}$", na=False)]
cope = genera[genera.named_by.str.match(r"Cope \d{4}$", na=False)]

marsh_ages = make_set(marsh["first_stage"].dropna().tolist())
cope_ages = make_set(cope["first_stage"].dropna().tolist())
print(intersection(marsh_ages, cope_ages))
---
The copy saved on {{snapshot: dinosaur-genera}} gives four
ages for the intersection. They are Albian, Campanian,
Kimmeridgian and Oxfordian.

The pattern `Marsh \d{4}$` in `str.match` looks for Marsh’s
name followed by a space and a four-digit year at the end of
the entry. The second pattern does the same for Cope. A row
naming two authors would fall outside this comparison.
`dropna()` leaves out entries where the age is missing.
```

</div>

<div class="dl-world" data-world="exoplanets">

Do we see the same methods of finding planets at different
distances from Earth? In this file, `near` includes methods used
at distances under 50 light years and `far` includes those used
at distances over 1,000 light years.

Which methods appear in `near` alone and which in `far` alone?

```python exec
id: sets-near-and-far--exoplanets
planets = await load_csv("exoplanets.csv")
near = make_set(planets[planets.distance_ly < 50]["method"].tolist())
far = make_set(planets[planets.distance_ly > 1000]["method"].tolist())
print(near)
print(far)
```

```solution
planets = await load_csv("exoplanets.csv")
near = make_set(planets[planets.distance_ly < 50]["method"].tolist())
far = make_set(planets[planets.distance_ly > 1000]["method"].tolist())
print(difference(near, far))
print(difference(far, near))
---
`difference(near, far)` gives Astrometry and Imaging. The reverse
comparison gives five methods, including Microlensing.

What does “only in `near`” mean here? The file includes a planet
found by Imaging at 750.2 light years, between our two groups.
We’d need more evidence to say how far away a planet could be
and still be detected by Imaging.
```

</div>

<div class="dl-world" data-world="book-characters">

*Frankenstein* opens with four letters from the explorer Robert
Walton. The file counts these as chapters 1 to 4. Which names
from the table occur in those letters, and do all of them turn
up again later?

The cell prints `later`. How could we display `in_letters` and
test whether it’s a subset of `later`?

```python exec
id: sets-the-letters--book-characters
characters = await load_csv("book-characters.csv")
named = characters[(characters.book == "frankenstein") & (characters.mentions > 0)]
in_letters = make_set(named[named.chapter <= 4]["character"].tolist())
later = make_set(named[named.chapter > 4]["character"].tolist())
print(later)
```

```solution
characters = await load_csv("book-characters.csv")
named = characters[(characters.book == "frankenstein") & (characters.mentions > 0)]
in_letters = make_set(named[named.chapter <= 4]["character"].tolist())
later = make_set(named[named.chapter > 4]["character"].tolist())
print(in_letters)
print(is_subset(in_letters, later))
---
Of the names this table tracks, only Walton’s appears in the
letters. His name appears again later, so the test returns `True`.

Victor is already part of the story. Walton refers to him as
“the stranger”. What would we miss if we used the list of names
to decide who was there?
```

</div>

<div class="dl-world" data-world="games-of-chance">

A deck has 52 cards, with 13 ranks in each of four suits. The cell
represents each card as a pair, `(rank, suit)`. It makes one set
of hearts and another of picture cards (jacks, queens and kings).

How many cards are hearts or picture cards, including those
that are both? We could count the union directly. How could
the size of the intersection help us check our answer?

```python exec
id: sets-hearts-and-pictures--games-of-chance
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
suits = ["clubs", "diamonds", "hearts", "spades"]
deck = []
for suit in suits:
    for rank in ranks:
        deck.append((rank, suit))

hearts = []
pictures = []
for card in deck:
    if card[1] == "hearts":
        hearts.append(card)
    if card[0] in ["J", "Q", "K"]:
        pictures.append(card)
hearts = make_set(hearts)
pictures = make_set(pictures)
```

```solution
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
suits = ["clubs", "diamonds", "hearts", "spades"]
deck = []
for suit in suits:
    for rank in ranks:
        deck.append((rank, suit))

hearts = []
pictures = []
for card in deck:
    if card[1] == "hearts":
        hearts.append(card)
    if card[0] in ["J", "Q", "K"]:
        pictures.append(card)
hearts = make_set(hearts)
pictures = make_set(pictures)
print(len(union(hearts, pictures)))
print(len(hearts) + len(pictures) - len(intersection(hearts, pictures)))
---
There are 22 cards. Adding 13 hearts and 12 picture cards counts
the jack, queen and king of hearts twice, so we subtract 3.

If you print `hearts` you’ll see `"10"` before `"2"`. The ranks are
strings, so Python compares their first characters, `"1"` and `"2"`.
The merge walk works as long as both lists use the same ordering.
```

</div>

## Sets in practice

For the next two problems, we’ll use Python’s built-in sets and
the operators from the first cell.

**10.** Two timetables list the modules each student takes.
Which modules do they share, which appear only on the first
timetable, and how many different modules are there altogether?

```python exec
id: sets-two-timetables
ann = {"maths", "programming", "databases", "networks"}
ben = {"programming", "databases", "web", "security"}
```

```solution
ann = {"maths", "programming", "databases", "networks"}
ben = {"programming", "databases", "web", "security"}
print(sorted(ann & ben))
print(sorted(ann - ben))
print(len(ann | ben))
---
The intersection gives `['databases', 'programming']`. Taking
the second timetable away from the first leaves
`['maths', 'networks']`. The union contains six modules.
```

**11.** For these two mailing lists, let’s count `Ada@example.org`
and `ada@example.org` as the same address. Which addresses appear
on both lists when we ignore capital letters? The cell expects
`common` to hold the shared addresses in lower case.

```python exec
id: sets-two-mailing-lists
first = ["Ada@example.org", "grace@example.org", "Alan@Example.org"]
second = ["ada@example.org", "linus@example.org", "alan@example.org"]
common = set()
print(sorted(common))
```

```inputs
sorted(common)
```

```hint
`.lower()` gives us a lower-case version of one address. We could
use a loop or a set comprehension to do that for each list
before finding the intersection.
```

```solution
first = ["Ada@example.org", "grace@example.org", "Alan@Example.org"]
second = ["ada@example.org", "linus@example.org", "alan@example.org"]
common = {e.lower() for e in first} & {e.lower() for e in second}
print(sorted(common))
---
The result is `['ada@example.org', 'alan@example.org']`. Each set
comprehension converts the addresses to lower case before `&`
compares the two sets. We’ve chosen that matching rule for this
exercise. For a real mailing list, we’d need to check which
addresses the service treats as equivalent.
```

**12.** How could you list the subsets of $\{a, b, c\}$ in a way
that makes it easy to check whether you’ve found all eight?

<details class="dl-answer"><summary>answer</summary>

One option is to group them by size. We have $\emptyset$,
then $\{a\}$, $\{b\}$ and $\{c\}$, then the pairs $\{a,b\}$,
$\{a,c\}$ and $\{b,c\}$, and finally $\{a,b,c\}$.

Another option is to count from 0 to 7 in binary. Each bit
represents one item. Reading from the right, a 1 includes the
item and a 0 leaves it out. For example, `101` gives us `a` and
`c`. The following code uses this idea.

```python
items = ["a", "b", "c"]
for pattern in range(2 ** len(items)):
    print([items[i] for i in range(len(items)) if pattern >> i & 1])
```

The expression `pattern >> i` moves bit `i` to the rightmost
position. The `& 1` picks out that bit. Each pattern of $n$ bits
selects a different subset, giving $2^n$ subsets in all.

</details>

## From earlier

**13.** From *Searching a list*. There are three copies of 7 in
`[1, 3, 7, 7, 7, 9]`. This search stops as soon as it finds one.

```python exec
id: sets-from-earlier-repeats
def binary_search(items, target):
    low = 0
    high = len(items) - 1
    while low <= high:
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


print(binary_search([1, 3, 7, 7, 7, 9], 7))
```

```predict
type: number

Which index will the cell print, counting from 0?
```

<details class="dl-answer"><summary>why</summary>

The first index checked is `(0 + 5) // 2`, which gives 2.
There’s a 7 at that index, so the search returns `2`.

This happens to be the first 7. What if the list were `[1, 7, 7, 7, 9]`?
The search would still start at index 2, even though there’s
another 7 at index 1. When we only want a yes or no, either
match is enough.

</details>

**14.** From *Looking things up by name*. Suppose we add the
numbers 3, 1 and 2 to an empty set, in that order. We also use
them as keys in a dictionary. In which order could we expect
to read them back?

<details class="dl-answer"><summary>answer</summary>

The dictionary keeps the keys in the order we added them, so
we’ll get 3, 1, 2. A set makes no promise about the order.
To be sure of getting 1, 2, 3, we can use `sorted()`.

Python uses a *hash table* for both structures. A number called
a *hash* helps it decide where to look for an item. A dictionary
also keeps track of the order in which we added its keys.

Looking up an item in a hash table takes roughly constant time
on average. A binary search in a sorted list takes at most about
$\log_2 n$ steps for a list of $n$ items. The sorted list has
an advantage if we want its smallest item. Where would you look?

</details>

**15.** From *Sorting a list*. Our `make_set` function sorts the
items before it looks for repeats. For 10,000 items, how many
comparisons would selection sort make? How does that compare
with an estimate of $n \log_2 n$ for Python’s `sorted()`?

<details class="dl-answer"><summary>answer</summary>

Selection sort makes $\frac{n(n-1)}{2}$ comparisons. With
10,000 items that’s 49,995,000. The estimate for `sorted()`
is about 133,000. Its actual count depends on how much order
there is in the input.

Once the items are sorted, `make_set` only needs one pass to
remove repeats. Which stage would you expect to take most of
the time on a long list in random order?

</details>
