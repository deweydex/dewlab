---
title: "A Markov chain from a whole book: a dictionary of dictionaries"
year: "2026-2027"
version: 2026.12.22.1
datasets: [the-time-machine, dracula, dubliners, irish-fairy-tales, treasure-island]
covers:
  loading-a-real-book:
    touches: [CMPS-LO1]
  too-many-words-for-a-grid:
    covers: [CMPS-LO1]
  a-dictionary-of-dictionaries:
    covers: [CMPS-LO4]
  a-chain-from-your-book:
    covers: [CMPS-LO4]
worlds:
  the-time-machine: The Time Machine, by H. G. Wells (1895), a journey to the far future.
  dracula: Dracula, by the Dublin-born writer Bram Stoker (1897), told in letters and diaries.
  dubliners: Dubliners, by James Joyce (1914), fifteen stories set in Dublin.
  irish-fairy-tales: Irish Fairy Tales, by James Stephens (1920), the old stories of Fionn and the Fianna.
  treasure-island: Treasure Island, by Robert Louis Stevenson (1883), pirates and a voyage by sea.
---

# A Markov chain from a whole book: a dictionary of dictionaries

Could we write a line that never appears in a book if every
pair of neighbouring words has to come from that book?

Let's try it with *The Time Machine* by H. G. Wells. We'll count
which words follow each other, then use those counts to pick one
word at a time. In this **Markov chain**, the current word alone
determines the chances for the next one.

You can then choose a book and see how far your chain gets before
it writes something new.

## Loading a real book

`load_text` fetches a file from dewlab's shared data folder.
`await` lets Python wait for it to arrive. We get one long string
called `raw`. The first 300 characters give us a glimpse of what's
in the file.

```python exec
id: loading-a-real-book-1
raw = await load_text("the-time-machine.txt")
print(len(raw), "characters")
print(raw[:300])
```

The opening lines belong to Project Gutenberg, the online library
that supplied the file. If we include the header and the licence,
our chain can pick up phrases from them too.

Two lines beginning with `*** START OF` and `*** END OF` mark
out the part we want to keep. Let's see what falls between them.

```python exec
id: loading-a-real-book-2
start_marker = "*** START OF THIS PROJECT GUTENBERG EBOOK THE TIME MACHINE ***"
end_marker = "*** END OF THIS PROJECT GUTENBERG EBOOK THE TIME MACHINE ***"
start = raw.find(start_marker)
end = raw.find(end_marker)
book = raw[raw.index("\n", start):end].strip()
print(len(book), "characters of real novel")
print(book[:200])
```

The label in the output says “characters of real novel”.
Which parts of a book would you include in that count?
To check the other end, you can change the last line to
`print(book[-200:])`.

<details class="dl-answer"><summary>What each line does</summary>

1. `raw.find(start_marker)` gives the position where the start line
   begins. `raw.find(end_marker)` does the same for the end line.
2. `raw.index("\n", start)` looks for the first new line after `start`.
   That is the end of the start line itself.
3. The slice starts at that newline and stops just before the end
   marker. Both marker lines are left out.
4. `.strip()` removes whitespace, including spaces and line breaks,
   from both ends.

</details>

The licence mentions Project Gutenberg many times. Here's a
test for that exact name in the text we've kept.

```python exec
id: loading-a-real-book-3
print("Project Gutenberg" in book)
```

```predict
type: choice

What will the cell print?

- True
- False
  - We left out the header and licence. Could the name also appear
    somewhere between the markers?
```

A match tells us the name appears somewhere. To find out why,
let's read the words around it. `find` gives the position of
the first match, so `where - 60` takes us back 60 characters.

```python exec
id: loading-a-real-book-4
where = book.find("Project Gutenberg")
print(where, "of", len(book), "characters")
print(book[where - 60:])
```

The closing credit to Project Gutenberg comes *before* the end
marker. That explains the `True`. The name alone couldn't tell us
whether we'd kept the licence. We'll leave the credit in and see
one effect of that decision in the practice.

## Too many words for a grid

