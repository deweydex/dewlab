---
title: "Four questions for any puzzle — Practice"
practice_for: four-questions
year: "2026-2027"
version: 2026.09.25.1
---

# Four questions for any puzzle — Practice

Will Python multiply two numbers or repeat a piece of text? The
first *cell*{.term} gives you three chances to tell the difference.

You can start anywhere. Each problem has an **answer** you can
open to compare your reasoning with ours.

## Warm-up

**1. Predict.** What will each line show? Compare your three predictions
with the results when you run the cell.

```python exec
id: four-q-practice-predict-1
print(12 * 3)
print(2 * "la ")
print(3 * "2")
```

<details class="dl-answer"><summary>answer</summary>

```text
36
la la
222
```

The first line multiplies two numbers. The second repeats the *string*{.term}
`"la "` twice. Each copy includes a space at the end, even though
the last space is hard to see.

The quote marks around `"2"` tell Python to treat the digit as text.
Repeating it three times gives `222`. What would change if you took
the quote marks out?

</details>

**2. Explain.** Which *names*{.term} might you hear during a game
of football? What does each one refer to? Three examples would give
us something to compare.

<details class="dl-answer"><summary>answer</summary>

Take "the ball", "the centre circle" and "the score". The first
names an object, the second marks out part of the pitch and the
third tells us how many goals each team has scored.

A shirt number can be a name too. If both teams have a number 7,
what else would you need to know to pick out one player?

</details>

**3. Explain.** How would you describe noughts and crosses
(tic-tac-toe) using our four questions? A line for each is enough.

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Picture a grid with three rows of three squares. One player uses
   X and the other uses O. The aim is to get three marks in a line
   across, down or diagonally.
2. How could you name one particular square?
3. What changes on the grid after a move?
4. Who goes first, and what do you check after each turn?
5. Which squares can you play in?

Which rules would you mention to someone playing for the first time?

</details>

<details class="dl-answer"><summary>answer</summary>

- **What is named here?** The two players are "X" and "O". Squares can
  be named too, for example "top left" or "the middle".
- **What is promised?** A move takes an empty square and puts your mark
  in it. The grid after your move has one more mark than before.
- **What happens when?** X usually goes first, then the players take
  turns. After every move, someone checks for three in a row.
- **What does this space let us do?** There are nine squares. You may
  only mark an empty one, and you may not rub a mark out. The game ends
  after at most nine moves.

</details>

<aside class="dl-note" id="four-q-practice-note-oxo">

**Noughts and crosses on a screen.** In 1952, Sandy Douglas wrote a
noughts and crosses program called OXO for EDSAC, a computer at the
University of Cambridge. The player chose a square with a telephone
dial. How would you number the nine squares?

</aside>

**4. Make.** Suppose each photo on your phone takes up about 3 MB
(megabytes). Write one line of Python to show how much space four
photos take up, in MB.

```python exec
id: four-q-practice-make-1
# Your line here
```

<details class="dl-answer"><summary>answer</summary>

```python
print(4 * 3)
```

It shows `12`, so four photos take about 12 MB. `print(3 * 4)` works
too. Multiplying in either order gives the same answer.

</details>

## Core

**5. Fix.** How much space do three videos take up if each one is
250 MB? I've written the calculation much as I might on paper.
Run it to see where Python stops. What would you change?

```python exec
id: four-q-practice-fix-1
print(3 x 250)
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Look for `SyntaxError` in the message. Python can't make sense
   of the way the line is written. It may suggest a missing comma.
   Would adding a comma help us multiply?
2. Look at the symbol between `3` and `250`. Which symbol did we
   use to count the pixels on a screen?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
print(3 * 250)
```

The three videos take up 750 MB. The letter `x` looks much like the
multiplication sign × on paper. In Python, `x` can be a name. To
multiply the two numbers we need `*` between them.

</details>

**6. Fix.** A digital alarm clock should show the word `beep` three
times, with a space between each pair of words. Run the cell and see
what Python makes of `beep`. How could you get the display you want?

