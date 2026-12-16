---
title: "Sets: building them from sorted lists"
year: "2026-2027"
version: 2026.09.26.1
worlds:
  dinosaurs: Dinosaurs and their fossils, what has been found, where, and how old it is.
  exoplanets: Planets around other stars, and the ways they were found.
  book-characters: The people in six novels, chapter by chapter.
  games-of-chance: Dice, cards and coins, and the games people play with them.
datasets: [dinosaur-finds, exoplanets, book-characters]
covers:
  making-a-set:
    covers: [MIT-2.1]
  membership-testing:
    covers: [MIT-2.1]
  set-operations-the-merge-pattern:
    covers: [MIT-2.2]
  set-language-and-notation:
    covers: [MIT-2.1]
  sets-in-the-worlds:
    covers: [MIT-2.2]
---

# Sets: building them from sorted lists

Two teams are digging for fossils in the same valley. For each
bone, they write down the name of the dinosaur it came from.
The notebooks below are made up. The dinosaurs are real.

```python exec
id: sets-two-digs
dig_one = ["Allosaurus", "Stegosaurus", "Allosaurus", "Diplodocus", "Stegosaurus", "Allosaurus"]
dig_two = ["Diplodocus", "Camarasaurus", "Allosaurus", "Diplodocus"]

print(len(dig_one) + len(dig_two), "lines in the two notebooks")
print(len(set(dig_one + dig_two)), "different dinosaurs")
```

```predict
type: number

There are 10 entries in all. How many different names will the second
line of output report?
```

There are four names. Whether Allosaurus appears once or a dozen
times, it contributes one name to the total.

Python’s `set()` collects the distinct names. In maths, a *set* is
a collection of elements. What matters is which elements belong to
it. Repeating an element or changing the order leaves the set
unchanged. We write sets in curly brackets, so $\{3, 1, 4, 1, 5\}$
and $\{1, 3, 4, 5\}$ describe the same set.

Keeping the notebooks separate lets us ask other questions.

- Did the first team find Diplodocus?
- Which names appear in both notebooks?
- What did the second team find that the first team missed?

We’ll build functions to answer all three. Later we’ll use
[Venn diagrams](tutorial:venn-diagrams) to draw the overlap and
[logic](tutorial:logic-and-truth) to describe it with *and* and *or*.

## Why sorted lists?

If order makes no difference to a set, why bother sorting it?

Imagine looking for Diplodocus on a page of names in alphabetical
order. Once you reach Stegosaurus you know you’ve passed the place
where Diplodocus would be. Given two alphabetical lists, you can
also work through them side by side, looking for matches.

We’ll use sorted lists with no repeats to represent our sets. That
lets us use the binary search from [Searching a list](tutorial:finding-things)
and a way of combining lists called a *merge*.

Python’s built-in `set` uses a different technique called *hashing*.
It can use a value to work out where to look for it. We’ll compare
the two approaches at the end.

## Making a set

Where would you look for repeats in `[3, 1, 4, 1, 5]`? After sorting,
the list is `[1, 1, 3, 4, 5]`. All copies of the same number now sit
together. That means we only have to compare each item with the last
one we kept.

```text
SORT the items
CREATE an empty result list
FOR each item in the sorted items:
    IF result is empty OR item is different from the last item in result:
        APPEND item to result
RETURN result
```

How would you turn that plan into `make_set(items)`? The first
call uses one of our notebooks. The tests include a list with
three identical items and a list with no items at all.

```python exec
id: sets-make-set
def make_set(items):
    """Return a sorted list of the different items, with no repeats."""
    # Your code here


print(make_set(dig_one))
```

```inputs
make_set([3, 1, 4, 1, 5, 9, 2, 6, 5, 3])
make_set([1, 1, 1])
make_set([])
make_set(dig_one + dig_two)
```

```hint
`sorted(items)` gives us a new list in order. If `result` already
holds something, `result[-1]` gives us its last item. What could we
check first so that we can also handle an empty `result`?
```

