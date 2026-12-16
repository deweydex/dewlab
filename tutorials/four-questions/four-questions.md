---
title: "Four questions for any puzzle"
year: "2026-2027"
version: 2026.12.16.1
covers:
  a-game-of-snakes-and-ladders:
    covers: [PDP-LO5]
  the-same-move-in-a-different-space:
    touches: [MIT-1.1]
  a-recipe:
    covers: [MIT-6.1, PDP-LO5]
  your-first-cell:
    touches: [PDP-LO4]
  the-same-move-in-python:
    touches: [PDP-LO4]
---

# Four questions for any puzzle

You're on square 97 in Snakes and Ladders. You need to reach 100 to
win. You roll a six. Have you won?

At my table, that would be enough. At another table, you might
still be on 97. What would we have to agree on before we play?

We'll start with four questions about the game, try them out on a
pancake recipe, then see what they can tell us about a line of Python.

> **The space we're in.** You can try the Python on this page in your
> browser. If you've never written code before, we'll run the first
> line together.

## A game of Snakes and Ladders

Our board has 100 squares, numbered from 1 to 100. Each player starts
with a piece just off the board. On your turn, roll a die and move that
many squares forward. Land at the foot of a ladder and you climb it.
Land on the head of a snake and you slide down to its tail. The aim is
to be the first to reach the finish. We still have to decide what
counts as finishing.

**Which piece is mine?** We could call them "the red piece" and "the
blue piece". Each square has a name too. When you say "I'm on 38",
everyone at the table knows where to look.

**What can I do on my turn?** Think of a ladder as a promise. If its
foot is on square 4 and its top is on square 14, landing on 4 takes
you to 14. We can say where you'll finish as soon as we know where
you've landed.

**Who goes first, and what happens next?** We choose a starting player
and take turns around the table. There's an order within each turn
too. First roll, then move, then check for a snake or a ladder. If
you checked before you moved, you'd be looking at the wrong square.

**What are the rules here?** We've agreed to use one die, with numbers
from 1 to 6. We've also said where the board ends. Is that enough to
settle our opening question?

```question
id: four-q-square-97
type: multiple-choice
answer: 4

You are on square 97 and you roll a 6. There is no square 103. What
happens?

- You move to square 103.
  - Some players count a roll that takes you past 100 as a win.
    There’s no need for a square marked 103.
- You stay on square 97.
  - That would happen if you had to roll the exact number to finish.
- You move to 100, then back 3 squares, to 97.
  - With the bounce-back rule, the three steps left over take you
    back down the board.
- It depends on the rules your family plays by.
  - The board tells us where the squares end. We need a rule for a
    roll that takes us past the last square.
```

Suppose you look away for a moment. When you look back, the piece
is still on 97. Did the player need an exact throw, or did the
piece bounce back?

What if the roll had been **four**? Would you be able to tell
which rule we were playing by then?

<aside class="dl-note" id="four-q-note-snakes">

**An old game.** Earlier versions of Snakes and Ladders were played in
India. In some, the ladders stood for good deeds and the snakes for
bad ones.

</aside>

## Four questions

Here are the same questions in a form we can take away from the board.

| The question | The idea | In the game |
|---|---|---|
| What is named here? | naming | the red piece, square 38 |
| What is promised? | functions | the ladder takes you from 4 to 14 |
| What happens when? | sequence | roll, then move, then check |
| What does this space let us do? | environment | one die, 100 squares, our rule for finishing |

A *name* lets us point to something. A *sequence* tells us the order
in which things happen. The *environment* is the space we're working
in, including what's available and which moves we can make.

What about that promise? In maths, a *function* gives one result for
each input it accepts. Think of a rule that tells you where you'll end
up after checking for a snake or a ladder. On our board, put in 4 and
you get 14. What would the rule give you for a square with neither a
snake nor a ladder?

## The same move in a different space

