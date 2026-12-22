---
title: "N-grams: a Markov chain that remembers more words — Practice"
practice_for: how-much-it-remembers
year: "2026-2027"
version: 2026.12.22.1
datasets: [the-time-machine, dracula, dubliners, irish-fairy-tales, treasure-island]
worlds:
  the-time-machine: The Time Machine, by H. G. Wells (1895), a journey to the far future.
  dracula: Dracula, by the Dublin-born writer Bram Stoker (1897), told in letters and diaries.
  dubliners: Dubliners, by James Joyce (1914), fifteen stories set in Dublin.
  irish-fairy-tales: Irish Fairy Tales, by James Stephens (1920), the old stories of Fionn and the Fianna.
  treasure-island: Treasure Island, by Robert Louis Stevenson (1883), pirates and a voyage by sea.
---

# N-grams: a Markov chain that remembers more words — Practice

A chain can reproduce a long passage even when it only looks
back two words. Let's investigate how often it has a choice,
then measure the longest stretch we can find in the book.

## Tools

Running this cell sets up both chains for *The Time Machine*.
`generate1` looks back one word and `generate2` looks back
two. If you'd like to build a chain for your own book in
question 5, you'll also need the function in question 1.

```python exec
id: tools-1
import random

raw = await load_text("the-time-machine.txt")
start = raw.find("*** START OF")
end = raw.find("*** END OF")
book = raw[raw.index("\n", start):end].strip()
words = book.split()

order1 = {}
for word, next_word in zip(words, words[1:]):
    order1.setdefault(word, {})
    order1[word][next_word] = order1[word].get(next_word, 0) + 1

order2 = {}
for w1, w2, w3 in zip(words, words[1:], words[2:]):
    key = (w1, w2)
    order2.setdefault(key, {})
    order2[key][w3] = order2[key].get(w3, 0) + 1


def generate1(start_word, steps):
    result = [start_word]
    current = start_word
    for _ in range(steps):
        if current not in order1:
            break
        candidates = order1[current]
        current = random.choices(list(candidates.keys()), weights=list(candidates.values()))[0]
        result.append(current)
    return " ".join(result)


def generate2(w1, w2, steps):
    result = [w1, w2]
    current = (w1, w2)
    for _ in range(steps):
        if current not in order2:
            break
        candidates = order2[current]
        next_word = random.choices(list(candidates.keys()), weights=list(candidates.values()))[0]
        result.append(next_word)
        current = (current[1], next_word)
    return " ".join(result)


print(len(order1), "keys in order1,", len(order2), "in order2")
```

## Counting the choices

**1.** About two thirds of the keys in `order1` lead to just
one possible next word. When we use pairs as keys instead,
do you expect that share to rise or fall?

```python exec
id: counting-the-choices-1
def share_with_one_follower(chain):
    """The share of keys in the chain with exactly one follower."""
    one = [key for key in chain if len(chain[key]) == 1]
    return len(one) / len(chain)


print(round(share_with_one_follower(order1), 3))
print(round(share_with_one_follower(order2), 3))
```

```predict
type: number
tolerance: 0.05

The first line prints 0.665. What will the second line print? A guess to
one decimal place is enough.
```

<details class="dl-answer"><summary>why</summary>

The second line prints `0.874`. Of the 22,457 different pairs
used as keys, 19,634 have only one recorded follower.

Each key counts once here. A pair that occurs a hundred times
has the same weight in this calculation as a pair seen once.
A generated passage might visit some keys often and miss others
entirely.

The function works for either chain because `len(chain[key])`
counts the different followers, whatever the key looks like.

</details>

**2.** A pair might have only one follower because we saw
the pair just once. Let's look for stronger evidence of a pattern.

How many keys in `order2` have a single follower with a count of
at least four? You could adapt `fixed_pairs` from the previous
practice or try your own approach in the cell above. At a minimum
count of eight, which phrases are left?

<details class="dl-answer"><summary>answer</summary>

```python
def fixed_pairs(chain, at_least):
    found = []
    for key, followers in chain.items():
        if len(followers) == 1:
            for follower, count in followers.items():
                if count >= at_least:
                    found.append((key, follower, count))
    return found


print(len(fixed_pairs(order2, 4)))
print(fixed_pairs(order2, 8))
```

There are 18 pairs with a count of four or more. Three reach eight.

