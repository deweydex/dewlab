---
title: "Graph search: the shortest way there"
year: "2026-2027"
version: 2026.12.27.1
covers:
  a-map-is-a-graph:
    covers: [CMPS-LO1]
  going-round-in-circles:
    covers: [CMPS-LO1]
  the-shortest-way:
    covers: [CMPS-LO1, CMPS-LO9]
  why-breadth-first:
    covers: [CMPS-LO9]
worlds:
  mazes-and-dungeons: A maze of corridors, with treasure at the far side.
  maps-and-networks: A railway between towns. The towns are made up.
  collections: The rooms of a museum, joined by doorways.
  puzzles: The water-jug puzzle, where every state of the jugs is a place on a map.
---

# Graph search: the shortest way there

Two searches use the same map to get from the station to the library.
One route uses twice as many streets as the other. The difference
comes down to a single zero in the line that picks the next place.

We’ll count one street as one step. See if you can find the shortest
route on the map before we try the two searches.

## A map is a graph

The dictionary `streets` tells us which places are one street apart.
The streets run both ways, so each place appears in its neighbour’s
list. The second dictionary, `where`, gives the positions for the
drawing.

You can trace a route on the picture or follow the names in `streets`.
Which places can you reach in one step from the station?

```python exec
id: a-map-is-a-graph-1
import matplotlib.pyplot as plt

streets = {
    "station": ["market", "bridge"],
    "market": ["station", "school", "library"],
    "bridge": ["station", "park"],
    "school": ["market", "library", "park"],
    "library": ["market", "school"],
    "park": ["bridge", "school", "harbour"],
    "harbour": ["park"],
}

where = {"station": (0, 1), "market": (1, 2), "bridge": (1, 0), "library": (2, 3),
         "school": (2, 1.5), "park": (3, 0.5), "harbour": (4, 0.5)}
for place, neighbours in streets.items():
    for neighbour in neighbours:
        (x1, y1), (x2, y2) = where[place], where[neighbour]
        plt.plot([x1, x2], [y1, y2], color="grey")
for place, (x, y) in where.items():
    plt.plot(x, y, "o", markersize=10)
    plt.annotate(place, (x, y), textcoords="offset points", xytext=(0, 10), ha="center")
plt.axis("off")
```

The places are the *nodes* of a *graph*. Each street joining two places
is an *edge*. We’ll use just the connections for our search. Moving a
dot on the drawing would change how long a street looks, but the search
would still count one step.