In [Words that follow words](tutorial:where-chains-lead#words-that-follow-words),
a short passage from Dickens gives us 20 different words. A grid
with one row for each current word and one column for each possible
next word needed just 400 cells.

How big would that grid be for Wells? Here `split()` treats any
run of whitespace as a separator. Each piece is a **token**.
We'll call these tokens words, so `time`, `time,` and `Time`
count as three different words.

```python exec
id: too-many-words-for-a-grid-1
words = book.split()
states = sorted(set(words))
print(len(words), "words in total")
print(len(states), "distinct words")
print(len(states) ** 2, "cells a dense grid would need")
```

Of the 32,467 words, 6,991 are distinct. `set(words)` keeps one
of each and `sorted` puts them in order.

A **dense grid** has room for every possible pair, even a word
followed by itself. That's 48,874,081 cells. Yet there are only
32,466 places in the text where one word follows another, and
some pairs occur many times. Almost the entire grid would hold
zeros.

## A dictionary of dictionaries

What if each row listed only the pairs we found? For a text as
short as “the cat sat on the mat”, we could store all the counts
like this.

```python
{"the": {"cat": 1, "mat": 1}, "cat": {"sat": 1}, "sat": {"on": 1}, "on": {"the": 1}}
```

The outer dictionary uses the current word as a **key**. Looking
up `"the"` gives us an inner dictionary with two **followers**,
`"cat"` and `"mat"`, each seen once. The word `"mat"` comes last
and appears nowhere else, so it has no row of its own.

Let's build the same structure for Wells and look up Weena,
a character the Time Traveller meets in the future.

```python exec
id: a-dictionary-of-dictionaries-1
next_words = {}
for word, next_word in zip(words, words[1:]):
    next_words.setdefault(word, {})
    next_words[word][next_word] = next_words[word].get(next_word, 0) + 1

print(len(next_words), "words have at least one dictionary of their own")
print(len(next_words["Weena"]), "different words follow 'Weena' somewhere in the book")
```

The second number counts different followers. You can see the
counts themselves by adding `print(next_words["Weena"])`.
Which would change if we came across another “Weena was” in
the text, the number of followers or the count for `"was"`?

<details class="dl-answer"><summary>What each line of the loop does</summary>

- `zip(words, words[1:])` pairs every word with the word after it. Another example of
  `zip` appears in [Matrix multiplication: rows times
  columns](tutorial:multiplying-grids). `words[1:]` is the same list with
  the first word left off, so the two lists are one step apart.
- `next_words.setdefault(word, {})` gives `word` an empty inner
  dictionary, but only if it does not have one yet.
- The last line adds 1 to the count for `next_word` inside that inner
  dictionary. `.get(next_word, 0)` returns 0 the first time a pair is seen,
  so there is no need for a separate check.

</details>

Weena has 20 different followers across 24 pairs. Four of those
pairs are “Weena was”, so the chance of choosing `"was"` after
`"Weena"` is 4 in 24. A word seen once has a chance of 1 in 24.

`random.choices` accepts the counts as **weights**. The first
weight belongs to the first word in the list, and so on. The
function returns a list even for one pick, so `[0]` takes the
word out of that list.

`generate` starts with one word and adds up to one more per step.
The loop stops early if there's no entry for the current word.
`_` tells us we have no use for the step number itself.

```python exec
id: a-dictionary-of-dictionaries-2
import random

random.seed(1)    # change the 1 to any other number for a different run

def generate(start_word, steps):
    result = [start_word]
    current = start_word
    for _ in range(steps):
        if current not in next_words:
            break
        candidates = next_words[current]
        current = random.choices(list(candidates.keys()), weights=list(candidates.values()))[0]
        result.append(current)
    return " ".join(result)

print(generate("Weena", 20))
```

A **seed** sets the starting point for the random numbers.
Running this cell again resets the seed, so with the same chain
we get the same 21 words.

> Weena was Weena would still remained one by their features, I left her to
> speak of putrefaction and grew visible. “I

For a comparison, try changing the seed to 2. Here's the start
word followed by 20 more choices from the same chain.

> Weena lay awake most of intense relief, I was free from which I thought
> of increasing apprehensions drew her hands, and

The run with seed 1 begins “Weena was Weena”. Both “Weena was” and
“was Weena” occur in the book. Did Wells ever put the three
words together?

You can check by adding `print("Weena was Weena" in " ".join(words))`
to the cell. Joining with spaces lets us find a phrase even if
it ran across two lines. The result is `False`. Once the chain
reaches `"was"`, it has lost track of how it got there.

## A chain from your book

The five files use slightly different marker lines. For instance,
the one in *Dracula* begins `*** START OF THE` where Wells's file
has `*** START OF THIS`. The shorter beginnings `*** START OF`
and `*** END OF` work across all five.

Here's a way to build and test your chain in stages.

1. The cell loads your file into `mine`. Can you write
   `strip_gutenberg(raw)` to return the text between the marker
   lines? A look at either end can help you check the result.
2. Let `chain_from(words)` return the nested counts. After both
   definitions, save the result as
   `my_chain = chain_from(strip_gutenberg(mine).split())`.
   **Compare with a solution** checks the number of keys and the
   number of different followers of your starting word.
3. For the writing experiment, include `import random` in your cell
   if you skipped the earlier example. You can copy `generate`
   under a new name, replacing both uses of `next_words` with
   `my_chain`.
   Set `random.seed(1)` just before calling your function and
   print the result for 20 steps.

The comparison checks the counts. To test the opening phrase
of your output, you can search for it in
`" ".join(strip_gutenberg(mine).split())`. Try extending the
phrase one word at a time until the match disappears.

<div class="dl-world" data-world="the-time-machine">

Staying with *The Time Machine* lets us check the new function
against `next_words`. This time start with `"Morlocks"`. Does
the most frequent follower get picked first?

```python exec
id: a-chain-from-your-book-1--the-time-machine
mine = await load_text("the-time-machine.txt")


def strip_gutenberg(raw):
    """The text between the START OF and END OF marker lines."""
    # Your code here.


def chain_from(words):
    """A dictionary of dictionaries: each word, and the words that followed it."""
    # Your code here.
```

```hint
`find` gives the position of a marker. Where does its line end?
A search for `"\n"` starting at that position can help. For the
counts, start with an empty dictionary inside `chain_from` and
return it after the loop.

To check the first choice, `print(my_chain["Morlocks"])`
shows the followers and their weights.
```

```inputs
len(my_chain)
len(my_chain["Morlocks"])
```

```solution
def strip_gutenberg(raw):
    """The text between the START OF and END OF marker lines."""
    start = raw.find("*** START OF")
    end = raw.find("*** END OF")
    return raw[raw.index("\n", start):end].strip()


def chain_from(words):
    """A dictionary of dictionaries: each word, and the words that followed it."""
    chain = {}
    for word, next_word in zip(words, words[1:]):
        chain.setdefault(word, {})
        chain[word][next_word] = chain[word].get(next_word, 0) + 1
    return chain


my_chain = chain_from(strip_gutenberg(mine).split())
random.seed(1)
current, sentence = "Morlocks", ["Morlocks"]
for _ in range(20):
    followers = my_chain[current]
    current = random.choices(list(followers.keys()), weights=list(followers.values()))[0]
    sentence.append(current)
print(" ".join(sentence))
---
The 6,991 keys match the earlier chain. There are 24 different
followers of `"Morlocks"` in 28 pairs. The most frequent is
`"had"` with four appearances, yet seed 1 gives “Morlocks I would”.
The pair “Morlocks I” occurs once. The three words together
are new.
```

</div>

<div class="dl-world" data-world="dracula">

In *Dracula*, start with `"Count"`. While you're looking at the
followers, see what difference a comma makes to the count for
the name Dracula.

```python exec
id: a-chain-from-your-book-1--dracula
mine = await load_text("dracula.txt")


def strip_gutenberg(raw):
    """The text between the START OF and END OF marker lines."""
    # Your code here.


def chain_from(words):
    """A dictionary of dictionaries: each word, and the words that followed it."""
    # Your code here.
```

```hint
`find` gives the position of a marker. Where does its line end?
A search for `"\n"` starting at that position can help. For the
counts, start with an empty dictionary inside `chain_from` and
return it after the loop.

To check the first choice, `print(my_chain["Count"])`
shows the followers and their weights.
```

```inputs
len(my_chain)
len(my_chain["Count"])
```

```solution
def strip_gutenberg(raw):
    """The text between the START OF and END OF marker lines."""
    start = raw.find("*** START OF")
    end = raw.find("*** END OF")
    return raw[raw.index("\n", start):end].strip()


def chain_from(words):
    """A dictionary of dictionaries: each word, and the words that followed it."""
    chain = {}
    for word, next_word in zip(words, words[1:]):
        chain.setdefault(word, {})
        chain[word][next_word] = chain[word].get(next_word, 0) + 1
    return chain


my_chain = chain_from(strip_gutenberg(mine).split())
random.seed(1)
current, sentence = "Count", ["Count"]
for _ in range(20):
    followers = my_chain[current]
    current = random.choices(list(followers.keys()), weights=list(followers.values()))[0]
    sentence.append(current)
print(" ".join(sentence))
---
*Dracula* gives 18,462 keys and 66 different followers of
`"Count"`. They include `"Dracula"` five times and `"Dracula,"`
four times. Removing punctuation would bring those counts
together. With the original text, seed 1 begins “Count himself
see”. Both pairs occur in the book. The full trio doesn't.
```

</div>

<div class="dl-world" data-world="dubliners">

Gabriel appears in *The Dead*, the last story in *Dubliners*.
Starting with `"Gabriel"`, which entry does the chain look
up for the third word? Does that entry belong to just one story?

```python exec
id: a-chain-from-your-book-1--dubliners
mine = await load_text("dubliners.txt")


def strip_gutenberg(raw):
    """The text between the START OF and END OF marker lines."""
    # Your code here.


def chain_from(words):
    """A dictionary of dictionaries: each word, and the words that followed it."""
    # Your code here.
```

```hint
`find` gives the position of a marker. Where does its line end?
A search for `"\n"` starting at that position can help. For the
counts, start with an empty dictionary inside `chain_from` and
return it after the loop.

To check the first choice, `print(my_chain["Gabriel"])`
shows the followers and their weights.
```

```inputs
len(my_chain)
len(my_chain["Gabriel"])
```

```solution
def strip_gutenberg(raw):
    """The text between the START OF and END OF marker lines."""
    start = raw.find("*** START OF")
    end = raw.find("*** END OF")
    return raw[raw.index("\n", start):end].strip()


def chain_from(words):
    """A dictionary of dictionaries: each word, and the words that followed it."""
    chain = {}
    for word, next_word in zip(words, words[1:]):
        chain.setdefault(word, {})
        chain[word][next_word] = chain[word].get(next_word, 0) + 1
    return chain


my_chain = chain_from(strip_gutenberg(mine).split())
random.seed(1)
current, sentence = "Gabriel", ["Gabriel"]
for _ in range(20):
    followers = my_chain[current]
    current = random.choices(list(followers.keys()), weights=list(followers.values()))[0]
    sentence.append(current)
print(" ".join(sentence))
---
The chain has 11,949 keys. There are 67 followers of `"Gabriel"`.
Seed 1 begins “Gabriel had two”. After “Gabriel had”, the chain
looks up `"had"` across the collection. It has no record of
which story we're in. The three words together don't occur
in the text.
```

</div>

<div class="dl-world" data-world="irish-fairy-tales">

For *Irish Fairy Tales*, start with `"Fionn"`. If the same word
follows his name several times, how much weight does that word
get in the first choice?

```python exec
id: a-chain-from-your-book-1--irish-fairy-tales
mine = await load_text("irish-fairy-tales.txt")


def strip_gutenberg(raw):
    """The text between the START OF and END OF marker lines."""
    # Your code here.


def chain_from(words):
    """A dictionary of dictionaries: each word, and the words that followed it."""
    # Your code here.
```

```hint
`find` gives the position of a marker. Where does its line end?
A search for `"\n"` starting at that position can help. For the
counts, start with an empty dictionary inside `chain_from` and
return it after the loop.

To check the first choice, `print(my_chain["Fionn"])`
shows the followers and their weights.
```

```inputs
len(my_chain)
len(my_chain["Fionn"])
```

```solution
def strip_gutenberg(raw):
    """The text between the START OF and END OF marker lines."""
    start = raw.find("*** START OF")
    end = raw.find("*** END OF")
    return raw[raw.index("\n", start):end].strip()


def chain_from(words):
    """A dictionary of dictionaries: each word, and the words that followed it."""
    chain = {}
    for word, next_word in zip(words, words[1:]):
        chain.setdefault(word, {})
        chain[word][next_word] = chain[word].get(next_word, 0) + 1
    return chain


my_chain = chain_from(strip_gutenberg(mine).split())
random.seed(1)
current, sentence = "Fionn", ["Fionn"]
for _ in range(20):
    followers = my_chain[current]
    current = random.choices(list(followers.keys()), weights=list(followers.values()))[0]
    sentence.append(current)
print(" ".join(sentence))
---
The chain has 10,417 keys. There are 131 different followers of
`"Fionn"`, with 240 appearances between them. The first choice
in “Fionn was sung” has a chance of 22 in 240 because “Fionn was”
occurs 22 times. None of those pairs is followed by `"sung"`.
```

</div>

<div class="dl-world" data-world="treasure-island">

In *Treasure Island*, start with `"Silver"`, as in Long John
Silver. How many words at the start of your run can you still
find together in the book?

```python exec
id: a-chain-from-your-book-1--treasure-island
mine = await load_text("treasure-island.txt")


def strip_gutenberg(raw):
    """The text between the START OF and END OF marker lines."""
    # Your code here.


def chain_from(words):
    """A dictionary of dictionaries: each word, and the words that followed it."""
    # Your code here.
```

```hint
`find` gives the position of a marker. Where does its line end?
A search for `"\n"` starting at that position can help. For the
counts, start with an empty dictionary inside `chain_from` and
return it after the loop.

To check the first choice, `print(my_chain["Silver"])`
shows the followers and their weights.
```

```inputs
len(my_chain)
len(my_chain["Silver"])
```

```solution
def strip_gutenberg(raw):
    """The text between the START OF and END OF marker lines."""
    start = raw.find("*** START OF")
    end = raw.find("*** END OF")
    return raw[raw.index("\n", start):end].strip()


def chain_from(words):
    """A dictionary of dictionaries: each word, and the words that followed it."""
    chain = {}
    for word, next_word in zip(words, words[1:]):
        chain.setdefault(word, {})
        chain[word][next_word] = chain[word].get(next_word, 0) + 1
    return chain


my_chain = chain_from(strip_gutenberg(mine).split())
random.seed(1)
current, sentence = "Silver", ["Silver"]
for _ in range(20):
    followers = my_chain[current]
    current = random.choices(list(followers.keys()), weights=list(followers.values()))[0]
    sentence.append(current)
print(" ".join(sentence))
---
There are 11,318 keys and 54 different followers of `"Silver"`.
Seed 1 gives “Silver unearthed a crack”. The book contains
“Silver unearthed a”. It's the fourth word that takes us away
from the original phrase. The chain only needed to find “a crack”
somewhere in the book.
```

</div>

## Looking back

How many counts did we store? Adding up the lengths of the inner
dictionaries gives 22,457 different pairs across the 48,874,081
possible cells in our Wells grid. That leaves over 48 million zeros
we never had to store.

For a final experiment, you could try to reproduce a passage
later yourself or swap results with someone else. The challenge
opens in a notebook with its own copy of the code. Choose a book,
a seed and a starting word that has a follower in that book.
This loop looks up each word directly, so a word without a
follower will stop it with a `KeyError`.

What else would someone need to keep the same to repeat your run?
One test is to change how the text is split while keeping the
book, seed and starting word fixed.

```python challenge
import random

raw = await load_text("the-time-machine.txt")
start = raw.find("*** START OF")
end = raw.find("*** END OF")
words = raw[raw.index("\n", start):end].split()

chain = {}
for word, next_word in zip(words, words[1:]):
    chain.setdefault(word, {})
    chain[word][next_word] = chain[word].get(next_word, 0) + 1

random.seed(1)          # your seed
current = "Weena"       # your start word
sentence = [current]
for _ in range(20):
    followers = chain[current]
    current = random.choices(list(followers.keys()), weights=list(followers.values()))[0]
    sentence.append(current)
print(" ".join(sentence))
```

What might happen to “Weena was Weena” if the chain had to look
back two words before choosing the next one? That's the idea
behind [N-grams: a Markov chain that remembers more words](tutorial:how-much-it-remembers).

## Where to read more

3Blue1Brown (2024). *Large Language Models explained briefly.*
<https://www.youtube.com/watch?v=LPZh9BOjkQs>. A language model
also makes a choice one token at a time. Its tokens can be parts
of words, and it can draw on a much longer stretch of text when
making each choice.