- “Palace of” leads to “Green” 10 times. The Palace of Green
  Porcelain is a place in the story.
- “a kind” leads to “of” 11 times.
- “I determined” leads to “to” 8 times.

All three give the chain a single next move in this book. Only
one is part of a place name.

</details>

## Copied runs

**3.** In the lesson, 13 consecutive words of generated text
also appeared together in the book. Could we find the longest
such match without picking a phrase by eye?

`longest_copied_run(sentence, words)` takes two lists of words.
The result should be a list too. The words must be next to each
other in both lists, with the same spelling and punctuation.
If there's a tie, keep the first match in `sentence`. If nothing
matches, return `[]`.

```python exec
id: copied-runs-1
def longest_copied_run(sentence, words):
    """The longest run of words from sentence that appears, in order, in words."""
    # Your code here.
```

```hint
One approach is to search `" " + " ".join(words) + " "`.
A space on either side of the phrase you're looking for will
keep `"he"` from matching inside `"the"`.

From each starting point, try one word, then two, then three.
Once a phrase is missing, could adding another word at the end
bring it back?
```

```inputs
longest_copied_run("the heavy smell, the appearances".split(), words)
len(longest_copied_run("the Morlocks taken my Time Machine and the latter, because it happens that our consciousness moves intermittently in one hand and the".split(), words))
longest_copied_run(["Weena", "sang", "zzz"], words)
```

```solution
def longest_copied_run(sentence, words):
    """The longest run of words from sentence that appears, in order, in words."""
    text = " " + " ".join(words) + " "
    best = []
    for i in range(len(sentence)):
        for j in range(i + 1, len(sentence) + 1):
            if " " + " ".join(sentence[i:j]) + " " in text:
                if j - i > len(best):
                    best = sentence[i:j]
            else:
                break
    return best
---
The first result is `["the", "heavy", "smell,", "the"]`.
Including `"appearances"` would break the match. The second
case asks for the length and gives 13. In the last case the
function returns `["Weena"]`. A later one-word match can't
replace it because the code only updates `best` for a longer run.
```

**4.** Which chain produces the longer match? Let's compare
five runs. You'll need your function from question 3.

For each seed from 1 to 5, set the seed once. Call
`generate1("the", 25)` and then `generate2("the", "Time", 25)`
without resetting it in between. The second call continues
from where the first left off.

Those are 25 steps each, giving up to 26 and 27 words including
the starting words. The generators return strings, so `.split()`
will give your function the lists it needs. You could print
both match lengths beside each seed.

```python exec
id: copied-runs-2
```

<details class="dl-answer"><summary>answer</summary>

```python
for seed in range(1, 6):
    random.seed(seed)
    run1 = longest_copied_run(generate1("the", 25).split(), words)
    run2 = longest_copied_run(generate2("the", "Time", 25).split(), words)
    print(seed, len(run1), len(run2))
```

| seed | `order1` | `order2` |
|---|---|---|
| 1 | 4 | 19 |
| 2 | 5 | 12 |
| 3 | 4 | 13 |
| 4 | 4 | 6 |
| 5 | 3 | 8 |

The two-word chain gives the longer match in all five runs.
With seed 1, 19 of its 27 words occur together in the book.

Would the pattern hold for every seed? You could replace
`range(1, 6)` with `[1239, 2173]` and print `run1` and `run2`
as well as their lengths. Where in the book does the longest
match come from? A look at `book[:350]` can help you decide
how much that match tells us about the way Wells writes.

</details>

## Your world

**5.** What changes if we use three words as a key? This time
we'll need four consecutive words to record one step.

Can you write `chain_from3(words)` to return the new dictionary?
After the function definition, `my_order3 = chain_from3(my_words)`
builds the chain for your book. The comparison uses
`share_with_one_follower` from question 1.

For a closer look, can you find a three-word key that appears
several times and always leads to the same word? The inner
dictionary has two clues for us.

<div class="dl-world" data-world="the-time-machine">

```python exec
id: your-world-1--the-time-machine
mine = await load_text("the-time-machine.txt")
start = mine.find("*** START OF")
end = mine.find("*** END OF")
my_words = mine[mine.index("\n", start):end].split()


def chain_from3(words):
    """An order-3 chain: each run of three words, and the words that followed it."""
    # Your code here.
```