A train leaves at 10 o'clock in the morning. The journey takes four
hours. What time does it arrive?

```question
id: four-q-clock
type: fill-in-the-blank

It is 10 o'clock. After 4 more hours, a clock with 12 hours on its face shows {2} o'clock.
```

On a number line, four steps from 10 take us to 14. On a clock face,
we pass 11 and 12, then come round to 1 and 2. A railway timetable
might give the arrival time as 14:00. That's two in the afternoon.

<img src="ten-plus-four.svg" alt="Two pictures of the same move. On the left, a number line from 0 to 16, with four hops from 10 that land on 14: 10 + 4 = 14. On the right, a clock face, with four hops from 10, through 11, 12 and 1, that land on 2: on the clock, 10 + 4 gives 2.">

<aside class="dl-note" id="four-q-note-clock">

**Clock arithmetic.** This way of counting in cycles is an example of
*modular arithmetic*. Python's `%` sign gives the remainder after
division. Divide 14 by 12 and the remainder is 2. What would you do
with a remainder of 0 on a clock face?

</aside>

"What space are we in?" can make a difference even when we're
subtracting. Start at 3 and count back five steps. If your number
line stops at 0, you run out of room. Extend it to include negative
numbers and you land on −2.

What would that mean in a lift?

```question
id: four-q-lift
type: multiple-choice
answer: 2

You are on floor 3 of a building and you go down 5 floors. In which
building is that possible?

- A building whose lowest floor is the ground floor, floor 0.
  - With floor 0 at the bottom, 3 − 5 floors is below the lowest floor.
- A building with two floors of car park under the ground, floors −1 and −2.
  - Floors −1 and −2 give the building room to go 5 floors down from 3.
- Neither: 3 − 5 has no answer.
  - We can work out that 3 − 5 is −2. Does the lift have a button for
    that floor?
```

## A recipe

Here's a recipe for about eight small pancakes. As you read, see if
you can spot a step you could start while you're doing something else.

1. Put 150 g of flour in a bowl.
2. Add 1 egg and 250 ml of milk.
3. Whisk until smooth. This mixture is now called the batter.
4. Heat a frying pan on the hob.
5. Melt a little butter in the pan, and pour in a small ladle of batter.
6. Cook until bubbles appear, then turn the pancake and cook the other side.
7. Repeat steps 5 and 6 until the batter is gone.

**What is named here?** Once we’ve mixed the flour, egg and milk,
one word lets us refer to the whole mixture. From step 3 onwards
we can call it "batter".

**What is promised?** Whisking takes us from a lumpy mixture to a
smooth batter. The whole recipe makes a bigger promise. Ingredients
go in and pancakes come out.

**What happens when?** You need the batter before you can pour it.
Step 7 sends you back to step 5 until you've used it all.

**What does this space let us do?** The recipe assumes you have a
hob, a pan and a ladle. It also leaves some decisions to you. How
much butter is "a little"?

```question
id: four-q-swap-steps
type: multiple-choice
answer: 1

Which step could move to the very start of the recipe, and still give
the same pancakes?

- Step 4, heat the pan.
  - Heating the pan does not touch the batter, so it can happen first.
- Step 3, whisk until smooth.
  - Whisking needs the ingredients already in the bowl.
- Step 5, pour in the batter.
  - Pouring needs a hot pan and a smooth batter.
```

An *algorithm* tells us how to complete a task in a finite number
of steps. Each step needs to be precise enough to follow. Our recipe
comes close. If you were writing it for a machine, how would
you tell it how much butter to use, or when to stop whisking?

We'll come back to that question in
[Recipes are algorithms](tutorial:recipes-are-algorithms).

## Your first cell

A Full HD screen has 1,080 rows of tiny dots called *pixels*. There
are 1,920 pixels in each row. Is that more or less than two million
pixels altogether?

The box below is a *cell*. It holds a line of Python we can run and
change. Here `*` means multiply, and `print` shows the result below
the cell.

