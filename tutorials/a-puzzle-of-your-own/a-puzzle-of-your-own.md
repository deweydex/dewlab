---
title: "Make it: a maze or puzzle of your own"
year: "2026-2027"
version: 2026.12.28.1
worlds:
  mazes-and-dungeons: Move a key to make a longer journey through the same dungeon.
  maps-and-networks: Keep a network connected with one extra wire.
  collections: Join two groups of words by adding a single word.
  puzzles: Can the goat stay on the far bank after its first crossing?
---

# Make it: a maze or puzzle of your own

How could we make a puzzle take more moves to solve without making
the map any bigger?

We’ll try a number puzzle together. Then you can design your own and
test a change to the rules or the map. The same
[breadth-first search](tutorial:the-shortest-way-there) can find a
shortest route through a dungeon or a shortest chain of words. The
part we get to decide is what counts as a move.

## A first step

We start at 1. Each move adds 1 or doubles the current number.
The aim is to reach 10 in as few moves as possible.

A *state* records what we need to know about the puzzle at a given
moment. Here the current number tells us everything we need. For
instance, from 3 we can go to 4 or 6, however we got to 3.

Before running the cell, you might try to beat the route through
2, 3, 4 and 5, followed by a jump to 10.

```python exec
id: a-first-step-1
def solve(start, moves, is_goal):
    """A shortest list of states from start to a goal, and how many states were found."""
    came_from = {start: None}
    to_visit = [start]
    while to_visit:
        state = to_visit.pop(0)
        if is_goal(state):
            way = [state]
            while came_from[way[-1]] is not None:
                way.append(came_from[way[-1]])
            way.reverse()
            return way, len(came_from)
        for next_state in moves(state):
            if next_state not in came_from:
                came_from[next_state] = state
                to_visit.append(next_state)
    return None, len(came_from)


def add_one_or_double(number):
    return [number + 1, number * 2]


def is_ten(number):
    return number == 10


way, found = solve(1, add_one_or_double, is_ten)
print("states found:", found)
print("the way:", way)
print("moves:", len(way) - 1)
```

```predict
type: number

How many moves does the shortest way from 1 to 10 take?
```

<details class="dl-answer"><summary>Checking the shortest route</summary>

Even doubling every time only gets us to 8 in three moves. The route
`[1, 2, 4, 5, 10]` takes four moves. The list includes our starting
number, so we subtract 1 from its length.

</details>

Why does the program also print `states found: 15`? The search
keeps a queue called `to_visit`. Each new number joins the back.
`pop(0)` takes the one at the front, so we reach every state one
move away before we take a second step.

`came_from` records each number when we first discover it, including
the start. By the time 10 reaches the front, the queue already holds
other numbers. The count includes those too. We can trace the route
back from 10 by looking up which number led to each new one.

The map of numbers goes on forever. We can pass two functions to
`solve` and build only the part we need. `add_one_or_double` lists the
next states and `is_ten` tells us when we’ve reached the goal.

## Make it yours

The first cell defines `solve`, so we’ll need to run it before trying
a world. You can adapt one of the puzzles below or invent a different
one. A useful first test is to change one detail and compare the two
runs.

<div class="dl-world" data-world="mazes-and-dungeons">

Starting at `S`, we can move one square up, down, left or right.
A dot marks open floor and `#` marks a wall. We need the key `K`
to pass through the door `D` on the way to the treasure `T`.

A square we’ve already visited might be worth another visit once we
have the key. So the state records the row, the column and whether
we have the key.

After the first run, try moving the key to the other end of the bottom
row by replacing `K.........` with `.........K`. How many extra steps
will the journey take?

```python exec
id: make-it-yours-1--mazes-and-dungeons
dungeon = ["S...#..#.T",
           ".##.#..#..",
           ".#.....D..",
           ".#.#######",
           "K........."]


def where(letter):
    """The (row, column) of a letter in the dungeon."""
    for r, row in enumerate(dungeon):
        if letter in row:
            return (r, row.index(letter))


def dungeon_moves(state):
    """Every state one step away. A state is (row, column, has_key)."""
    r, c, has_key = state
    next_states = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        rr, cc = r + dr, c + dc
        if not (0 <= rr < len(dungeon) and 0 <= cc < len(dungeon[0])):
            continue
        square = dungeon[rr][cc]
        if square == "#" or (square == "D" and not has_key):
            continue
        next_states.append((rr, cc, has_key or square == "K"))
    return next_states


treasure = where("T")


def at_treasure(state):
    return (state[0], state[1]) == treasure


start_row, start_col = where("S")
way, found = solve((start_row, start_col, False), dungeon_moves, at_treasure)
print("states found:", found)
print("steps:", len(way) - 1)
print("steps to the key:", [state[2] for state in way].index(True))

picture = [list(row) for row in dungeon]
for r, c, has_key in way:
    if picture[r][c] == ".":
        picture[r][c] = "*"
for row in picture:
    print("".join(row))
```

<details class="dl-hint"><summary>Why are there fewer stars than steps?</summary>

A star marks a patch of floor even if we cross the same patch twice.
The letters stay in place. Adding `print(way)` at the end of the cell
lets us follow the journey one step at a time.

