---
title: "Recursion: finding every file in a folder tree — Practice"
practice_for: finding-everything-inside-a-folder
year: "2026-2027"
version: 2026.12.26.1
worlds:
  mazes-and-dungeons: A dungeon whose rooms branch off one another, with a dragon somewhere inside.
  maps-and-networks: A river and the streams that flow into it. The names and lengths are made up.
  collections: A fossil museum, with halls, cabinets and fossils. The ages are rough.
  puzzles: The Tower of Hanoi, a puzzle of discs and three pegs.
---

# Recursion: finding every file in a folder tree — Practice

Start with the three predictions or try writing a function. After a first attempt, the worked answers give you something to compare with your own reasoning.

## Tools

```python exec
id: tools-1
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


def count_files(folder):
    total = len(folder["files"])
    for sub in folder["subfolders"]:
        total += count_files(sub)
    return total


print(count_files(photos))
```

## The base case

**1.** An empty folder holds no files and no subfolders.

```python exec
id: the-base-case-1
print(count_files({"name": "empty", "files": [], "subfolders": []}))
```

```predict
type: number

What will the cell print?
```

<details class="dl-answer"><summary>why</summary>

The cell prints `0`. The empty file list gives an initial total of `0`, and the empty subfolder list gives the loop nothing to visit. Compare with `2026` above. Its file list is also empty, but `count_files` still needs to visit `trip`.

</details>

**2.** Write `deepest_level(folder, level=0)` to return the largest level number in the tree. The first call starts at level `0`, so an empty `photos` folder would have a deepest level of `0`.

```python exec
id: the-base-case-2
def deepest_level(folder, level=0):
    """How many levels down the deepest subfolder is."""
    # Your code here.
```

```hint
A folder with no subfolders returns its current `level`. For a folder with children, pass `level + 1` into each recursive call. Which of the reported levels should the parent return?
```

```inputs
deepest_level(photos)
deepest_level({"name": "empty", "files": [], "subfolders": []})
deepest_level({"name": "a", "files": [], "subfolders": [{"name": "b", "files": [], "subfolders": [{"name": "c", "files": [], "subfolders": [{"name": "d", "files": [], "subfolders": []}]}]}]})
```

```solution
def deepest_level(folder, level=0):
    """How many levels down the deepest subfolder is."""
    if not folder["subfolders"]:
        return level
    return max(deepest_level(sub, level + 1) for sub in folder["subfolders"])
---
`photos` is 2 deep: `"summer"` and `"trip"` are both on level 2. A
folder with no subfolders is level 0 on its own. A chain of four
folders, each inside the one before, is 3 deep.
```

## A different tree

**3.** The `work` tree gives us another way to check `count_files`. One folder has files of its own and two branches to visit.

```python exec
id: a-different-tree-1
work = {
    "name": "work",
    "files": ["report.docx"],
    "subfolders": [
        {
            "name": "clients",
            "files": [],
            "subfolders": [
                {"name": "acme", "files": ["invoice.pdf", "contract.pdf"], "subfolders": []},
            ],
        },
        {"name": "archive", "files": ["old.docx", "older.docx", "oldest.docx"], "subfolders": []},
    ],
}
print(count_files(work))
```

```predict
type: number

Add up every file at every level by hand. What will the cell print?
```

<details class="dl-answer"><summary>why</summary>

It prints `6`: one file directly in `work`, two in `"acme"`, and three
in `"archive"`. `"clients"` holds no files of its own, only a
subfolder, so it adds nothing by itself.

</details>

## Levels and paths

**4.** Write `folders_at_level(folder, level)` to list the folders exactly `level` steps below the starting folder, in the order of the subfolder lists. For this function, `level` starts as the distance still to go.

```python exec
id: levels-and-paths-1
def folders_at_level(folder, level):
    """The names of the folders exactly this many levels down."""
    # Your code here.
```

```hint
Level 0 is the folder itself: `[folder["name"]]`. Any deeper level is
the same question, one level less, asked of each subfolder, with the
answers joined together.
```

```inputs
folders_at_level(photos, 1)
folders_at_level(photos, 2)
folders_at_level(photos, 3)
```

```solution
def folders_at_level(folder, level):
    """The names of the folders exactly this many levels down."""
    if level == 0:
        return [folder["name"]]
    names = []
    for sub in folder["subfolders"]:
        names += folders_at_level(sub, level - 1)
    return names
---
Level 1 is `2025` and `2026`, and level 2 is `summer` and `trip`. Level
3 is empty: the tree stops at level 2. Read level 0, then 1, then 2,
and you have the breadth-first order from the tutorial.
```

**5.** Write `find_file(folder, name)` to return a path as a list of folder names, from the starting folder to the folder containing `name`. Leave the filename out of the list. Return `None` when the search finds no match.

```python exec
id: levels-and-paths-2
def find_file(folder, name):
    """Folder names from folder down to the one holding the file, or None."""
    # Your code here.
```

```hint
Look in the current folder’s `"files"` first. A local match gives a list with one folder name. If a recursive call finds a match further down, build the full path by putting the current folder’s name at the front.
```

```inputs
find_file(photos, "swim.jpg")
find_file(photos, "beach.jpg")
find_file(photos, "cat.jpg")
```