```hint
The loop in Tools already lines up three word lists. Where
should a fourth list start? The first three words together
make one tuple. The fourth is the follower.

For a test after building the chain, try looking up
`my_order3[("the", "Palace", "of")]`.
```

```inputs
len(my_order3)
round(share_with_one_follower(my_order3), 3)
```

```solution
def chain_from3(words):
    """An order-3 chain: each run of three words, and the words that followed it."""
    chain = {}
    for w1, w2, w3, w4 in zip(words, words[1:], words[2:], words[3:]):
        chain.setdefault((w1, w2, w3), {})
        chain[(w1, w2, w3)][w4] = chain[(w1, w2, w3)].get(w4, 0) + 1
    return chain


my_order3 = chain_from3(my_words)
---
*The Time Machine* gives 30,407 three-word keys. For orders 1,
2 and 3, the shares with one follower are 0.665, 0.874 and 0.965.

In this text “the Palace of” leads to `"Green"` 7 times.
That's one possible follower across 7 recorded steps.
```

</div>

<div class="dl-world" data-world="dracula">

```python exec
id: your-world-1--dracula
mine = await load_text("dracula.txt")
start = mine.find("*** START OF")
end = mine.find("*** END OF")
my_words = mine[mine.index("\n", start):end].split()


def chain_from3(words):
    """An order-3 chain: each run of three words, and the words that followed it."""
    # Your code here.
```

```hint
The loop in Tools already lines up three word lists. Where
should a fourth list start? The first three words together
make one tuple. The fourth is the follower.

For a test after building the chain, try looking up
`my_order3[("Dr.", "Seward’s", "Diary")]`.
```

```inputs
len(my_order3)
round(share_with_one_follower(my_order3), 3)
```

```solution
def chain_from3(words):
    """An order-3 chain: each run of three words, and the words that followed it."""
    chain = {}
    for w1, w2, w3, w4 in zip(words, words[1:], words[2:], words[3:]):
        chain.setdefault((w1, w2, w3), {})
        chain[(w1, w2, w3)][w4] = chain[(w1, w2, w3)].get(w4, 0) + 1
    return chain


my_order3 = chain_from3(my_words)
---
*Dracula* gives 140,951 three-word keys. For orders 1,
2 and 3, the shares with one follower are 0.615, 0.820 and 0.937.

In this text “Dr. Seward’s Diary” leads to `"CHAPTER"` 10 times.
That's one possible follower across 10 recorded steps.
```

</div>

<div class="dl-world" data-world="dubliners">

```python exec
id: your-world-1--dubliners
mine = await load_text("dubliners.txt")
start = mine.find("*** START OF")
end = mine.find("*** END OF")
my_words = mine[mine.index("\n", start):end].split()


def chain_from3(words):
    """An order-3 chain: each run of three words, and the words that followed it."""
    # Your code here.
```

```hint
The loop in Tools already lines up three word lists. Where
should a fourth list start? The first three words together
make one tuple. The fourth is the follower.

For a test after building the chain, try looking up
`my_order3[("the", "foot", "of")]`.
```

```inputs
len(my_order3)
round(share_with_one_follower(my_order3), 3)
```

```solution
def chain_from3(words):
    """An order-3 chain: each run of three words, and the words that followed it."""
    chain = {}
    for w1, w2, w3, w4 in zip(words, words[1:], words[2:], words[3:]):
        chain.setdefault((w1, w2, w3), {})
        chain[(w1, w2, w3)][w4] = chain[(w1, w2, w3)].get(w4, 0) + 1
    return chain


my_order3 = chain_from3(my_words)
---
*Dubliners* gives 61,839 three-word keys. For orders 1,
2 and 3, the shares with one follower are 0.651, 0.858 and 0.955.

In this text “the foot of” leads to `"the"` 7 times.
That's one possible follower across 7 recorded steps.
```

</div>

<div class="dl-world" data-world="irish-fairy-tales">

```python exec
id: your-world-1--irish-fairy-tales
mine = await load_text("irish-fairy-tales.txt")
start = mine.find("*** START OF")
end = mine.find("*** END OF")
my_words = mine[mine.index("\n", start):end].split()


def chain_from3(words):
    """An order-3 chain: each run of three words, and the words that followed it."""
    # Your code here.
```

```hint
The loop in Tools already lines up three word lists. Where
should a fourth list start? The first three words together
make one tuple. The fourth is the follower.

For a test after building the chain, try looking up
`my_order3[("of", "the", "King")]`.
```

