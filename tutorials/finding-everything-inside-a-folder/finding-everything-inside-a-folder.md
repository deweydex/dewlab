---
title: "Recursion: finding every file in a folder tree"
year: "2026-2027"
version: 2026.12.26.1
covers:
  a-structure-that-branches:
    covers: [CMPS-LO1]
  walking-it-with-recursion:
    covers: [CMPS-LO1]
  walking-it-without-recursion:
    covers: [CMPS-LO1]
  depth-first-and-breadth-first:
    covers: [CMPS-LO1]
worlds:
  mazes-and-dungeons: A dungeon whose rooms branch off one another, with a dragon somewhere inside.
  maps-and-networks: A river and the streams that flow into it. The names and lengths are made up.
  collections: A fossil museum, with halls, cabinets and fossils. The ages are rough.
  puzzles: The Tower of Hanoi, a puzzle of discs and three pegs.
---

# Recursion: finding every file in a folder tree

A folder can look empty if you count only the files you
see at the top level. Open its subfolders and there may
be more files several levels down. How could a program
count all of them without knowing the layout in advance?

We'll model a small folder tree with dictionaries and
lists. Two ways of walking through the tree give the same
total. Their visit orders reveal how each method works.

## A structure that branches

Each folder is a dictionary with three keys. `"name"`
identifies the folder, `"files"` holds the files directly
inside it and `"subfolders"` holds a list of folder
dictionaries. An empty subfolder list ends that branch.
You can revisit [looking things up by name](tutorial:looking-things-up-by-name)
for the dictionary syntax.

```python exec
id: a-structure-that-branches-1
photos = {
    "name": "photos",
    "files": ["beach.jpg", "party.jpg"],
    "subfolders": [
        {
            "name": "2025",
            "files": ["new_year.jpg"],
            "subfolders": [
                {"name": "summer", "files": ["swim.jpg"], "subfolders": []}
            ],
        },
        {
            "name": "2026",
            "files": [],
            "subfolders": [
                {"name": "trip", "files": ["day1.jpg", "day2.jpg"], "subfolders": []}
            ],
        },
    ],
}

print(photos["name"])
print(photos["files"])
print(photos["subfolders"][0]["name"])
```

![The photos folder holds two files and two subfolders, 2025 and 2026.
2025 holds one file and one subfolder, summer, which holds one file. 2026
holds no files and one subfolder, trip, which holds two
files.](photos-tree.svg)

This model is a **tree**. We start at one folder, the root.
Each folder below it has one parent, and following the
links downwards never brings us back to a folder we
have already visited.

In the picture, `photos` is at level 0. Its subfolders
`2025` and `2026` are at level 1. Both have a folder at
level 2. `2026` has no files of its own, yet its
subfolder `trip` holds two.

### Your turn

Follow `photos["subfolders"][1]["subfolders"][0]` one
lookup at a time. Predict the folder's name and the number
of files directly inside it, then print both in the cell
below.

```python exec
id: a-structure-that-branches-2
```

## Walking it with recursion

We can split the total into the files directly inside a
folder and the totals from its subfolders. The same rule
applies at every level. Count the files in the diagram,
then compare your total with the cell's output.

```python exec
id: walking-it-with-recursion-1
def count_files(folder):
    total = len(folder["files"])
    for sub in folder["subfolders"]:
        total += count_files(sub)
    return total

print(count_files(photos))
```

The loop calls `count_files` again for each subfolder.
This is **recursion**. When the call for `2025` starts,
the call for `photos` waits with its own `total` still at
2. The call for `2025` has a separate `total` starting
at 1. Each call adds the number returned by each subfolder.

The order in which the calls start differs from the order
in which they return. Look for the first folder to return
a number in the trace below.

<details class="dl-answer"><summary>What happens, call by call</summary>

1. `photos` has 2 files of its own. Then it asks each of its subfolders.
2. `"2025"` has 1 file. It asks its one subfolder, `"summer"`.
3. `"summer"` has 1 file and no subfolders. The loop has nothing to do,
   so it answers 1 straight away.
4. `"2025"` adds that up: 1 + 1 = 2.
5. `"2026"` has 0 files of its own. It asks its one subfolder, `"trip"`.
6. `"trip"` has 2 files and no subfolders, so it answers 2 straight away.
7. `"2026"` adds that up: 0 + 2 = 2.
8. `photos` adds everything up: 2 + 2 + 2 = 6.

</details>