```solution
def find_file(folder, name):
    """Folder names from folder down to the one holding the file, or None."""
    if name in folder["files"]:
        return [folder["name"]]
    for sub in folder["subfolders"]:
        path = find_file(sub, name)
        if path is not None:
            return [folder["name"]] + path
    return None
---
For `swim.jpg`, the result is `["photos", "2025", "summer"]`. For `beach.jpg`, the search stops at `["photos"]`. Every branch returns `None` for `cat.jpg`.
```

If you add a second `swim.jpg` directly inside `2026`, predict the path before running the search again. Use the order of the subfolders to explain which copy the function finds first.

## Your world

**6.** Try a problem in your current world, or switch worlds to practise a different use of recursion.

<div class="dl-world" data-world="mazes-and-dungeons">

Write `count_rooms(room)` to count the starting room and all rooms reached through its branches. A room with an empty `"rooms"` list still contributes one to the count.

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


def count_rooms(room):
    """This room, and every room beyond it."""
    # Your code here.
```

```hint
Start at 1, for this room. Then add what each room beyond it counts.
```

```inputs
count_rooms(dungeon)
count_rooms(dungeon["rooms"][1])
count_rooms({"name": "cupboard", "rooms": []})
```

```solution
def count_rooms(room):
    """This room, and every room beyond it."""
    total = 1
    for next_room in room["rooms"]:
        total += count_rooms(next_room)
    return total
---
Seven rooms in all. The chapel's branch has two: the chapel and the
crypt. A room that leads nowhere is the base case, and counts 1.
```

</div>

<div class="dl-world" data-world="maps-and-networks">

Write `count_streams(river)` to count the streams feeding the starting river, directly or through other streams. The count begins with the rivers and streams in `"tributaries"`, one step below the starting river.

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


def count_streams(river):
    """Every stream that flows into this river, at every level."""
    # Your code here.
```

```hint
Each direct tributary contributes `1` for itself. Use a recursive call to count the tributaries further upstream.
```

```inputs
count_streams(river)
count_streams(river["tributaries"][1])
count_streams({"name": "Moss Rill", "km": 4, "tributaries": []})
```

```solution
def count_streams(river):
    """Every stream that flows into this river, at every level."""
    total = 0
    for stream in river["tributaries"]:
        total += 1 + count_streams(stream)
    return total
---
Six streams feed the Great River. Two feed Slow Water: Bog Burn, and
Moss Rill, which flows into Bog Burn. Moss Rill has none.
```

</div>

<div class="dl-world" data-world="collections">

Write `all_fossils(room)` to list fossil names in depth-first order. Begin with the fossils in the current room, then finish one branch before visiting the next. Each fossil entry contains a name and an age, and the result lists the names.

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


def all_fossils(room):
    """Every fossil's name in this room and inside it, depth-first."""
    # Your code here.
```

```hint
Start with this room's own fossil names, then add what each inner room
returns, in order.
```

```inputs
all_fossils(museum)
all_fossils(museum["rooms"][0])
len(all_fossils(museum))
```

```solution
def all_fossils(room):
    """Every fossil's name in this room and inside it, depth-first."""
    names = [name for name, age in room["fossils"]]
    for inner in room["rooms"]:
        names += all_fossils(inner)
    return names
---
Six fossils, sea hall first: the trilobite, the ammonite and the
brachiopod, then the dinosaur hall's three. The sea hall and its cabinet
hold three between them.
```

</div>

<div class="dl-world" data-world="puzzles">

Write `hanoi_count(n)` to return the number of moves in the Tower of Hanoi. The smaller stack of `n - 1` discs moves twice, once on either side of the move for the largest disc. Moving the smaller stack takes the same number of steps each time.

```python exec
id: your-world-1--puzzles
def hanoi_count(n):
    """How many moves carry n discs from one peg to another."""
    # Your code here.
```

```hint
No discs take no moves. Otherwise, think about how a single call for `n - 1` discs can supply both counts.
```

```inputs
hanoi_count(1)
hanoi_count(3)
hanoi_count(20)
```

```solution
def hanoi_count(n):
    """How many moves carry n discs from one peg to another."""
    if n == 0:
        return 0
    return 2 * hanoi_count(n - 1) + 1
---
The results are 1, 7 and 1,048,575. Each call uses the result from one call for the next smaller stack, so we can count a million moves with just 21 calls for 20 discs, including the call for zero discs. At one move a second, making the moves would take a little over twelve days.
```

</div>

## From earlier

**7.** From [Dictionaries: looking things up by
name](tutorial:looking-things-up-by-name). The expression alternates between dictionary keys such as `"subfolders"` and list indices such as `[0]`. Trace which list or dictionary each pair of brackets selects.

```python exec
id: from-earlier-1
print(photos["subfolders"][0]["subfolders"][0]["files"][0])
```

```predict
type: choice

What will the cell print?

- swim.jpg
- new_year.jpg
  - The first subfolder of `photos` is `2025`.
- summer
  - The last `[0]` is inside `"files"`.
```

<details class="dl-answer"><summary>why</summary>

It prints `swim.jpg`. `photos["subfolders"][0]` is `2025`, its
`["subfolders"][0]` is `summer`, and `summer`'s `["files"][0]` is its
first file.

</details>
