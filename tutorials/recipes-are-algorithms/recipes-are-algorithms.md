---
title: "Recipes are algorithms"
year: "2026-2027"
version: 2026.12.16.1
covers:
  teaching-a-robot-to-make-tea:
    covers: [MIT-6.1, PDP-LO5]
  steps-that-repeat-and-steps-that-choose:
    covers: [PDP-LO6, PDP-LO5]
  writing-a-plan-in-pseudocode:
    covers: [PDP-LO6]
  names-that-hold-values:
    covers: [PDP-LO6]
    touches: [PDP-LO4]
  a-name-for-a-whole-recipe:
    covers: [PDP-LO5]
    touches: [PDP-LO8]
  algorithms-outside-the-kitchen:
    covers: [PDP-LO2, MIT-6.1]
---

# Recipes are algorithms

How much butter is “a little”? We left that decision to the cook
in our [pancake recipe](tutorial:four-questions). What if the cook
were a robot?

Let’s give it a different job. Our robot can measure water, switch
on a kettle and follow a list of instructions. It has no idea how
you like your tea. How much would we have to tell it to get a cup
you’d want to drink?

<aside class="dl-note" id="recipes-note-robot">

**Where "robot" comes from.** The word first appeared in a play, R.U.R.,
by the Czech writer Karel Čapek, in 1920. His brother Josef suggested
it. It comes from the Czech word "robota", which means forced work.

</aside>

We’ll work out which steps to include, which ones to repeat and
where the robot needs to make a choice. Then we’ll turn part of
the recipe into Python and see how a change from three cups to
five affects the calculations.

> **The space we’re in.** In this imaginary kitchen we decide what
> the robot already knows how to do. In Python, we’ll build on
> instructions the computer already understands, like `print`.

## Warm-up

A line of Python and a question about clocks pick up two ideas from
[Four questions for any puzzle](tutorial:four-questions).

```question
id: recipes-warm-up-1
type: multiple-choice
answer: 2

What does `print(2 * "tea ")` show?

- `2tea`
  - That would put the digit 2 beside the word. Here 2 tells us how
    many copies of the text to display.
- `tea tea `
  - Two copies of `"tea "`, space and all.
- An error, because you cannot multiply text.
  - Python uses `*` with a whole number and a string to repeat
    the string. The space inside the quotes repeats too.
```

```question
id: recipes-warm-up-2
type: multiple-choice
answer: 4

A film starts at 11 in the morning and lasts three hours. The
cinema lists the finish as 14:00. Your watch shows 2:00 when the
film ends. Which question helps explain the difference?

- What is named here?
  - Both displays refer to the end of the same film.
- What is promised?
  - Both times allow for the full three hours.
- What happens when?
  - We count forward three hours from the same starting point.
- What does this space let us do?
  - The cinema uses a 24-hour clock. Your watch cycles through 12,
    then 1, then 2. Both show two in the afternoon.
```

## Teaching a robot to make tea

Here’s a first attempt. In our robot’s instructions, “boil the
kettle” means “switch it on and wait for it to switch off”.

1. Boil the kettle.
2. Put a tea bag in a cup.
3. Pour the water in.
4. Add milk.

Which parts of this recipe rely on what we already know about
making tea? Let’s follow it from the first line.

```question
id: recipes-empty-kettle
type: multiple-choice
answer: 2

When the robot starts, the kettle is empty. What happens at step 1?

- The robot fills the kettle, then boils it.
  - Where in the list does the robot get the instruction to add
    water?
- The robot switches on the empty kettle.
  - We gave it a step for switching the kettle on. We left out
    the step for filling it.
- The robot stops and asks what to do.
  - That could be a useful rule to add. What would tell the robot
    when to ask?
```

We’ve found a missing step. There’s also a gap in “pour the water
in”. Where should the water go, and when should the robot stop
pouring?

For the second attempt, let’s assume the kettle has a one-cup
mark and the robot can measure time and the water level in the cup.

1. Fill the kettle with water up to the 1-cup line.
2. Switch the kettle on, and wait until it switches itself off.
3. Put one tea bag in the cup.
4. Pour water from the kettle into the cup until it is 1 cm from the top.
5. Wait 3 minutes.
6. Take the tea bag out of the cup, and put it in the bin.
7. Pour milk into the cup for 1 second.