A call can return as soon as its folder has no subfolders.
The loop then makes zero recursive calls. This is the
**base case**. A folder with no files and one subfolder
still has to ask that subfolder for its total.

Each recursive call in this model moves down one level
in a finite tree. That is what brings every branch to a
base case.

### Your turn

Try `deepest_level(folder, level=0)`. The `level` argument
records where the current folder sits in the tree. At
`photos` it starts at 0. Both `summer` and `trip` sit at
level 2, so the call for `photos` should return 2.

You could test your function on `2026`, once with the
default `level` and once with `level=1`. What does the
returned number measure in each call?

```python exec
id: walking-it-with-recursion-2
hint: A folder with no subfolders returns its current level. Pass level + 1 to each subfolder and take the largest level that comes back.
```

## In what order?

`count_files` visits every folder once. In what order? This version
collects the names as it goes.

```python exec
id: in-what-order-1
def visit_order(folder):
    """The folders' names, in the order count_files visits them."""
    order = [folder["name"]]
    for sub in folder["subfolders"]:
        order += visit_order(sub)
    return order

print(" ".join(visit_order(photos)))
```

```predict
type: choice

What will the cell print?

- photos 2025 summer 2026 trip
- photos 2025 2026 summer trip
  - Every folder on one level is visited before the level below it.
- photos 2026 trip 2025 summer
  - The last subfolder is visited first.
```

The recursion goes as deep as it can down the first branch, all the way
to `"summer"`, before it returns for `"2026"`. It finishes one whole
branch before it starts the next.

## Walking it without recursion

We can do the same count without a function that calls itself. This
version uses a `while` loop, as in
[Repeating steps with loops](tutorial:repeating-yourself), and two list
methods you may not have met yet:

- `to_visit.pop()` removes the last item from the list `to_visit`, and
  returns it.
- `to_visit.extend(other_list)` adds every item from `other_list` to the
  end of `to_visit`.

`while to_visit:` continues as long as the list is not empty. Python
treats an empty list as false, and a list with anything in it as true.

```python exec
id: walking-it-without-recursion-1
def count_files_iterative(folder):
    """The number of files, and the order the folders were visited in."""
    total = 0
    order = []
    to_visit = [folder]
    while to_visit:
        current = to_visit.pop()
        order.append(current["name"])
        total += len(current["files"])
        to_visit.extend(current["subfolders"])
    return total, order

total, order = count_files_iterative(photos)
print(total)
print(" ".join(order))
```

```predict
type: choice

The first line is the total, 6. What will the second line say about the
order?

- photos 2026 trip 2025 summer
- photos 2025 summer 2026 trip
  - The same order as the recursion.
- photos 2025 2026 summer trip
  - Every folder on one level before the level below it.
```

After visiting `photos`, the pending list contains
`2025` followed by `2026`. The next `pop()` takes
`2026` from the end. Its child `trip` then goes on the
end and is visited before `2025`.

This version is **iterative** because a loop repeats
the work. The pending list holds folders still to visit.
In the recursive version, Python's **call stack** holds
calls that have started and are waiting to finish. It
keeps each call's local variables and where to resume
when a subfolder returns.

## Depth-first and breadth-first

The recursive walk explores `2025` and its child before
`2026`. The loop explores `2026` and its child first.
Both complete one branch before the next, a **depth-first**
walk. The two versions simply choose siblings in a
different order.

Start again from the pending list with `2025` followed
by `2026`. This time `pop(0)` takes the first entry.
Predict which folders reach the front of the list next.

```python exec
id: depth-first-and-breadth-first-1
def visit_order_by_level(folder):
    order = []
    to_visit = [folder]
    while to_visit:
        current = to_visit.pop(0)
        order.append(current["name"])
        to_visit.extend(current["subfolders"])
    return order

print(" ".join(visit_order_by_level(photos)))
```

```predict
type: choice

What will the cell print?

- photos 2025 2026 summer trip
- photos 2025 summer 2026 trip
  - The same order as the recursion.
- photos 2026 trip 2025 summer
  - The same order as `pop()`.
```

With `pop(0)`, the folders leave in the order they joined.
Taking `2025` adds `summer` behind `2026`, so both level-1
folders are visited before either level-2 folder. A walk
that visits the tree level by level is **breadth-first**.

Both walks visit the same folders. For a count, their
orders give the same total. For a search that stops at
its first match, the order matters. Breadth-first finds
a match at the fewest folder links from the start.

## A real folder tree