```inputs
len(my_order3)
round(share_with_one_follower(my_order3), 3)
```

```solution
def chain_from3(words):
    """An order-3 chain: each run of three words, and the words that followed it."""
    chain = {}
    for w1, w2, w3, w4 in zip(words, words[1:], words[2:], words[3:]):
        chain.setdefault((w1, w2, w3), {})
        chain[(w1, w2, w3)][w4] = chain[(w1, w2, w3)].get(w4, 0) + 1
    return chain


my_order3 = chain_from3(my_words)
---
*Irish Fairy Tales* gives 60,031 three-word keys. For orders 1,
2 and 3, the shares with one follower are 0.624, 0.844 and 0.952.

In this text “of the King” leads to `"of"` 14 times.
That's one possible follower across 14 recorded steps.
```

</div>

<div class="dl-world" data-world="treasure-island">

```python exec
id: your-world-1--treasure-island
mine = await load_text("treasure-island.txt")
start = mine.find("*** START OF")
end = mine.find("*** END OF")
my_words = mine[mine.index("\n", start):end].split()


def chain_from3(words):
    """An order-3 chain: each run of three words, and the words that followed it."""
    # Your code here.
```

```hint
The loop in Tools already lines up three word lists. Where
should a fourth list start? The first three words together
make one tuple. The fourth is the follower.

For a test after building the chain, try looking up
`my_order3[("you", "may", "lay")]`.
```

```inputs
len(my_order3)
round(share_with_one_follower(my_order3), 3)
```

```solution
def chain_from3(words):
    """An order-3 chain: each run of three words, and the words that followed it."""
    chain = {}
    for w1, w2, w3, w4 in zip(words, words[1:], words[2:], words[3:]):
        chain.setdefault((w1, w2, w3), {})
        chain[(w1, w2, w3)][w4] = chain[(w1, w2, w3)].get(w4, 0) + 1
    return chain


my_order3 = chain_from3(my_words)
---
*Treasure Island* gives 63,025 three-word keys. For orders 1,
2 and 3, the shares with one follower are 0.641, 0.855 and 0.957.

In this text “you may lay” leads to `"to"` 25 times.
That's one possible follower across 25 recorded steps.
```

</div>

**A further challenge.** Choose a three-word key from
`my_order3` and see how far you can follow it. You could start
by hand or adapt `generate2` in the Tools cell.

For a list called `result`, `tuple(result[-3:])` gives the next
key. If that key is missing, the run ends. A phrase can occur
right at the end of a book and have no follower anywhere else.
In *Dubliners* that's what happens with “and the dead.”

How much of your run can you find in `my_words`? Your function
from question 3 can check a list of generated words against
the book you chose.

## From earlier

**6.** In [Matrix multiplication](tutorial:multiplying-grids),
`zip` lined up entries by position. Our chains use it with
sequences of different lengths. Here we can trace the same
idea with four letters.

```python exec
id: from-earlier-1
for triple in zip("abcd", "abcd"[1:], "abcd"[2:]):
    print(*triple)
```

```predict
type: choice

What will the last line print?

- b c d
- d
  - The first string ends in `d`. What is left in the other
    two strings by the time we reach it?
```

<details class="dl-answer"><summary>why</summary>

`zip` stops when the shortest string runs out. The last
string, `"cd"`, supplies just two letters. The triples are
`a b c` and `b c d`. In the same way, the final triple in the
`order2` loop ends on the last word of the book.

</details>

**7.** Could a list hold the two words of a dictionary key?
Before running this cell, consider which line Python might
object to. After the run, you can test the same words in a tuple.

```python exec
id: from-earlier-2
pair = ["the", "Time"]
chain = {pair: 1}
```

<details class="dl-answer"><summary>answer</summary>

Python creates the list. The next line raises
`TypeError: unhashable type: 'list'` when the dictionary tries
to use it as a key.

Python uses a number called a **hash** to help it find a key.
That number needs to stay stable. As we saw in [Two names, one
list](tutorial:two-names-one-list), even a change made through
another name can alter the contents of a list.

With `pair = ("the", "Time")`, both entries are strings, so
the tuple is **hashable** and works as a key. A tuple containing
a list would still fail. You can add `print(chain)` to see
the dictionary when the key works.

</details>