We’ve seen another graph in [Markov
chains](tutorial:where-chains-lead#ranking-a-small-web). The nodes were
web pages and the edges were links. There we followed links at random.
Here we want a way to know when we’ve found a shortest route.

## Going round in circles

In [the folder tree](tutorial:finding-everything-inside-a-folder), the
breadth-first walk added each folder’s children to the end of a list.
Let’s try adding each place’s neighbours in the same way. The list
works as a *queue*. `pop(0)` takes the first place waiting and `extend`
adds its neighbours at the back.

There are seven places on the map. The cell allows up to twelve visits.
Which name will repeat first?

```python exec
id: going-round-in-circles-1
order = []
to_visit = ["station"]
while to_visit and len(order) < 12:
    place = to_visit.pop(0)
    order.append(place)
    to_visit.extend(streets[place])
print(order)
```

The market puts the station back in the queue. Then the bridge adds the
station again. Even a single two-way street would keep this walk going
if we removed the limit.

We can remember every place we’ve found in a *set*. A set holds each
value once and lets us check membership quickly. Here
`visited = {start}` records the station. As soon as we discover a new neighbour,
`visited.add(neighbour)` records the name before we add it to the
queue.

For the prediction, the drawing shows the connections and the order in
each list in `streets` settles ties.

```python exec
id: going-round-in-circles-2
def visit_order(graph, start):
    """Every place, breadth-first from start, each one once."""
    order = []
    visited = {start}
    to_visit = [start]
    while to_visit:
        place = to_visit.pop(0)
        order.append(place)
        for neighbour in graph[place]:
            if neighbour not in visited:
                visited.add(neighbour)
                to_visit.append(neighbour)
    return order

print(" ".join(visit_order(streets, "station")))
```

```predict
type: choice

What will the cell print? Look at the map first.

- station market bridge school library park harbour
- station market school library park harbour bridge
  - It follows one street as far as it goes, then returns.
- station bridge park harbour market school library
  - It goes straight towards the harbour.
```

Look at the order in groups. The station comes first. The market and
bridge are one street away. The school, library and park are two
streets away. The harbour is three streets away.

The printout records the order of the search. Could you follow that
list as a walking route? Check whether the market and bridge share a
street.

## The shortest way

We can recover a route if we record where each place was first
discovered. For example, when the bridge leads us to the park, we store
`came_from["park"] = "bridge"`.

The dictionary keys tell us which places we’ve found, so the dictionary
can do the job of `visited` too. The starting place has no previous
stop, so its value is `None`.

```python exec
id: the-shortest-way-1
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


came_from = reached_from(streets, "station")
print(came_from)
```

The function explores every place reachable from the station. We can
now use the same dictionary for several destinations.

Try starting at `"harbour"` and looking up the previous place until you
reach `None`. Read the names in reverse to get the route from the
station. How many streets connect those four places?

<details class="dl-answer"><summary>Walking back, in code</summary>

```python
way = ["harbour"]
while came_from[way[-1]] is not None:
    way.append(came_from[way[-1]])
way.reverse()
print(way)
```

You can try the example at the end of the `reached_from` cell. Each
lookup uses `way[-1]`, the last place added. We collect the harbour,
park, bridge and station, then `reverse()` puts the station first. Four
places give us three streets.

</details>

## Why breadth-first?

With `pop(0)`, every place one step away gets a turn before any place
two steps away. The same holds at each distance. If there were a
shorter route to a newly discovered place, the search would already
have reached it from an earlier group.

The next cell compares the two searches. After the station, the list
holds `["market", "bridge"]`. The breadth-first search takes the first
item with `pop(0)`. The second search uses the list as a *stack*.
This depth-first approach takes the last item with `pop()` and
explores that branch first.

Which route to the library will each function print? Count the streets
in each result.

```python exec
id: why-breadth-first-1
def reached_from_depth_first(graph, start):
    came_from = {start: None}
    to_visit = [start]
    while to_visit:
        place = to_visit.pop()
        for neighbour in graph[place]:
            if neighbour not in came_from:
                came_from[neighbour] = place
                to_visit.append(neighbour)
    return came_from


for walk in [reached_from, reached_from_depth_first]:
    came_from = walk(streets, "station")
    way = ["library"]
    while came_from[way[-1]] is not None:
        way.append(came_from[way[-1]])
    print(walk.__name__, list(reversed(way)))
```

The breadth-first search goes through the market, reaching the library
in two steps. The stack takes us through the bridge, park and school in
four. By the time the market gets a turn, the search has already
recorded the school as the way into the library.

**Can you make both searches agree without changing a street?** Swap
the order of `"market"` and `"bridge"` in the station’s list. Run the
map cell and then the comparison again. Which route changed, and which
search would you trust to find a shortest route on a new map?

<details class="dl-answer"><summary>What the swap tells us</summary>

Now the stack takes the market first. Both searches find the two-step
route. The stack can find a shortest route, but the order of neighbours
can also lead it down a longer branch. Breadth-first guarantees the
fewest steps. When two routes tie, their order can still affect which
one we get.

</details>

To return to the original example, put the market first and rerun the
map cell. The comparison leaves `came_from` holding the stack search
result. Running the `reached_from` cell again restores the
breadth-first result.

## Your world

Choose a world to try `shortest_way(graph, start, target)`. The
function should return a list following a shortest route, including
both ends. If the start and target are the same, the list has one
entry. If the target is unreachable, return `None`.

You can use `reached_from` from above or build the search inside your
function. In each world, the starting point is a key in the graph.

<div class="dl-world" data-world="mazes-and-dungeons">

The maze uses `#` for walls and `.` for open squares. From `S` at the
top left, a move takes you one square up, down, left or right.
Coordinates are `(row, column)`, starting at zero.

The treasure `T` is three rows down and seven columns across. Ten moves
would cover those changes on an empty grid. Where do the walls force a
detour?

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


def shortest_way(graph, start, target):
    """A shortest list of places from start to target, or None."""
    # Your code here.
```

```hint
The graph uses pairs like `(3, 7)` as keys. Starting at the target,
look up each previous square and reverse the list. The first test
subtracts one from the length because the starting square costs no
move.
```

```inputs
len(shortest_way(maze_map, (0, 0), (3, 7))) - 1
shortest_way(maze_map, (0, 0), (3, 7))[:4]
shortest_way(maze_map, (0, 0), (0, 7))
```

```solution
def shortest_way(graph, start, target):
    """A shortest list of places from start to target, or None."""
    came_from = {start: None}
    to_visit = [start]
    while to_visit:
        place = to_visit.pop(0)
        for neighbour in graph[place]:
            if neighbour not in came_from:
                came_from[neighbour] = place
                to_visit.append(neighbour)
    if target not in came_from:
        return None
    way = [target]
    while came_from[way[-1]] is not None:
        way.append(came_from[way[-1]])
    way.reverse()
    return way
---
The first four squares are `(0, 0)`, `(1, 0)`, `(2, 0)` and `(2, 1)`.
The route goes down to row 4 and back up to row 3. Those two extra
moves bring the total to 12. For the top-right corner, the route turns
up at column 3 and takes 11 moves.
```

</div>

<div class="dl-world" data-world="maps-and-networks">

On this railway, one step takes us between two neighbouring stations.
From Northport, would you start towards Ashford or Kilbeg to reach
Harbourtown in the fewest steps? The map gives us no journey times.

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


def shortest_way(graph, start, target):
    """A shortest list of places from start to target, or None."""
    # Your code here.
```

```hint
Look for the destination among the keys of `came_from` before tracing
the route back. How should the function handle `"Atlantis"`?
```

```inputs
shortest_way(rail, "Northport", "Harbourtown")
shortest_way(rail, "Kilbeg", "Fenmoor")
shortest_way(rail, "Northport", "Atlantis")
```

```solution
def shortest_way(graph, start, target):
    """A shortest list of places from start to target, or None."""
    came_from = {start: None}
    to_visit = [start]
    while to_visit:
        place = to_visit.pop(0)
        for neighbour in graph[place]:
            if neighbour not in came_from:
                came_from[neighbour] = place
                to_visit.append(neighbour)
    if target not in came_from:
        return None
    way = [target]
    while came_from[way[-1]] is not None:
        way.append(came_from[way[-1]])
    way.reverse()
    return way
---
The route from Northport through Ashford, Carrow and Fenmoor to
Harbourtown has five stations and four links. Going via Kilbeg,
Dunmore, Glenview and Ivybridge takes five links. From Kilbeg to
Fenmoor the search goes through Dunmore and Carrow. Atlantis is missing
from the graph, so the final call returns `None`.
```

</div>

<div class="dl-world" data-world="collections">

Two routes to the dinosaur gallery pass through the hall of minerals.
One continues through the hall of fossils, the other through the map
room. Count the doorways on each route from the entrance. Would you
make the same choice if your destination were the star room?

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


def shortest_way(graph, start, target):
    """A shortest list of places from start to target, or None."""
    # Your code here.
```

```hint
A search from the entrance gives a single dictionary for both
destinations. Follow the links backwards from each destination. Check
whether the attic appears in the dictionary before looking up its
previous room.
```

```inputs
shortest_way(floor, "entrance", "dinosaur gallery")
shortest_way(floor, "entrance", "star room")
shortest_way(floor, "entrance", "attic")
```

```solution
def shortest_way(graph, start, target):
    """A shortest list of places from start to target, or None."""
    came_from = {start: None}
    to_visit = [start]
    while to_visit:
        place = to_visit.pop(0)
        for neighbour in graph[place]:
            if neighbour not in came_from:
                came_from[neighbour] = place
                to_visit.append(neighbour)
    if target not in came_from:
        return None
    way = [target]
    while came_from[way[-1]] is not None:
        way.append(came_from[way[-1]])
    way.reverse()
    return way
---
The entrance, hall of minerals, hall of fossils and dinosaur gallery
form a route through three doorways. Going via the map room and star
room takes four. For the star room itself, the route through the hall
of minerals and map room takes three. The attic is absent, so the last
result is `None`.
```

</div>

<div class="dl-world" data-world="puzzles">

Can you measure exactly 4 litres with two unmarked jugs holding 3 and 5
litres? Start with both empty. In one move you may fill a jug from the
tap, empty a jug, or pour from one into the other until the first is
empty or the second is full.

A *state* records the litres in the two jugs as `(small, big)`. The
cell builds a graph of states reachable from `(0, 0)`. The first
target, `(3, 4)`, leaves the small jug full. The last, `(0, 4)`, leaves
it empty.

**A second puzzle.** There are four possible whole-litre readings for
the small jug and six for the big one. Before checking `len(jugs)`, can
you find a pair among those 24 that no legal move can produce?

```python exec
id: your-world-1--puzzles
def moves(state):
    """Every state one move away from (small, big), for jugs of 3 and 5 litres."""
    small, big = state
    pour_in = min(small, 5 - big)     # pour the small jug into the big one
    pour_out = min(big, 3 - small)    # pour the big jug into the small one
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


def shortest_way(graph, start, target):
    """A shortest list of places from start to target, or None."""
    # Your code here.
```

```hint
Use the whole pair as a dictionary key. Each neighbour from `moves` is
one move away. For the second puzzle, look at what must be empty or
full at the end of every move.
```

```inputs
shortest_way(jugs, (0, 0), (3, 4))
len(jugs)
len(shortest_way(jugs, (0, 0), (0, 4))) - 1
```

```solution
def shortest_way(graph, start, target):
    """A shortest list of places from start to target, or None."""
    came_from = {start: None}
    to_visit = [start]
    while to_visit:
        place = to_visit.pop(0)
        for neighbour in graph[place]:
            if neighbour not in came_from:
                came_from[neighbour] = place
                to_visit.append(neighbour)
    if target not in came_from:
        return None
    way = [target]
    while came_from[way[-1]] is not None:
        way.append(came_from[way[-1]])
    way.reverse()
    return way
---
Fill the big jug and pour from it to fill the small one. Empty the
small jug, then transfer the remaining two litres into it. Fill the big
jug again. Now the small jug has room for just one more litre.
Topping it up gives the last pair in this sequence.

`(0, 0)` → `(0, 5)` → `(3, 2)` → `(0, 2)` → `(2, 0)` → `(2, 5)` → `(3,
4)`

Emptying the small jug gives `(0, 4)` in seven moves. Breadth-first
search checks that no shorter route reaches that target.

Every move ends with at least one jug empty or full. A pair like `(1,
2)` leaves both partly full. There are two such readings for the small
jug and four for the big one. Those eight missing pairs explain why the
search finds 16 states.
```

</div>

## Looking back

The same search can find a route across a maze or a sequence of pours.
In both cases the queue decides what to explore next, and the
dictionary records how to get there.

Suppose the two streets on the route from the station to the library
via the market take five minutes each. Every other street takes one
minute. Which route would you choose now? The practice page explores
the difference between fewest steps and least time.

## Where to read more

Sedgewick, R. and Wayne, K. (2011). *Algorithms* (4th ed.). Addison-Wesley.
Chapter 4.1 builds breadth-first search on a graph, with the same
`came_from` idea, which it calls `edgeTo`. It goes much further than
this page, into maps whose roads have lengths.

Reducible (2020). *Breadth First Search (BFS): Visualized and Explained.*
<https://www.youtube.com/watch?v=xlVX7dXLS64>. It walks through
breadth-first search in pictures, with examples, and then writes the
code. Watch it after the section on why breadth-first finds
the shortest way.

Reducible (2020). *Depth First Search (DFS) Explained: Algorithm,
Examples, and Code.* <https://www.youtube.com/watch?v=PMMc4VsIacU>. This
is the other walk from this page, the one that goes as deep as it can
first. It has a recursive version and a loop version, as [Recursion:
finding every file in a folder
tree](tutorial:finding-everything-inside-a-folder) does.