We’ve answered a few questions about the *environment*{.term}.
We know what the robot can measure and what the kettle looks like.
There’s still room for disagreement. If two robots pour milk at
different speeds, will one second give us the same amount in both
cups?

An *algorithm*{.term} gives us a way to complete a task in a finite
number of steps. Three questions help us check a plan.

- **Is each step precise enough?** If the amount of milk matters,
  we could specify it in millilitres.
- **Which steps depend on others?** We could put the tea bag in
  the cup while the kettle boils. We need the hot water before we
  start the three-minute wait.
- **How will we know we’re finished?** For one cup with milk,
  the plan ends after step 7. What if we’re making several cups?

<aside class="dl-note" id="recipes-note-algorithm">

**Where "algorithm" comes from.** Muhammad ibn Musa al-Khwarizmi was a
mathematician in Baghdad in the 800s. His book on calculating with the
digits 0 to 9 was translated into Latin, and his name became
"algorismus", the word for working with those digits. Over the
centuries, it became our "algorithm".

</aside>

## Steps that repeat and steps that choose

We’re making tea for three people. Two take milk. We could write
three separate recipes, or we could use one recipe with a choice
about milk for each cup.

- **Sequence.** The order matters. We pour in the water, wait
  three minutes and then remove the tea bag.
- **Selection.** A condition decides which steps to take. For
  each cup, we add milk only if the person wants it.
- **Repetition.** We follow the recipe once for each cup.
  Repetition is also called *iteration*.

Together these describe the program’s *control flow*. That’s a
way of answering one of our four questions, “What happens when?”

```question
id: recipes-shapes
type: fill-in-the-blank

“Stir until the sugar is gone” is {repetition|selection|sequence}.

“If the milk smells sour, open a new carton” is {selection|repetition|sequence}.
```

What would make the stirring stop? Suppose the robot checks
whether any grains are still visible. A spoonful of sugar might
dissolve in the tea, but a spoonful of sand would leave it
stirring indefinitely. How could we give the robot a way to
stop even if there are grains left?

## Writing a plan in pseudocode

By *pseudocode* we mean a plan written for people, laid out
to show how a program would work. We can decide what belongs
inside a repeat or a choice before we think about how to write
it in Python.

Here’s one plan for our three cups. We’ll assume the robot
already knows how much water and milk to use. As you read, see
if you can tell whether the first cup will be served before the
others are ready.

```text
SET cups TO 3
FILL the kettle with water for cups
BOIL the kettle
REPEAT for each cup:
    PUT one tea bag in the cup
    POUR boiled water into the cup
    WAIT 3 minutes
    TAKE OUT the tea bag
    IF this friend takes milk:
        ADD milk
SERVE the cups
```

The last line, `SERVE the cups`, starts at the left. We wait
until we’ve made all three cups before serving any of them.

There are several ways to lay out pseudocode. Here the words in
capitals tell us what to do. Moving a line to the right is called
*indenting* it. The indentation shows which steps belong together.

- The indented lines under `REPEAT` describe what happens for
  each cup.
- `ADD milk` is indented one level further. That step runs only
  when the condition after `IF` is true.

What would change if a fourth person arrived? The first line
gives the *name*{.term} `cups` to the number 3. We can change
that one line and use `cups` wherever the plan needs the number.

### Your turn

A digital clock can make each digit out of seven small bars of
light, called *segments*. To show an 8 it lights all seven.
To show a 4 it needs only some of them.

How could we tell the clock which bars to light and which to
switch off? Let’s sketch a plan for one digit using `SET`,
`REPEAT` and `IF`. For now we can assume the clock knows the
pattern for each digit.

There’s space for your pseudocode in the *cell*{.term} below.
A line starting with `#` is a *comment*, a note for the reader.
With `#` at the start of each line, Python skips the whole plan,
so running this cell won’t display anything.

```python exec
id: recipes-digit-plan
# SET digit TO 4
# ...your plan here
```