```solution
def make_set(items):
    """Return a sorted list of the different items, with no repeats."""
    result = []
    for item in sorted(items):
        if len(result) == 0 or item != result[-1]:
            result.append(item)
    return result


print(make_set(dig_one))
---
For the first item, `len(result) == 0` is true. That’s enough for
`or`, so Python skips the rest of the test. This matters because
looking up `result[-1]` in an empty list would raise an `IndexError`.
From the second item onwards we have a value to compare with.
```

Both teams recorded Stegosaurus. One wrote the name with a
capital S and the other used a lower-case s. Will `make_set`
keep both spellings?

Once you’ve run the cell that defines `make_set`, you can
check your prediction below.

```python exec
id: sets-capitals
print(make_set(["stegosaurus", "Allosaurus", "Stegosaurus", "Allosaurus"]))
```

```predict
Which list will Python print?

- `['Allosaurus', 'Stegosaurus']`
  - This would give each dinosaur one entry. What would we need
    to do to make the two spellings match?
- `['Allosaurus', 'Stegosaurus', 'stegosaurus']`
  - The two copies of `"Allosaurus"` match exactly. Python treats
    a lower-case s and a capital S as different characters.
- `['Allosaurus', 'Allosaurus', 'Stegosaurus', 'stegosaurus']`
  - Sorting the entries puts both copies of `"Allosaurus"`
    together. What does `make_set` do when it finds a repeat?
```

<details class="dl-answer"><summary>What it shows</summary>

There are three entries in `['Allosaurus', 'Stegosaurus', 'stegosaurus']`.
The two copies of `"Allosaurus"` match exactly. The other names
start with different characters, `S` and `s`.

If we want both spellings to count as one name, we can use
`.lower()` on each name before we make the set. What information
would we give up by doing that?

</details>

## Membership testing

Does the list include Diplodocus? A question about *membership*
only needs a yes or no.

The binary search in [Searching a list](tutorial:finding-things)
returned an index for a match and `-1` if the item was missing.
Let’s adapt it for `is_member(s, item)`. With `s` already sorted,
when can we return `True`, and when can we be sure of `False`?

```python exec
id: sets-is-member
def is_member(s, item):
    """Return True if item is in the sorted set s, and False if it is not."""
    # Your code here


found = ["Allosaurus", "Camarasaurus", "Diplodocus", "Stegosaurus"]
print(is_member(found, "Diplodocus"))
print(is_member(found, "Tyrannosaurus"))
```

```inputs
is_member(found, "Diplodocus")
is_member(found, "Tyrannosaurus")
is_member([], "Allosaurus")
is_member([1, 3, 5, 7], 7)
is_member([1, 3, 5, 7], 0)
```

```hint
`low` and `high` mark the first and last positions still worth
checking. If the middle item is smaller than the one we want,
we can move `low` past the middle. Which way would `high` move
if the middle item were too large?
```

```solution
def is_member(s, item):
    """Return True if item is in the sorted set s, and False if it is not."""
    low = 0
    high = len(s) - 1
    while low <= high:
        middle = (low + high) // 2
        if s[middle] == item:
            return True
        if s[middle] < item:
            low = middle + 1
        else:
            high = middle - 1
    return False


found = ["Allosaurus", "Camarasaurus", "Diplodocus", "Stegosaurus"]
print(is_member(found, "Diplodocus"))
print(is_member(found, "Tyrannosaurus"))
---
A match gives us `True` straight away. If `low` passes `high`,
we’ve run out of places to look, so we return `False`. This also
covers an empty list, where `low` starts at 0 and `high` at −1.
```

```question
id: sets-how-many-looks
type: multiple-choice
answer: 1

A set has 1,000 elements. At most, about how many elements does
`is_member` look at before it can say an item is not there?

- About 10
  - Each check leaves at most half the list to search. After nine checks, at most one element remains.
- About 500
  - We might look at about half the list in a typical successful search from the front. Here the very first check rules out at least half the list.
- 1,000
  - We might need all 1,000 checks in an unsorted list. The order here lets us rule out many places at once.
```

