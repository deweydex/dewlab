---
title: "Graph search: the shortest way there — Practice"
practice_for: the-shortest-way-there
year: "2026-2027"
version: 2026.12.27.1
worlds:
  mazes-and-dungeons: A maze of corridors, with treasure at the far side.
  maps-and-networks: A railway between towns. The towns are made up.
  collections: The rooms of a museum, joined by doorways.
  puzzles: The water-jug puzzle, where every state of the jugs is a place on a map.
---

# Graph search: the shortest way there — Practice

Which squares in a maze are within six steps of the start? Which jug
states take a seventh move? Choose a world in problem 5 to try a search
with a limit, or start with the town map to build a function you can
use there.

## Tools

Run this cell to load the map and `reached_from`. Each entry records
which place led us to the next one. For example, the entry for
the harbour points back to the park.

```python exec
id: tools-1
streets = {
    "station": ["market", "bridge"],
    "market": ["station", "school", "library"],
    "bridge": ["station", "park"],
    "school": ["market", "library", "park"],
    "library": ["market", "school"],
    "park": ["bridge", "school", "harbour"],
    "harbour": ["park"],
}


def reached_from(graph, start):
    """For every place, the place the breadth-first walk reached it from."""
    came_from = {start: None}
    to_visit = [start]
    while to_visit:
        place = to_visit.pop(0)
        for neighbour in graph[place]:
            if neighbour not in came_from:
                came_from[neighbour] = place
                to_visit.append(neighbour)
    return came_from


print(reached_from(streets, "station"))
```

## How far away

**1.** This time we want to know how far away each place is. Try
writing `distances(graph, start)` to return a dictionary with each
reachable place as a key and the fewest steps from `start` as its
value. Include the starting place at distance zero.

```python exec
id: how-far-away-1
def distances(graph, start):
    """The fewest steps from start to every place it can reach."""
    # Your code here.
```

```hint
In `reached_from`, find the line that records the previous place. If
the current place is two steps from the start, what number belongs
beside a new neighbour?
```

```inputs
distances(streets, "station")
distances(streets, "harbour")["library"]
distances({"alone": []}, "alone")
```

```solution
def distances(graph, start):
    """The fewest steps from start to every place it can reach."""
    steps = {start: 0}
    to_visit = [start]
    while to_visit:
        place = to_visit.pop(0)
        for neighbour in graph[place]:
            if neighbour not in steps:
                steps[neighbour] = steps[place] + 1
                to_visit.append(neighbour)
    return steps
---
From the station the market and bridge are one step away. The school,
library and park are two steps away, and the harbour is three. Starting
at the harbour, we can reach the library in three steps via the park
and school. Even the isolated place gives an entry, `{"alone": 0}`.
```

**2.** A link on a web page can go one way. In this example, page `a`
links to `b`, and `b` links to `c`. The cell counts how many pages we
can reach from each end, including the page we start on.

```python exec
id: how-far-away-2
one_way = {"a": ["b"], "b": ["c"], "c": []}
print(len(reached_from(one_way, "a")), len(reached_from(one_way, "c")))
```

```predict
type: number

The first number is 3: from `a`, every page can be reached. What will
the second number be?
```

<details class="dl-answer"><summary>why</summary>

The output is `3 1`. Page `c` has no outgoing links, so the search from
`c` finds only its starting page. A graph with a direction for each
edge is called a *directed graph*.

What single link could you add so every page can reach every other
page? You could test your choice by starting the search at each of the
three pages.

</details>

## Groups of places

**3.** Now every ferry route works both ways. Two islands belong to the
same group if you can travel between them, changing ferries as often as
you like. An island with no ferry forms a group of one.

How many groups can you spot in `islands`? Try writing
`count_groups(graph)` for maps with two-way connections. As a further
test, choose one new ferry route that would reduce the number of groups
and another that would leave the count unchanged.

```python exec
id: groups-of-places-1
islands = {
    "Big Isle": ["Middle Isle"],
    "Middle Isle": ["Big Isle", "Little Isle"],
    "Little Isle": ["Middle Isle"],
    "Far Rock": [],
    "North Isle": ["North Holm"],
    "North Holm": ["North Isle"],
}


def count_groups(graph):
    """How many separate groups of places the graph falls into."""
    # Your code here.
```

```hint
Start a search from any island you haven’t counted yet. The keys
returned by `reached_from` give you a whole group in one go. How could
a set help you avoid counting the same group twice?
```

```inputs
count_groups(streets)
count_groups(islands)
count_groups({"a": ["b"], "b": ["a"], "c": []})
```

```solution
def count_groups(graph):
    """How many separate groups of places the graph falls into."""
    seen = set()
    groups = 0
    for place in graph:
        if place not in seen:
            groups += 1
            seen.update(reached_from(graph, place))
    return groups
---
The town forms one group. The islands form three. Big Isle, Middle Isle
and Little Isle are connected. Far Rock stands alone, and North Isle
and North Holm make the third group. The last test has two groups.

`seen.update` adds all the keys from the dictionary. This works here
because every crossing has a return route. On the one-way web above,
the pages found together could depend on where we started.
```