</details>

<details class="dl-answer"><summary>Comparing the two journeys</summary>

The shortest route grows from 17 steps to 31. From the third square
on the bottom row we now need seven more steps to the right and seven
back. On the return trip the last part of the state has changed from
`False` to `True`.

Both searches find 62 states. The length of a route alone tells us
little about how many other possibilities the search explored.

</details>

Can you make the shortest route longer than 31 steps on this grid? Keep the rows the same
length and leave a route to the treasure that requires the key.
If a shorter route bypasses the key, the line that looks for the
first `True` in the route will fail.
For a second, independent lock, what else would the state need to
record? All the doors marked `D` currently accept the same key.

</div>

<div class="dl-world" data-world="maps-and-networks">

The canteen has just one connection to the rest of the college.
If the workshop computer fails, the canteen loses contact with every
other computer. Can one extra wire keep the remaining computers
connected no matter which single computer fails?

Each pair in `wires` is a connection we can use in either direction.
Following one wire is a *hop*. The first search counts hops from the
front desk to the canteen.

The loop then leaves out one computer at a time. With `never` as the
goal test, `solve` keeps going until the queue is empty. A warning
tells us how many other working computers the starting computer
can’t reach.

```python exec
id: make-it-yours-1--maps-and-networks
wires = [("front-desk", "library"), ("front-desk", "office"),
         ("library", "office"), ("library", "lab-1"), ("office", "lab-1"),
         ("lab-1", "server-room"), ("server-room", "lab-2"),
         ("server-room", "studio"), ("lab-2", "studio"),
         ("studio", "workshop"), ("lab-2", "workshop"),
         ("workshop", "canteen")]

network = {}
for a, b in wires:
    if a not in network:
        network[a] = []
    if b not in network:
        network[b] = []
    network[a].append(b)
    network[b].append(a)


def hops(computer):
    return network[computer]


def is_canteen(computer):
    return computer == "canteen"


way, found = solve("front-desk", hops, is_canteen)
print("front desk to canteen:", way)
print("hops:", len(way) - 1)


def never(computer):
    """A goal that is never reached, so the search finds everything it can."""
    return False


for broken in network:
    def hops_without(computer):
        return [other for other in network[computer] if other != broken]

    others = [computer for computer in network if computer != broken]
    way, reached = solve(others[0], hops_without, never)
    if reached < len(others):
        print("if", broken, "breaks,", others[0], "can no longer reach",
              len(others) - reached, "of the others")
```

The first run gives three warnings. Where could the other end of a
new wire from the canteen go? You can add a pair to `wires` and run
the cell again. A shorter route to the canteen might still leave
some computers cut off. Which warnings disappear?

<details class="dl-answer"><summary>One way to check a repair</summary>

Adding `("library", "canteen")` gives a two-hop route from the front
desk and no warnings. If `lab-1` or `server-room` fails, messages can
travel between the two sides through the canteen. If the workshop
computer fails, the canteen still has its link to the library.

A wire from the studio to the canteen would also solve the workshop
problem. Which failures would still separate the network?

</details>

</div>

<div class="dl-world" data-world="collections">

In the word puzzle *Doublets*, each move changes one letter and
leaves us with another word. Here the list decides which words we
can use. For example, `head` can become `heal` in one move.

How short a chain can you find from `head` to `tail`? The first and
last words differ in all four places. Can we manage in four moves?

```python exec
id: make-it-yours-1--collections
words = """head heal heat heap hear held help hell hall hail tail tall
tell teal seal sell sale sail mail meal melt belt bell ball bale bold
cold cord card ward warm word wore were tale tile till toll""".split()


def one_letter_apart(a, b):
    """True when two words of the same length differ in exactly one place."""
    differences = 0
    for i in range(len(a)):
        if a[i] != b[i]:
            differences = differences + 1
    return differences == 1


def next_words(word):
    return [other for other in words if one_letter_apart(word, other)]


def is_tail(word):
    return word == "tail"


way, found = solve("head", next_words, is_tail)
print("words found:", found)
print("the chain:", ", ".join(way))
print("steps:", len(way) - 1)
```

<details class="dl-answer"><summary>Testing the four-move idea</summary>

A four-move chain would have to put a letter into its final place on
every move. The first word after `head` would have to be `tead`,
`haad`, `heid` or `heal`. Only `heal` is available. From there we’d
need `teal`, `haal` or `heil`. Only `teal` is in the list, and neither
`taal` nor `teil` is available next.

The search finds `head, heal, hell, hall, hail, tail`. The chain
`head, heal, teal, tell, tall, tail` also takes five moves. Reversing
the word list with `words.reverse()` just after `.split()` on a new
line lets us see how the search breaks a tie.

</details>

For a different challenge, can you join `head` to `warm` by adding
one word? Keep the original chain and try this extra line at the
end of the cell.

`print(solve("head", next_words, lambda word: word == "warm"))`

The last part is a short function that tests whether we’ve reached
`warm`. With the original list, `(None, 29)` means the search ran out
of neighbours to try after finding 29 words.

<details class="dl-hint"><summary>Looking for a bridge</summary>