## Set operations: the merge pattern

Let’s call the names in the first notebook $A$ and the names
in the second $B$. Three ways of comparing them are worth
a closer look.

- The *union* includes every name that appears in either notebook,
  including names in both.
- The *intersection* keeps just the names the teams have in common.
- The *difference* $A \setminus B$ gives us the names in the first
  notebook that are missing from the second.

A *merge* combines two sorted lists by reading them side by side.
Merge sort uses this step repeatedly to put a longer list in order.

Here’s a *merge walk* for the union. We’ll use numbers so it’s
easier to follow the comparisons. A *pointer* marks our place
in each list. Here that means an index, `i` in list `a` and `j` in
list `b`. Both start at 0.

- When the values match, we keep one copy and move both pointers
  forward.
- When they differ, we keep the smaller value and move just
  its pointer. The larger value may still match something further
  along.
- When we reach the end of one list, we copy whatever remains
  in the other.

In the picture, the first two values match. The next comparison
is between 3 and 2. Why do we leave the pointer on 3?

![Two sorted lists start with 1. We keep one 1, then take 2 from b,
3 and 4 from a, and one 5 where the lists match again. We finish
with the remaining 7 and 8 from b.](merge-walk.svg)

Each pointer moves forward through its own list once. With $n$
elements in one list and $m$ in the other, that’s at most $n + m$
steps. We write the running time as $O(n + m)$.

For two lists of 1,000 elements each we need at most 2,000 steps.
Comparing every possible pair would take $1{,}000 \times 1{,}000$,
or a million comparisons.

The next cell uses the same lists as the diagram. Where in the
code do the two pointers move together?

```python exec
id: sets-union
def union(a, b):
    """Return a sorted list of the elements in a or b, or both."""
    result = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            result.append(a[i])
            i = i + 1
            j = j + 1
        elif a[i] < b[j]:
            result.append(a[i])
            i = i + 1
        else:
            result.append(b[j])
            j = j + 1
    # One list has run out. Everything left in the other one goes in.
    while i < len(a):
        result.append(a[i])
        i = i + 1
    while j < len(b):
        result.append(b[j])
        j = j + 1
    return result


a = [1, 3, 4, 5]
b = [1, 2, 5, 7, 8]
print("a:", a)
print("b:", b)
print("union:", union(a, b))
```

```predict
What will the last line print?

- union: [1, 2, 3, 4, 5, 7, 8]
  - Every element of either set, once each, in order.
- union: [1, 3, 4, 5, 1, 2, 5, 7, 8]
  - The two sets, one after the other.
- union: [1, 5]
  - The elements the two sets share.
```

What would happen if the matching case added two copies of
`a[i]`? You can try it by repeating the first `result.append(a[i])`
line. Before using `union` again below, remove the extra line
and run the cell again.

<details class="dl-answer"><summary>What each part does</summary>

- The first `while` compares values while both lists have something
  left to check.
- On a match, we add one copy to the union and move both pointers.
  Repeating the `append` line would give us two copies of 1 and
  two copies of 5.
- The last two loops pick up any remaining values. In this example,
  `a` runs out first, so the loop for `b` adds 7 and 8. If the
  lists finish together, both loops are skipped.

</details>

### Your turn

Here are the two teams’ finds as sorted lists. Running this first
cell gives us `first_dig` and `second_dig` for the three functions
that follow.

You can use `union` as a starting point for each function. The
pointers still move in the same way. What changes is which values
we keep, both during the comparisons and at the end.

```python exec
id: sets-the-digs-as-sets
first_dig = ["Allosaurus", "Diplodocus", "Stegosaurus"]
second_dig = ["Allosaurus", "Camarasaurus", "Diplodocus"]
```

Which names did both teams record? Let’s write `intersection(a, b)`
to return the names they share.

```python exec
id: sets-intersection
def intersection(a, b):
    """Return a sorted list of the elements in both a and b."""
    # Your code here


print(intersection(first_dig, second_dig))
```