<details class="dl-answer"><summary>one possible plan</summary>

```text
SET digit TO 4
REPEAT for each of the seven bars:
    IF this bar is part of the shape of digit:
        LIGHT the bar
    OTHERWISE:
        SWITCH the bar off
WAIT one minute
```

What if the display was showing 8 just before we asked for 4?
The `OTHERWISE` step switches off any bars left over from the 8.
What would happen on your display?

We’ve assumed the clock knows the pattern for each digit.
On the next page we’ll see how many patterns seven bars can make.

</details>

## Names that hold values

Back in the kitchen, we’re allowing 250 ml of water per cup.
How much water will we need for three cups? The next two cells
share the *names*{.term} we give to values, so let’s run them
in order.

```python exec
id: recipes-names-1
cups = 3
water_ml = cups * 250
print(water_ml)
```

The cell displays `750`. Here’s where that number came from.

1. `cups = 3` gives the name `cups` to the value 3. A name we
   use this way is called a *variable*.
2. `water_ml = cups * 250` works out the amount of water and
   gives that value the name `water_ml`.
3. `print(water_ml)` displays the value.

In these lines the `=` sign means *assignment*. Python works out
the value on the right, then makes the name on the left point
to that value.

Two more people arrive, bringing the total to five. In the next
cell we change `cups` and print `water_ml` again. Before running
it, would you expect to see 750 or 1250?

```python exec
id: recipes-names-2
cups = 5
print(water_ml)
```

We still get `750`. The question “What happens when?” helps
explain why. When Python worked out `cups * 250`, `cups` was 3.
We’ve since changed `cups` to 5. Which line would we need to run
again to update `water_ml`?

<img src="names-point-at-values.svg" alt="Two pictures of names pointing at values. After the first cell, the name cups points at 3, and the name water_ml points at 750. After cups = 5, cups points at 5, and no name points at 3 any more. water_ml still points at 750, because no line pointed it anywhere new.">

On paper, the formula $\text{water} = 250 \times \text{cups}$
describes a relationship. We can use it for any number of cups.
In Python, `water_ml = cups * 250` calculates one amount using
the value of `cups` at the moment that line runs.

### Your turn

A café allows 250 ml of water and 30 ml of milk per cup of tea
with milk. Let’s see whether we can change both totals by
editing a single number.

1. The cell starts with five cups. How could you give `water_ml`
   and `milk_ml` their values using `cups`?
2. We can use `print` to display both totals.
3. What do you expect each total to be for 12 cups? You can
   check by changing just the first line and running the cell again.

```python exec
id: recipes-names-your-turn
cups = 5
# work out water_ml and milk_ml here
```

```hint
The first calculation was `water_ml = cups * 250`. Which parts
of that line would change if we were working out the milk?
```

## A name for a whole recipe

What if we could give the whole recipe a name and use it
whenever we wanted?

The cell below defines a Python *function*{.term} called
`make_tea`. Its job is to print five instructions for making
one cup of tea without milk. What do you expect to see when
you run this cell?

```python exec
id: recipes-card-1
def make_tea():
    print("Fill the kettle to the 1-cup line.")
    print("Boil the kettle.")
    print("Put one tea bag in the cup.")
    print("Pour the boiled water into the cup.")
    print("Wait 3 minutes, then take out the tea bag.")
```

There’s no output yet. The word `def` is short for “define”.
We’ve written a recipe card and given it a name. The indented
lines under `def` are the steps on the card.

To run those steps we *call* the function by writing its name
with brackets, `make_tea()`. How many lines will the next cell
display?

```python exec
id: recipes-card-2
make_tea()
print("One cup done. Now the second.")
make_tea()
```

We get eleven lines. The first call prints five instructions,
then we see the message about the second cup. The next call
prints the same five instructions again.

Now let’s make a pot of tea. We’d like the instructions to
change depending on how many people we’re serving. In
`def make_tea_for(cups):`, the name `cups` is a *parameter*.
It takes the value we supply each time we call the function.

This recipe allows four minutes for a pot. What quantities
of water and tea bags would you expect for each of the two
calls below?