We can already reach `held`, and `cold` leads to `cord`, `card`,
`ward` and `warm`. Which word could sit between `held` and `cold`?

</details>

For your own chain, you can use another language or word length.
Keep every word the same length, including the start and goal.

</div>

<div class="dl-world" data-world="puzzles">

A farmer needs to take a wolf, a goat and a cabbage across a river.
The farmer can cross alone or take one passenger from the same bank.
On either bank, a wolf left with a goat will eat the goat, and a goat
left with a cabbage will eat the cabbage, unless the farmer is there.

We can start by taking the goat across. Could the goat stay on the
far bank for the rest of the journey?

Each state lists the positions of the farmer, wolf, goat and cabbage,
in that order. A 0 means the near bank and a 1 the far bank. After
the first crossing the state is `(1, 0, 1, 0)`.

```python exec
id: make-it-yours-1--puzzles
names = ["farmer", "wolf", "goat", "cabbage"]


def nobody_eaten(state):
    farmer, wolf, goat, cabbage = state
    if wolf == goat and farmer != goat:
        return False
    if goat == cabbage and farmer != goat:
        return False
    return True


def crossings(state):
    """Every state one crossing away: the farmer alone, or with one passenger."""
    next_states = []
    for i in range(len(state)):
        if state[i] != state[0]:
            continue
        new = list(state)
        new[0] = 1 - state[0]
        new[i] = 1 - state[i]
        new = tuple(new)
        if nobody_eaten(new):
            next_states.append(new)
    return next_states


def all_across(state):
    return state == (1, 1, 1, 1)


way, found = solve((0, 0, 0, 0), crossings, all_across)
print("states found:", found)
print("crossings:", len(way) - 1)
for state in way:
    near = [name for name, side in zip(names, state) if side == 0]
    far = [name for name, side in zip(names, state) if side == 1]
    print("near:", near, "far:", far)
```

The first line of bank positions shows the start. Each following
line shows the result of one crossing. Look for the journey where
the goat comes back. Who would be left together if the farmer
returned alone instead?

<details class="dl-hint"><summary>How does the farmer travel alone?</summary>

When `i` is zero, both assignments read the farmer’s original position
from `state` and write the same new position to `new[0]`. Only the
farmer changes banks.

</details>

Suppose the cabbage is now in a goat-proof box. You can put a `#`
at the start of the `if goat == cabbage` line and its `return False`
line. Before running the cell again, predict what will happen to
the number of crossings and the number of states found.

<details class="dl-answer"><summary>Comparing the two sets of rules</summary>

The shortest journey drops from seven crossings to five. We can now
leave the goat with the cabbage, so the search has more safe choices.
The number of states found rises from 10 to 12.

</details>

What would change if the boat could carry two passengers as well
as the farmer? Which pairs would `crossings` need to consider?

</div>

## How big is your puzzle?

In the river puzzle we keep track of the farmer, a wolf, a goat
and a cabbage. Each can be on either bank.
There are 2 × 2 × 2 × 2 = 16 ways to place them. The original rules
exclude six of those arrangements, including any where the goat
is alone with the cabbage.

An extra traveller doubles the number of possible arrangements to
32. In a dungeon, each key we can carry independently doubles the
number of ways to describe what we’re carrying. Ten keys give us
1,024 combinations per square. This is the *exponential* growth we
met in [Making change](tutorial:three-ways-to-make-change#how-the-work-grows).

For your puzzle, can you put an upper limit on the number of states?
Compare your estimate with the second value returned by `solve`.
In the network, you can add `print(broken, reached)` inside the loop
just after the call to `solve`. The count includes the starting state.
Checking the neighbours of a busy junction can take more work than
checking a dead end, even though each counts as one state.

## If you want more

- **An impossible goal.** On a finite map, try cutting off the goal.
  Print the result of `solve` directly in place of the call and the
  lines that use the route. When no route exists, the first value
  is `None`, so there’s no list to measure or draw.
- **A different search order.** On paper, imagine taking the newest
  number from the queue with `pop()`. We’d keep doubling forever,
  missing 10. For a finite experiment, copy just the definition of
  `solve` to the top of the dungeon or word cell, ending with
  `return None, len(came_from)`. Change `pop(0)` to `pop()` in the
  copy only. Is the new route still as short? To go back to
  breadth-first search, remove the copy and run the first cell again.
- **Working backwards.** Starting at 100, halve an even number or
  subtract 1 from an odd number until you reach 1. Can you match the
  eight moves of a shortest route? How could you test whether the
  backwards rule always gives a shortest route for positive whole
  numbers?

## Show somebody

You could offer someone your puzzle to try or keep a record of your
own experiment. A pair of runs can tell the story. What did you change,
what stayed the same and how do the rules explain the difference?
Include enough detail about a state and a legal move for someone else
to try a different idea.

## Where to read more

Carroll, L. (1879). *Doublets: A Word-Puzzle*. Macmillan. Carroll first
published the puzzle in the magazine *Vanity Fair* in March 1879, and
this short book followed later that year. He called the two words at
the ends "a Doublet", the words between them "Links", and the whole
list "a Chain".