```inputs
intersection([1, 3, 4, 5], [1, 2, 5, 7, 8])
intersection([1, 2, 3], [4, 5, 6])
intersection([], [1, 2])
intersection(first_dig, second_dig)
```

```hint
Suppose one list has reached Diplodocus and the other is still
on Camarasaurus. Could Camarasaurus appear later in the first
list? Which pointer can we move on?
```

```solution
def intersection(a, b):
    """Return a sorted list of the elements in both a and b."""
    result = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            result.append(a[i])
            i = i + 1
            j = j + 1
        elif a[i] < b[j]:
            i = i + 1
        else:
            j = j + 1
    return result


print(intersection(first_dig, second_dig))
---
Allosaurus and Diplodocus appear in both lists. We only need
`append` when we find a match. Once either list runs out there
are no more pairs to compare.
```

What did the first team find that the second team missed? For
`difference(a, b)`, the order of the arguments matters. How
would the answer change if we swapped them?

```python exec
id: sets-difference
def difference(a, b):
    """Return a sorted list of the elements in a that are not in b."""
    # Your code here


print(difference(first_dig, second_dig))
```

```inputs
difference([1, 3, 4, 5], [1, 2, 5, 7, 8])
difference([1, 2, 5, 7, 8], [1, 3, 4, 5])
difference([1, 2, 3], [])
difference(first_dig, second_dig)
```

```hint
When `a[i]` is smaller than `b[j]`, every remaining value in `b`
is too large to match it. What can we keep if `b` runs out first?
```

```solution
def difference(a, b):
    """Return a sorted list of the elements in a that are not in b."""
    result = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            i = i + 1
            j = j + 1
        elif a[i] < b[j]:
            result.append(a[i])
            i = i + 1
        else:
            j = j + 1
    while i < len(a):
        result.append(a[i])
        i = i + 1
    return result


print(difference(first_dig, second_dig))
---
The first team alone found Stegosaurus. Swapping the lists gives
us Camarasaurus instead. The last loop only copies values left
in `a`, because every name in the result has to come from `a`.
```

Which names appear in exactly one notebook, whichever team found
them? We call this the *symmetric difference*. How could we build
`symmetric_difference(a, b)` from the functions we have so far?

```python exec
id: sets-symmetric-difference
def symmetric_difference(a, b):
    """Return a sorted list of the elements in exactly one of a and b."""
    # Your code here


print(symmetric_difference(first_dig, second_dig))
```

```inputs
symmetric_difference([1, 3, 4, 5], [1, 2, 5, 7, 8])
symmetric_difference([1, 2], [1, 2])
symmetric_difference(first_dig, second_dig)
```

```hint
One option is to find what each team alone recorded, then combine
the results. Another is to adapt `union`. What would we do
differently when two names match?
```

```solution
def symmetric_difference(a, b):
    """Return a sorted list of the elements in exactly one of a and b."""
    result = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            i = i + 1
            j = j + 1
        elif a[i] < b[j]:
            result.append(a[i])
            i = i + 1
        else:
            result.append(b[j])
            j = j + 1
    return result + a[i:] + b[j:]


print(symmetric_difference(first_dig, second_dig))
---
This version skips matching names. The slices `a[i:]` and `b[j:]`
give us anything left after the loop. At least one of them will
be empty.

We can also write `union(difference(a, b), difference(b, a))`.
Which version would you choose if you wanted someone else to
see what the function does?
```

Here are two ways to check our functions against one another.

- `symmetric_difference(a, b)` equals `difference(union(a, b), intersection(a, b))`
- `len(union(a, b))` equals `len(a) + len(b) - len(intersection(a, b))`

Think of adding the two teams’ counts. Both teams recorded
Allosaurus and Diplodocus, so we’d count each of those names
twice. Subtracting the size of the overlap gives us $3 + 3 - 2 = 4$.