**4.** The walk from the station to the market takes five minutes.
So does the walk from the market to the library. Every other street
takes one minute. Which route to the library can we trace back from
`reached_from(streets, "station")`? Can you beat its time?

<details class="dl-answer"><summary>Compare the two routes</summary>

The search picks the market route. Two streets take ten minutes. Going
via the bridge, park and school takes four streets and just four
minutes.

Breadth-first search counts every street as one step. To minimise time,
we could keep the best total time found so far for each place. A later
route might improve that time, so we need to allow updates. *Dijkstra’s
algorithm* starts with zero minutes at the station. At each step we
choose the lowest time we’ve recorded among places still waiting. We
can now treat that time as final and check whether travelling through
that place improves the time to any neighbour. This works when all
travel times are non-negative.

</details>

## Your world

**5.** How far can you get on a limited number of moves? Try writing
`places_within(graph, start, steps)`. Return a sorted list of all
places you can reach in **at most** that many moves. Include the start,
even when the limit is zero.

You can reuse `distances` from problem 1 or build the search here.
Choose a world for the test cases.

<div class="dl-world" data-world="mazes-and-dungeons">

From `S` at `(0, 0)`, a step goes up, down, left or right to an open
square. A `#` blocks the way. If you double the allowance from three
steps to six, do you double the number of squares you can reach?

```python exec
id: your-world-1--mazes-and-dungeons
maze = ["S.#.....",
        ".##.###.",
        "....#...",
        ".##..##T",
        "...#...."]


def maze_graph(rows):
    """Every open square, as (row, column), with the open squares next to it."""
    graph = {}
    for r, row in enumerate(rows):
        for c, square in enumerate(row):
            if square == "#":
                continue
            graph[(r, c)] = []
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                rr, cc = r + dr, c + dc
                if 0 <= rr < len(rows) and 0 <= cc < len(row) and rows[rr][cc] != "#":
                    graph[(r, c)].append((rr, cc))
    return graph


maze_map = maze_graph(maze)


def places_within(graph, start, steps):
    """Every place at most `steps` away from start, sorted."""
    # Your code here.
```

```hint
Each square has a `(row, column)` pair. Keep the pairs whose distances
are at or below the limit. The first two tests count how many pairs
your list contains.
```

```inputs
len(places_within(maze_map, (0, 0), 3))
len(places_within(maze_map, (0, 0), 6))
len(maze_map)
```

```solution
def places_within(graph, start, steps):
    """Every place at most `steps` away from start, sorted."""
    far = {start: 0}
    to_visit = [start]
    while to_visit:
        place = to_visit.pop(0)
        for neighbour in graph[place]:
            if neighbour not in far:
                far[neighbour] = far[place] + 1
                to_visit.append(neighbour)
    return sorted(place for place, how_far in far.items() if how_far <= steps)
---
Six squares are within three steps and 13 are within six. That’s one
more than double. The maze has 28 open squares in all. More than half
are still out of reach after six steps.
```

</div>

<div class="dl-world" data-world="maps-and-networks">

One step takes you to the next station. From Northport, which towns are
exactly two links away? Compare your answer with the list of towns
within two links.

```python exec
id: your-world-1--maps-and-networks
rail = {
    "Northport": ["Ashford", "Kilbeg"],
    "Ashford": ["Northport", "Carrow"],
    "Kilbeg": ["Northport", "Dunmore"],
    "Carrow": ["Ashford", "Dunmore", "Fenmoor"],
    "Dunmore": ["Kilbeg", "Carrow", "Glenview"],
    "Fenmoor": ["Carrow", "Harbourtown"],
    "Glenview": ["Dunmore", "Ivybridge"],
    "Ivybridge": ["Glenview", "Harbourtown"],
    "Harbourtown": ["Fenmoor", "Ivybridge"],
}


def places_within(graph, start, steps):
    """Every place at most `steps` away from start, sorted."""
    # Your code here.
```

```hint
A town at distance 1 also belongs in the list for a limit of 2. Try the
zero-step case at Harbourtown to check what happens to the starting
town.
```

```inputs
places_within(rail, "Carrow", 1)
places_within(rail, "Northport", 2)
places_within(rail, "Harbourtown", 0)
```

```solution
def places_within(graph, start, steps):
    """Every place at most `steps` away from start, sorted."""
    far = {start: 0}
    to_visit = [start]
    while to_visit:
        place = to_visit.pop(0)
        for neighbour in graph[place]:
            if neighbour not in far:
                far[neighbour] = far[place] + 1
                to_visit.append(neighbour)
    return sorted(place for place, how_far in far.items() if how_far <= steps)
---
The first list contains Ashford, Carrow, Dunmore and Fenmoor. Only
Carrow and Dunmore are exactly two links from Northport. The second
list has five entries because Ashford, Kilbeg and Northport itself also
qualify. The last list is `["Harbourtown"]`.
```