The next cell creates a fresh temporary copy of the
example tree, using empty files. In the browser this
example uses Python's own temporary file system. The
cell then prints one line for each folder in the tree.

```python exec
id: a-real-folder-tree-1
import os
import tempfile

root = os.path.join(tempfile.mkdtemp(), "photos")


def make_on_disk(folder, where):
    """Make this folder, its files and its subfolders, at the path where."""
    os.makedirs(where)
    for name in folder["files"]:
        open(os.path.join(where, name), "w").close()
    for sub in folder["subfolders"]:
        make_on_disk(sub, os.path.join(where, sub["name"]))


make_on_disk(photos, root)
for here, subfolders, files in os.walk(root):
    subfolders.sort()
    print(os.path.relpath(here, os.path.dirname(root)), sorted(files))
```

For each folder, `os.walk` gives its path, subfolders
and filenames. `subfolders.sort()` sets the order for
visiting siblings, while `sorted(files)` orders the
filenames for display. Compare the printed paths with
the depth-first and breadth-first orders above.

## Your world

Choose a world and decide what one call should return.
It might return a path, a total, the oldest fossil or
a list of moves. A small case with no branches can help
you check the return value before testing a bigger case.

<div class="dl-world" data-world="mazes-and-dungeons">

A dungeon's rooms branch off one another, like folders: each room leads
on to a few more, and no passage loops back. Can you write
`path_to(room, target)`? It returns the list of room names from `room`
down to the room called `target`, or `None` if that room is not in this
part of the dungeon.

```python exec
id: your-world-1--mazes-and-dungeons
dungeon = {
    "name": "entrance",
    "rooms": [
        {
            "name": "guard room",
            "rooms": [
                {"name": "armoury", "rooms": []},
                {"name": "cellar", "rooms": [{"name": "dragon's lair", "rooms": []}]},
            ],
        },
        {"name": "chapel", "rooms": [{"name": "crypt", "rooms": []}]},
    ],
}


def path_to(room, target):
    """Room names from this room down to target, or None if target is not below it."""
    # Your code here.
```

```hint
If this room is the target, the path is just `[room["name"]]`: that is
the base case. Otherwise, ask each room it leads to. The first one that
returns a path gives the answer: this room's name, then that path.
```

```inputs
path_to(dungeon, "dragon's lair")
path_to(dungeon, "crypt")
path_to(dungeon, "kitchen")
```

```solution
def path_to(room, target):
    """Room names from this room down to target, or None if target is not below it."""
    if room["name"] == target:
        return [room["name"]]
    for next_room in room["rooms"]:
        path = path_to(next_room, target)
        if path is not None:
            return [room["name"]] + path
    return None
---
The returned path includes both ends. It starts at the
entrance, goes through the guard room and cellar, and
ends at the dragon's lair. A call in the armoury returns
`None` and the search continues. An absent target gives
`None` only after every branch has failed.
```

</div>

<div class="dl-world" data-world="maps-and-networks">

A river is a tree too: streams flow into bigger streams, which flow into
the river. Can you write `total_length(river)`? It returns the length in
km of the river and every stream that flows into it, at every level.

```python exec
id: your-world-1--maps-and-networks
river = {
    "name": "Great River", "km": 120, "tributaries": [
        {"name": "Swift Water", "km": 45, "tributaries": [
            {"name": "Hill Brook", "km": 12, "tributaries": []},
            {"name": "Mill Stream", "km": 8, "tributaries": []},
        ]},
        {"name": "Slow Water", "km": 60, "tributaries": [
            {"name": "Bog Burn", "km": 15, "tributaries": [
                {"name": "Moss Rill", "km": 4, "tributaries": []},
            ]},
        ]},
    ],
}


def total_length(river):
    """The length of this river and every stream that flows into it."""
    # Your code here.
```

```hint
It is `count_files`, with `river["km"]` in place of the number of files,
and `"tributaries"` in place of `"subfolders"`.
```

```inputs
total_length(river)
total_length(river["tributaries"][1])
total_length({"name": "Moss Rill", "km": 4, "tributaries": []})
```

```solution
def total_length(river):
    """The length of this river and every stream that flows into it."""
    total = river["km"]
    for stream in river["tributaries"]:
        total += total_length(stream)
    return total
---
The length is 264 km, including 120 km for the Great
River itself. Starting at Slow Water gives 79 km.
Moss Rill gives 4 km straight away because its list
of tributaries is empty. A tributary is a stream that
flows into another stream or river.
```

</div>

<div class="dl-world" data-world="collections">