We write $|A|$ for the number of elements in $A$, $A \cup B$ for
the union and $A \cap B$ for the intersection. With those symbols
we can write the same calculation for any two sets.

$$|A \cup B| = |A| + |B| - |A \cap B|$$

This is the *inclusion-exclusion principle*. We use the same
idea in probability when two events can happen together.

The next cell calls `make_set` and all four operations. Once
you’ve run your definitions, what do you expect it to print?

```python exec
id: sets-check-the-connections
a = make_set([3, 1, 4, 1, 5, 9, 2, 6])
b = make_set([5, 7, 2, 8, 1, 8])
print(symmetric_difference(a, b) == difference(union(a, b), intersection(a, b)))
print(len(a), "+", len(b), "-", len(intersection(a, b)), "=", len(union(a, b)))
```

## Set language and notation

Mathematicians use a few special symbols for sets. The examples use
$A = \{1, 2, 3\}$ and $B = \{2, 3, 4\}$.

| Symbol | Read it as | Example |
|---|---|---|
| $\in$ | "is a member of" | $3 \in A$ |
| $\notin$ | "is not a member of" | $4 \notin A$ |
| $\cup$ | union | $A \cup B = \{1, 2, 3, 4\}$ |
| $\cap$ | intersection | $A \cap B = \{2, 3\}$ |
| $\setminus$ | difference | $A \setminus B = \{1\}$ |
| $\subseteq$ | "is a subset of" | $\{1, 3\} \subseteq A$ |
| $\emptyset$ | the empty set, $\{\}$ | $A \cap \{7, 8\} = \emptyset$ |

A set is a *subset* of another if every element of the first also
belongs to the second. In the table, $\{1, 3\}$ is a subset of $A$
because both 1 and 3 are in $A$. Every set is a subset of itself.
Some books use $\subset$ in place of $\subseteq$, while others
reserve $\subset$ for a strictly smaller subset.

The *empty set* has no elements. On paper we can write it as
$\emptyset$ or $\{\}$. In our sorted lists it’s `[]`. Python’s
built-in empty set is `set()`, since `{}` is an empty dictionary.

Could we use one of our functions to tell whether every name
in the first notebook is also in the second? That’s the job of
`is_subset(a, b)`.

```python exec
id: sets-is-subset
def is_subset(a, b):
    """Return True if every element of a is also in b."""
    # Your code here


print(is_subset(["Allosaurus"], second_dig))
print(is_subset(first_dig, second_dig))
```

```inputs
is_subset([1, 3], [1, 2, 3, 4])
is_subset([1, 5], [1, 2, 3, 4])
is_subset([], [1, 2])
is_subset([1, 2], [1, 2])
```

```hint
If every element of `a` is also in `b`, which elements of `a`
would we lose by taking the intersection?
```

```solution
def is_subset(a, b):
    """Return True if every element of a is also in b."""
    return intersection(a, b) == a


print(is_subset(["Allosaurus"], second_dig))
print(is_subset(first_dig, second_dig))
---
The first test asks about Allosaurus alone, so it returns `True`.
The second asks about the whole first notebook. Stegosaurus
is missing from the second notebook, so it returns `False`.

The empty set is a subset of every set. Whatever `b` contains,
`intersection([], b)` gives us `[]` again.
```

Two sets are *equal* when each is a subset of the other. We can
test this with `a == b` because our lists always put the same
elements in the same order. For Python’s built-in sets, `==`
compares the elements directly, regardless of order.

## Sets in the worlds

The world you choose at the top of the page changes the next
problem. Once you’ve run the functions above, you can use them
to finish the cell below.

<div class="dl-world" data-world="dinosaurs">

How many countries have recorded dinosaur finds from both the
Jurassic and the Cretaceous? Which countries appear only in
the Jurassic list?

In `dinosaur-finds.csv`, each row gives a country code and a range
of possible ages for the rock containing the fossil. We count a
find only if the whole range fits within the period. The cell uses
201.4 to 145 million years ago for the Jurassic and 145 to 66
million years ago for the Cretaceous.

