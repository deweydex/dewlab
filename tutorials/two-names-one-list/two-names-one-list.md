---
title: "Two names, one list: a closer look at copying"
year: "2026-2027"
version: 2026.11.30.1
---

# Two names, one list: a closer look at copying

In [Comprehensions, grids and aliasing](tutorial:comprehensions-and-grids#two-names-for-one-list),
we saw a change made through `copy` appear when we displayed `row`.
What does an assignment such as `copy = row` actually do when the value
already has a name? We can investigate two possible interpretations.

**Idea A.** Perhaps `other = width` creates a copy. Under that interpretation,
`other` and `width` refer to separate objects, so changing one object would
leave the other unchanged.

**Idea B.** `other = width` gives the same value a second name. Nothing is
copied.

## An experiment

The cell below compares two kinds of value: a number and a *list*{.term}.
In each case, we begin with one name, give the value a second name, then
make a change. What difference might the type of value make?

```python exec
id: an-experiment-1
width = 5
other = width
other = 7
print(width)

row = [5]
other_row = row
other_row[0] = 7
print(row)
```

Under idea A, the original values should remain unchanged: `width` would
still be 5 and `row` would still be `[5]`.

Idea B says something different for each half. In the first half,
`other = 7` gives the name `other` a new value, so `width` still names 5.
In the second half, `row` and `other_row` are two names for one list, and
`other_row[0] = 7` changes that list. So `row` shows the change.

```predict
type: choice

What will the two lines print?

- 5, then [5]
  - This is what idea A predicts: two copies.
- 5, then [7]
  - This is what idea B predicts: one list with two names.
- 7, then [7]
```

The cell displays 5 followed by `[7]`, supporting idea B. The important
distinction is between the two lines that make a change:

- `other = 7` associates `other` with a different value, while `width`
  continues to refer to 5.
- `other_row[0] = 7` changes an item of the existing list. Both names
  still refer to that list, so the change is visible through either name.

Numbers are *immutable*: their values cannot be changed in place. Lists
are *mutable*, which means we can change their contents while keeping
the same list object. Sharing a mutable object lets changes made through
one reference become visible through another.

How might we change one line in the list example above so that `row`
still displays `[5]`?

<details class="dl-answer"><summary>two possible changes</summary>

`other_row = row[:]` makes a new list with the same items, so the change
goes to the new list. Or `other_row = [7]`, which, like `other = 7`, moves
the name to a new list and leaves `row` alone.

</details>

## What each idea counts

After `other_row = row`, the two ideas disagree about how many list objects
exist.

Idea A counts two lists, `row` and `other_row`. Each holds `[5]`. Under this interpretation, changing one list would
leave the other unchanged.

Idea B counts one list with two names. A change to that list shows under
both names.

For a number, the two ideas give the same result. A number cannot be
changed in place, so one number with two names looks the same as two
numbers. For a list, they differ. `other_row[0] = 7` changes the list in
place. Idea A says `row` is still `[5]`. Idea B says `row` is now `[7]`,
and that is what the experiment printed.

A shared document works in the same way. Two people hold the link to one
document. Both people see changes made to the shared document.

## Where else it happens

The same distinction matters when we use `*` to construct a *grid*{.term}.
Does repeating a row create separate lists, or several references to one
list? What output would each interpretation predict in the next cell?

```python exec
id: where-else-it-happens-1
grid = [[0, 0]] * 2
grid[0][0] = 1
print(grid)
```

```predict
type: choice

What will the final line display?

- [[1, 0], [0, 0]]
- [[1, 0], [1, 0]]
```

The result is `[[1, 0], [1, 0]]`. Repeating the outer list with `* 2`
creates two positions, each containing a reference to the same inner list.
Changing an item through `grid[0]` is therefore visible through `grid[1]`.

In the following experiment, a slider controls the number of row positions.
The function `id()` returns an identifier for an object during its lifetime.
References to the same list produce the same identifier, allowing the last
line to count the distinct list objects in the grid.

```python exec
id: where-else-it-happens-2
rows = slider("rows", 1, 6, step=1, value=2, id="rows").value

grid = [[0, 0]] * rows
grid[0][0] = 1
print(grid)
print("rows in the grid:", len(grid))
print("different lists in the grid:", len({id(line) for line in grid}))
```

As we vary the slider from 1 to 6, how does the number of row positions
compare with the number of distinct list objects? Our next challenge is to
change the cell above so that only the first row displays a 1.

<details class="dl-answer"><summary>one possible change</summary>

`grid = [[0, 0] for _ in range(rows)]` creates a new list for each row, so every row position refers to a
distinct object.

</details>

## Where to read more

Ned Batchelder's talk *Facts and Myths about Python Names and Values*
(PyCon 2015) explains names and values with pictures. The talk and slides
are available [on his website](https://nedbatchelder.com/text/names1.html).