A fossil museum has halls, and cabinets inside the halls, and each
holds fossils, with their rough age in millions of years. Can you write
`oldest(room)`? It returns `(age, name)` for the oldest fossil in this
room or any room inside it, or `None` if there are no fossils there at
all.

```python exec
id: your-world-1--collections
museum = {
    "name": "museum", "fossils": [], "rooms": [
        {"name": "sea hall", "fossils": [("trilobite", 500), ("ammonite", 200)], "rooms": [
            {"name": "shell cabinet", "fossils": [("brachiopod", 450)], "rooms": []},
        ]},
        {"name": "dinosaur hall", "fossils": [("Tyrannosaurus", 66)], "rooms": [
            {"name": "bird cabinet", "fossils": [("Archaeopteryx", 150)], "rooms": []},
            {"name": "ice age room", "fossils": [("woolly mammoth", 0.01)], "rooms": []},
        ]},
    ],
}


def oldest(room):
    """(age, name) of the oldest fossil in this room or inside it, or None."""
    # Your code here.
```

```hint
Start with `best = None`. Check this room's own fossils, then ask each
room inside it, and keep whichever is older. A room with no fossils
anywhere inside it gives `None`.
```

```inputs
oldest(museum)
oldest(museum["rooms"][1])
oldest({"name": "empty", "fossils": [], "rooms": []})
```

```solution
def oldest(room):
    """(age, name) of the oldest fossil in this room or inside it, or None."""
    best = None
    for name, age in room["fossils"]:
        if best is None or age > best[0]:
            best = (age, name)
    for inner in room["rooms"]:
        found = oldest(inner)
        if found is not None and (best is None or found[0] > best[0]):
            best = found
    return best
---
The museum returns `(500, "trilobite")`. Starting at
the dinosaur hall returns `(150, "Archaeopteryx")`
because the bird cabinet has the oldest fossil in
that branch. The empty example returns `None`, so its
caller has no age to compare.
```

</div>

<div class="dl-world" data-world="puzzles">

The Tower of Hanoi has three pegs, A, B and C, and a pile of discs on
A, largest at the bottom. The task is to move the whole pile to C, one
disc at a time, never putting a larger disc on a smaller one. To move `n` discs, transfer the top `n - 1` from the source
to the spare peg. Move the largest disc to the target, then
transfer the `n - 1` from the spare to the target. Can you write `hanoi(n, source, target, spare)`, which returns the
list of moves as `(from, to)` pairs?

```python exec
id: your-world-1--puzzles
def hanoi(n, source, target, spare):
    """The moves that carry n discs from source to target, as (from, to) pairs."""
    # Your code here.
```

```hint
Moving 0 discs takes no moves: that is the base case. Otherwise, the
moves are: `hanoi(n - 1, source, spare, target)`, then
`(source, target)`, then `hanoi(n - 1, spare, target, source)`.
```

```inputs
hanoi(1, "A", "C", "B")
hanoi(2, "A", "C", "B")
len(hanoi(10, "A", "C", "B"))
```

```solution
def hanoi(n, source, target, spare):
    """The moves that carry n discs from source to target, as (from, to) pairs."""
    if n == 0:
        return []
    return (hanoi(n - 1, source, spare, target)
            + [(source, target)]
            + hanoi(n - 1, spare, target, source))
---
With two discs, the first move is A to B. The largest
disc goes A to C, then the smaller disc goes B to C.
Ten discs give 1,023 moves. An extra disc adds one move
for the largest and uses the smaller sequence twice.
This is why the count is $2^n - 1$ for $n$ discs.
```

</div>

## Where to read more

Sedgewick, R. and Wayne, K. (2011). *Algorithms* (4th ed.). Addison-Wesley.
Chapter 4 covers graphs, and the depth-first and breadth-first traversal
strategies this page builds by hand for a tree. It goes much deeper than
this course needs, but it is worth knowing it is there.

Python Software Foundation. *os.walk().*
<https://docs.python.org/3/library/os.html#os.walk>. This is the standard
library function that walks a real folder tree on disk. It is the same
shape this page built by hand with a plain dictionary.

Reducible (2020). *Depth First Search (DFS) Explained: Algorithm,
Examples, and Code.* <https://www.youtube.com/watch?v=PMMc4VsIacU>.
When we walk a folder tree, we do one kind of depth-first search. It goes
as deep as it can, then returns and tries the next branch. Reducible shows
it on other shapes too, with a recursive version and a loop version, as
this page does. The video is about twenty-one minutes long.