```python exec
id: sets-in-the-worlds--dinosaurs
finds = await load_csv("dinosaur-finds.csv", keep_default_na=False)

jurassic = finds[(finds.oldest_mya <= 201.4) & (finds.youngest_mya >= 145)]
cretaceous = finds[(finds.oldest_mya <= 145) & (finds.youngest_mya >= 66)]
jurassic_countries = make_set(jurassic["country_code"].tolist())
cretaceous_countries = make_set(cretaceous["country_code"].tolist())
print(len(jurassic_countries), "countries with Jurassic finds")
print(len(cretaceous_countries), "with Cretaceous finds")

# Which countries have both? Which have only Jurassic finds?
```

```solution
{{include: setup/sets/functions.py}}

finds = await load_csv("dinosaur-finds.csv", keep_default_na=False)

jurassic = finds[(finds.oldest_mya <= 201.4) & (finds.youngest_mya >= 145)]
cretaceous = finds[(finds.oldest_mya <= 145) & (finds.youngest_mya >= 66)]
jurassic_countries = make_set(jurassic["country_code"].tolist())
cretaceous_countries = make_set(cretaceous["country_code"].tolist())

both = intersection(jurassic_countries, cretaceous_countries)
print(len(both), "countries have both")
print(difference(jurassic_countries, cretaceous_countries))
---
In the copy saved on {{snapshot: dinosaur-finds}}, 23 countries
appear in both sets. Seven appear only in the Jurassic set.
The codes CH, KG, LS, NA, PL, VE and ZW stand for Switzerland,
Kyrgyzstan, Lesotho, Namibia, Poland, Venezuela and Zimbabwe.

Why does the cell use `keep_default_na=False`? Namibia’s code is
`NA`, which pandas would otherwise read as a missing value.

A gap in these records could tell us something about where people
have looked or which finds they’ve published. How much can we
infer about where dinosaurs lived?
```

</div>

<div class="dl-world" data-world="exoplanets">

Do all the methods used to find planets before 2000 turn up
again in announcements from 2020 onwards?

In `exoplanets.csv`, `discovered` is the year a discovery was
announced. The cell builds two sets of methods. `early` covers
announcements before 2000 and `recent` covers 2020 onwards.

How could we check whether `early` is a subset of `recent`?
Which methods appear in `recent` but are missing from `early`?

```python exec
id: sets-in-the-worlds--exoplanets
planets = await load_csv("exoplanets.csv")

early = make_set(planets[planets.discovered < 2000]["method"].tolist())
recent = make_set(planets[planets.discovered >= 2020]["method"].tolist())
print(early)
print(len(recent), "methods since 2020")

# Is early a subset of recent? Which methods are only in recent?
```

```solution
{{include: setup/sets/functions.py}}

planets = await load_csv("exoplanets.csv")

early = make_set(planets[planets.discovered < 2000]["method"].tolist())
recent = make_set(planets[planets.discovered >= 2020]["method"].tolist())
print(is_subset(early, recent))
print(difference(recent, early))
---
Both early methods, Pulsar Timing and Radial Velocity, also
appear in `recent`. The test returns `True`. The other way
round, `is_subset(recent, early)` returns `False`.

Seven methods appear in `recent` and are missing from `early`.
Does that mean they first appeared in 2020 or later? Neither
set covers 2000 to 2019. The first entry for Transit in this
file is from 2002. How could we change the first filter to
include those missing years?
```

</div>

<div class="dl-world" data-world="book-characters">

Does every name mentioned in chapter 1 of *Pride and Prejudice*
come up again in chapter 61, the last chapter? Which names
appear in the last chapter but are missing from the first?

The file `book-characters.csv` tracks selected names. It includes
a row for each of those names in every chapter. Why might the
code need the test `mentions > 0` before it builds the sets?