```python exec
id: recipes-card-3
def make_tea_for(cups):
    print("Fill the kettle with", cups * 250, "ml of water.")
    print("Put", cups, "tea bags in the pot.")
    print("Wait 4 minutes, then pour.")

make_tea_for(2)
make_tea_for(6)
```

For `make_tea_for(2)` the first two lines give 500 ml and two
tea bags. For `make_tea_for(6)` they give 1,500 ml and six tea
bags. The calculation runs again on each call.

The commas in `print` let us put text and numbers together on
one line. Python leaves a space between the values.

### Your turn

Suppose a robot pen can move a given distance and turn through
a given angle. What instructions would let it draw a square and
finish where it started?

The cell below starts a function called `draw_square()`. Let’s
give it at least three indented `print` lines, one for each
instruction, then call it twice. The output will be a list of
instructions you can test with a pen and paper.

What if we wanted squares of different sizes? You could try a
second function, `draw_square_of(size_cm)`, that uses the value
of `size_cm` in its instructions.

```python exec
id: recipes-card-your-turn
def draw_square():
    print("Put the pen down.")
    # more steps here
```

```hint
The `print` lines inside the function line up with the first
one. The two calls to `draw_square()` start at the left edge.
Which way will the pen be facing after the first call?
```

## Algorithms outside the kitchen

Where else can we spot a *sequence*{.term}, a choice or a
repeat? Here are three examples we could turn into plans.

- A washing machine fills, washes, drains and rinses. The
  settings decide how often it repeats the rinse.
- A music app on shuffle could pick a track from those it
  hasn’t played yet and repeat until none are left.
- A satnav could compare the estimated travel times for
  three routes to the same destination.

The satnav gives us a way to put all three ideas together.

```question
id: recipes-satnav
type: multiple-choice
answer: 3

Suppose the satnav works out the time for each of the three
routes and chooses the quickest. Which steps involve repetition
or selection?

- Sequence only.
  - The order matters. Which part happens three times?
- Selection only.
  - The satnav chooses one route. How does it get the three
    travel times to compare?
- Repetition (for every route) and selection (picking the fastest).
  - Estimating a time for each route is repetition. Choosing
    the shortest time is selection.
```

If you would like another view of the same ideas, the page
[Algorithms, pseudocode and your first Python](tutorial:first-steps)
covers them in a different way.

<details class="dl-why"><summary>Why this way?</summary>

We could wait until we’ve written longer programs to introduce
functions. Then we’d already have plenty of code we might want
to use again.

I’ve chosen to introduce them here because the recipe gives
us a way to ask “What is promised?” The function `make_tea`
promises to print five instructions each time we call it.
With `make_tea_for` we can already see how one set of steps
can produce different results for different inputs.

</details>

## Four questions, looking back

| The question | On this page |
|---|---|
| What is named here? | `cups` and `water_ml` in Python, `cups` in pseudocode, and a whole recipe called `make_tea` |
| What is promised? | `make_tea()` prints five instructions. `make_tea_for(cups)` adjusts the quantities to suit the number of cups. |
| What happens when? | Python calculates `water_ml` when the assignment runs. The steps in a function run when we call it. |
| What does this space let us do? | A robot can follow the instructions it knows. Python lets us define new functions and call them by name. |

## What we have now

| Term | What it means |
|---|---|
| sequence, selection, repetition | doing things in order, choosing between paths and repeating steps |
| iteration | repetition, or one pass through a set of repeated steps |
| pseudocode | a plan in everyday language laid out to show how a program works |
| comment | a note for readers, starting with `#` in Python |
| variable | a name that points to a value |
| assignment | using `=` to give a value to a name |
| `def` | the keyword that defines a function |
| calling a function | asking Python to run a function, as in `make_tea()` |
| parameter | a name for an input to a function |

Which part of your plan for the robot pen depended on something
you assumed it could do? What would have to change if the pen
could only turn to the left?

## Where to read more

CrashCourse (2017). *Intro to Algorithms: Crash Course Computer Science
#13.* <https://www.youtube.com/watch?v=rL8X2mlNHPM>. What makes a set of
steps an algorithm, with sorting and finding a route as examples. About
eleven minutes.