```python exec
id: four-q-practice-fix-2
print(3 * beep)
```

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Look for `NameError`. Which name couldn't Python find?
2. In `print(3 * "ha ")`, how does Python know that `"ha "` is text?
3. Where could you put a space so it gets repeated too?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
print(3 * "beep ")
```

Without quote marks, Python looks for a name called `beep`.
We haven't given anything that name, so we get
`NameError: name 'beep' is not defined`.

The quote marks in `"beep "` give us a string to repeat. The space
inside the quotes separates the words and leaves a space after the
last one too.

</details>

**7. Explain.** Here are the steps for sending a photo from a phone,
in a mixed-up order. What order could they go in? Which steps might
you be able to swap, depending on the messaging app?

- A. Tap Send.
- B. Open the messages app.
- C. Choose the photo.
- D. Choose who gets it.
- E. Unlock the phone.
- F. Wait for the tick that says it was sent.

<details class="dl-answer"><summary>answer</summary>

One order is E, B, D, C, A, F. Unlock the phone, open the app, choose
the person and then the photo, tap Send and wait for the tick.

Whether C and D can swap depends on the app. Some let you choose a
photo first. Others ask you to open a conversation before you can
attach a photo.

A and F have to stay in that order. The tick tells you the message
has been sent, so you need to send it first.

</details>

**8. Another way.** Two videos last 45 minutes and 30 minutes. A
playlist gives the total as `1:15`. My notes say `75`. How could
both be right?

<details class="dl-answer"><summary>answer</summary>

45 + 30 gives 75 minutes. Take out one hour (60 minutes) and
there are 15 minutes left. If the playlist shows hours and minutes,
its `1:15` describes the same length of time. What labels would
make that clear in both places?

</details>

**9. Explain.** A help page says "Restart your phone if it is slow."
What does the writer assume you already know? Give two examples.

<details class="dl-answer"><summary>answer</summary>

The writer leaves us to decide what counts as "slow". Is an app
taking longer to open than it did yesterday? How much longer?

The advice also assumes we know how to restart this particular
phone. Which button do we press, and for how long?

</details>

**10. Predict.** With strings, `+` joins two pieces of text. What will
each line show? In the first line, think about which part Python
might repeat.

```python exec
id: four-q-practice-predict-2
print(2 * "Olé! " + "Olé! Olé!")
print(10 * 10 * 10)
```

<details class="dl-answer"><summary>answer</summary>

```text
Olé! Olé! Olé! Olé!
1000
```

Python does the multiplication first. `2 * "Olé! "` gives
`"Olé! Olé! "`, including the space at the end. Then `+` joins
`"Olé! Olé!"` to it. That last space separates the second and
third words.

The second line multiplies 10 by 10, and then that answer by 10 again.

</details>

**11. Explain.** A vending machine makes a promise. What goes in, and
what comes out? What must be true before it keeps its promise?

<details class="dl-answer"><summary>answer</summary>

You enter a code and pay. If the machine recognises the code, has
the item in stock and accepts the payment, you get the snack or
drink you chose. With cash, you might get change too.

One part of this is like a mathematical *function*{.term}. On a
particular machine, each valid code picks out one item. If B4 is
water, you can tell what B4 promises before you put any money in.

</details>

**12. Make.** Can you use one line of Python to display a row of 30
stars (`*`)?

```python exec
id: four-q-practice-make-2
# Your line here
```

<details class="dl-answer"><summary>answer</summary>

```python
print(30 * "*")
```

There are two stars in the code. The one inside the quote marks is
the text we want to repeat. The one outside tells Python to repeat
it 30 times.

</details>

## Stretch

**13. Another way.** We used `print(4 * 7)` to display 28. Can you
get Python to calculate the same answer without using `*`?

```python exec
id: four-q-practice-another-1
# Another way to get 28
```

<details class="dl-answer"><summary>answer</summary>

One way is to add four sevens.

```python
print(7 + 7 + 7 + 7)
```

Both calculations give 28. Try imagining the screen calculation
written this way. For `1920 * 1080`, you could add 1,080 copies of
1,920. What does the shorter version make easier to see?

</details>

**14. Explain.** The weather forecast says it will be 30 degrees
tomorrow. Is that a hot day? What question do you need to ask first?

<details class="dl-answer"><summary>answer</summary>

Which temperature scale is the forecast using? In Ireland, 30 °C
would be a hot day. A forecast of 30 °F puts the temperature below
freezing, since water freezes at 32 °F.

Here, "What space are we in?" means "Which scale are we using?"

</details>

**15. Another way.** Where could this sum make sense?

$$11 + 3 = 2$$

Can you find a different setting where $5 + 3 = 1$ makes sense?

<details class="dl-hint"><summary>stuck? here are some steps</summary>

1. Think of the clock from the tutorial page. What time is it 3 hours
   after 11 o'clock?
2. In the second sum we go three steps forward from 5 and land on
   1. Which two numbers might we pass on the way?
3. Try numbering the days of the week, starting with Monday as day 1.

What do the two ways of counting have in common?

For another example, where could $10 + 5 = 3$ work?

</details>

<details class="dl-answer"><summary>answer</summary>

On a 12-hour clock, 3 hours after 11 o'clock is 2 o'clock, so
$11 + 3 = 2$.

For $5 + 3 = 1$, try the days of the week, numbered from Monday as day 1
to Sunday as day 7. Three days after Friday (day 5) is Monday (day 1).

The clock repeats every 12 hours and the week repeats every 7 days.
For the extra example in the hint, count months. Five months after
October (month 10) is March (month 3), so $10 + 5 = 3$ works here.

</details>

**16. Explain.** Choose another game you know and ask the four
questions about it. Is there a rule you use that you might forget
to mention to someone playing for the first time?

<details class="dl-answer"><summary>answer</summary>

Here's one way to play Snap with two people.

- **What is named here?** Each card has a name, such as "the seven of
  hearts". Each player has a pile of cards, and we share a third pile
  in the middle.
- **What is promised?** If the top two cards on the middle pile match,
  the first person to call "Snap!" wins that pile. Two sevens match,
  for example, as do two queens.
- **What happens when?** Players take turns turning over one card.
  After each card, both players check for a match.
- **What does this space let us do?** We use a pack of 52 cards.
  You can only turn over the top card of your own pile.

One rule I might forget to mention is that you turn the card away
from you. If you turn it towards you, you get to see it first. In a
game where speed matters, that's quite an advantage.

</details>

**17. Explain.** Someone asks you to help them get started with
Python. Would you begin with a game, as we did, or with a line of
code? Give a reason for your choice and one advantage of the other
approach. You can compare your reasoning with **Why this way?** on
the tutorial page.

<details class="dl-answer"><summary>answer</summary>

I'd ask what they'd like to make. If they wanted to draw a pattern,
I'd start with `print(4 * "#")`. They could change the number or the
symbol and see the effect straight away.

A game has an advantage if we want to explore how rules work.
We can disagree about what happens on square 97 and work out
which rule we're missing before we have to think about how to
write it in Python.

</details>