```python exec
id: sets-in-the-worlds--book-characters
characters = await load_csv("book-characters.csv")
pride = characters[(characters.book == "pride-and-prejudice") & (characters.mentions > 0)]

first = make_set(pride[pride.chapter == 1]["character"].tolist())
last = make_set(pride[pride.chapter == 61]["character"].tolist())
print(first)
print(last)

# Is first a subset of last? Who is in the last chapter and not the first?
```

```solution
{{include: setup/sets/functions.py}}

characters = await load_csv("book-characters.csv")
pride = characters[(characters.book == "pride-and-prejudice") & (characters.mentions > 0)]

first = make_set(pride[pride.chapter == 1]["character"].tolist())
last = make_set(pride[pride.chapter == 61]["character"].tolist())
print(is_subset(first, last))
print(difference(last, first))
---
Yes. All five names counted in chapter 1 come up again in
chapter 61. The last chapter also mentions Darcy, Lady Catherine,
Miss Bingley, Mrs Bennet and Wickham.

Mrs Bennet speaks in chapter 1, yet the table records zero
mentions of her name there. How might the answer change if
we counted everyone who speaks?
```

</div>

<div class="dl-world" data-world="games-of-chance">

Suppose you win a game by rolling a double or a total of 8.
Each outcome is a pair of numbers, one for each die. The order
matters, so `(4, 3)` and `(3, 4)` are different outcomes.

An *event* is a set of outcomes. The cell builds two events,
`doubles` and `eights`. Which outcomes belong to both, and
how many belong to at least one of them?

```python exec
id: sets-in-the-worlds--games-of-chance
outcomes = []
for first in range(1, 7):
    for second in range(1, 7):
        outcomes.append((first, second))

doubles = []
eights = []
for pair in outcomes:
    if pair[0] == pair[1]:
        doubles.append(pair)
    if pair[0] + pair[1] == 8:
        eights.append(pair)
doubles = make_set(doubles)
eights = make_set(eights)
print(len(outcomes), "outcomes;", len(doubles), "doubles;", len(eights), "add up to 8")

# The outcomes in both? How many in either?
```

```solution
{{include: setup/sets/functions.py}}

outcomes = []
for first in range(1, 7):
    for second in range(1, 7):
        outcomes.append((first, second))

doubles = []
eights = []
for pair in outcomes:
    if pair[0] == pair[1]:
        doubles.append(pair)
    if pair[0] + pair[1] == 8:
        eights.append(pair)
doubles = make_set(doubles)
eights = make_set(eights)
print(intersection(doubles, eights))
print(len(union(doubles, eights)))
---
Only `(4, 4)` belongs to both events. We can check the size of
the union using inclusion-exclusion. Six doubles plus five ways
to make 8, minus the one roll counted twice, gives ten ways
to win.

With two fair, independent dice, each of the 36 outcomes is
equally likely. The chance of winning is $10/36$.
[What are the chances?](tutorial:what-are-the-chances) takes
this idea further.
```

</div>

## Looking back

What if we give `is_member` the list `[3, 1, 2]` and ask it
to find 3? Following the first comparison by hand might help
explain the result. Which other functions rely on the order of
the input?

The challenge below times Python’s `set` on 100,000 random
numbers. To compare it with `make_set`, you can add your
function and time it on the same list. Do the two results
contain the same elements? What work does `make_set` do that
the built-in version can skip?

```python challenge
import random
import time

numbers = []
for count in range(100000):
    numbers.append(random.randint(1, 50000))

start = time.perf_counter()
python_set = set(numbers)
print(len(python_set), "different numbers, in", round(time.perf_counter() - start, 4), "seconds")

# Paste your make_set here, and time it on the same list.
```

On the next page, [Venn diagrams](tutorial:venn-diagrams), we’ll
draw the sets as circles and count the elements in each region.

## Where to read more

Khan Academy. *Intersection and Union of Sets.*
<https://www.youtube.com/watch?v=jAfNg3ylZAI>. A look at union
and intersection from the maths side.

Python Software Foundation. *The Python Tutorial — Sets.*
<https://docs.python.org/3/tutorial/datastructures.html#sets>.
Examples of Python’s built-in set operations.