Press **Run** to check your estimate. With the cursor in the cell,
you can also press Ctrl+Enter or, on a Mac, Command+Enter. Python
may take a few seconds to load in your browser the first time.

```python exec
id: four-q-first-cell
print(1920 * 1080)
```

The result is `2073600`, just over two million. Let's see how much
we can find in that one line.

**What is named here?** `print` is the name of a function built into
Python.

**What is promised?** A Python function does a particular job when
you call it. We call `print` by putting brackets after its name. Its
job here is to display the value we give it.

**What happens when?** We read `print` first, but Python has to work
out `1920 * 1080` before it can show the answer.

**What does this space let us do?** On paper you might write
1,920 × 1,080. In this cell we write `1920 * 1080`. We can change
either number and ask Python to do the calculation again.

### Your turn

Suppose a phone screen has 1,080 pixels across and 2,400 down. Which
screen has more pixels? See if you can decide without doing the full
calculation. What do the two screens have in common?

You can check by changing the numbers in the cell and pressing
**Run** again.

To remove the result and keep your code, press **Reset** (↺).
To put the original code back, press **Clear** (↻). The page asks
you to confirm before removing your edits and the result.

## The same move in Python

We saw how four steps from 10 can take us to 14 or to 2, depending
on where we're counting. What happens if we keep the `*` in our
Python code and change what we give it?

In the second line, the quote marks tell Python that `"#"` is text.
We call a piece of text a *string*. What do you think Python will
do with it?

```python exec
id: four-q-same-move
print(4 * 7)
print(4 * "#")
```

The first line shows `28`. The second shows `####`. With two numbers,
`*` multiplies. With a whole number and a string, it repeats the text.

Try changing `"#"` to `"7"`. Now the only difference between the two
lines is a pair of quote marks. What difference does that make to
the result?

### Your turn

Run the cell below, then try it again with `"ha"` in place of `"ha "`.
Where did the spaces in the first result come from?

You could try a word of your own, or see what `print(20 * "-")` draws.

```python exec
id: four-q-your-turn
print(3 * "ha ")
```

<details class="dl-why"><summary>Why this way?</summary>

We could have started with `print(4 * 7)` and had Python running
straight away. I chose the game because I like what happens
on square 97. We can agree on the arithmetic and still disagree
about who's won. That gives us a reason to ask about the rules
before we meet any code.

</details>

## Four questions, looking back

| The question | Snakes and Ladders | Pancakes | `print(1920 * 1080)` |
|---|---|---|---|
| What is named here? | pieces and squares | ingredients and "the batter" | `print` |
| What is promised? | the ladder takes you from 4 to 14 | whisking gives smooth batter | `print` displays the result |
| What happens when? | roll, move, check | repeat steps 5 and 6 until the batter is gone | multiply first, then display |
| What does this space let us do? | our rules decide how to finish | the pan can heat while we mix the batter | we can change a number and run the cell again |

## What we have now

| Term | What it means |
|---|---|
| name | a way to refer to something, such as a square or a function |
| function | In maths, a rule giving one result for each allowed input. In Python, code you can call to do a job. |
| sequence | the order things happen in |
| environment | the space we're working in and the moves it allows |
| algorithm | instructions for completing a task in a finite number of precise steps |
| cell | a box of code on the page that you can edit and run |
| `print()` | a Python function that displays the values you give it |
| `*` | multiplies two numbers or repeats a string a whole number of times |
| string | a piece of text, written here in quote marks |

## Where to read more

Up and Atom (2018). *Can You Guess Who's Lying? 3 Logic Riddles to Train
Your Problem Solving Skills.*
<https://www.youtube.com/watch?v=xjSjxVAbhJ8>. Three puzzles about people
who always tell the truth and people who always lie. Try the four
questions from this page on each one before Jade Tan-Holmes gives her
answer. About twelve minutes.