</div>

<div class="dl-world" data-world="collections">

Each doorway counts as one step. From the entrance, can you reach more
rooms in two steps than you can reach from the map room in one? Count
each room once, even if several routes lead there.

```python exec
id: your-world-1--collections
floor = {
    "entrance": ["shop", "hall of minerals"],
    "shop": ["entrance", "café"],
    "hall of minerals": ["entrance", "hall of fossils", "map room"],
    "café": ["shop", "map room"],
    "map room": ["café", "hall of minerals", "star room"],
    "hall of fossils": ["hall of minerals", "dinosaur gallery"],
    "star room": ["map room", "dinosaur gallery"],
    "dinosaur gallery": ["hall of fossils", "star room"],
}


def places_within(graph, start, steps):
    """Every place at most `steps` away from start, sorted."""
    # Your code here.
```

```hint
For the map room, start with the room itself and check the names in its
list. For the entrance, include the next group of rooms too. Sort the
names after checking their distances.
```

```inputs
places_within(floor, "map room", 1)
len(places_within(floor, "entrance", 2))
places_within(floor, "shop", 0)
```

```solution
def places_within(graph, start, steps):
    """Every place at most `steps` away from start, sorted."""
    far = {start: 0}
    to_visit = [start]
    while to_visit:
        place = to_visit.pop(0)
        for neighbour in graph[place]:
            if neighbour not in far:
                far[neighbour] = far[place] + 1
                to_visit.append(neighbour)
    return sorted(place for place, how_far in far.items() if how_far <= steps)
---
The map room, café, hall of minerals and star room give four rooms
within one step. From the entrance you can reach six rooms within two
steps, leaving only the star room and dinosaur gallery out of reach.
With zero steps at the shop, the result is `["shop"]`.
```

</div>

<div class="dl-world" data-world="puzzles">

The pair `(small, big)` records litres in a 3-litre jug and a 5-litre
jug. One move fills or empties a jug, or pours from one into the other
until the first is empty or the second is full.

Starting from `(0, 0)`, which states are still missing after six moves?
You can compare the keys in `jugs` with the list your function returns.

```python exec
id: your-world-1--puzzles
def moves(state):
    """Every state one move away from (small, big), for jugs of 3 and 5 litres."""
    small, big = state
    pour_in = min(small, 5 - big)
    pour_out = min(big, 3 - small)
    after = {(3, big), (small, 5), (0, big), (small, 0),
             (small - pour_in, big + pour_in), (small + pour_out, big - pour_out)}
    after.discard(state)
    return sorted(after)


jugs = {}
to_build = [(0, 0)]
while to_build:
    state = to_build.pop()
    if state not in jugs:
        jugs[state] = moves(state)
        to_build.extend(jugs[state])


def places_within(graph, start, steps):
    """Every place at most `steps` away from start, sorted."""
    # Your code here.
```

```hint
The first test includes the empty pair and both ways to fill one jug.
Each pair is a single key. Sort the pairs you keep by calling `sorted`
on them.
```

```inputs
places_within(jugs, (0, 0), 1)
len(places_within(jugs, (0, 0), 2))
len(places_within(jugs, (0, 0), 6))
```

```solution
def places_within(graph, start, steps):
    """Every place at most `steps` away from start, sorted."""
    far = {start: 0}
    to_visit = [start]
    while to_visit:
        place = to_visit.pop(0)
        for neighbour in graph[place]:
            if neighbour not in far:
                far[neighbour] = far[place] + 1
                to_visit.append(neighbour)
    return sorted(place for place, how_far in far.items() if how_far <= steps)
---
The first list is `[(0, 0), (0, 5), (3, 0)]`. Six states are reachable
within two moves and 14 within six. The last two states, `(0, 4)` and
`(3, 1)`, each take seven moves. You can empty the small jug from
`(3, 4)` or fill it from `(0, 1)`. Both starting pairs here take six
moves to reach.
```

</div>

## From earlier

**6.** Back in [the folder
search](tutorial:finding-everything-inside-a-folder), the two versions
of `pop` chose different folders. Here both operations act on the same
list. Which item survives?

```python exec
id: from-earlier-1
line = ["a", "b", "c"]
line.pop(0)
line.pop()
print(" ".join(line))
```

```predict
type: choice

What will the cell print?

- b
- a
  - `pop(0)` takes the first item away.
- c
  - `pop()` takes the last item away.
```

<details class="dl-answer"><summary>why</summary>

The cell prints `b`. First `pop(0)` removes `a`, leaving `["b", "c"]`.
Then `pop()` removes `c`. With `append` adding at the back, taking from
the front gives a queue (first in, first out). Taking from the back
gives a stack (last in, first out).

</details>
