---
title: "N-grams: a Markov chain that remembers more words"
year: "2026-2027"
version: 2026.12.22.1
datasets: [the-time-machine, dracula, dubliners, irish-fairy-tales, treasure-island]
covers:
  keying-on-more-than-one-word:
    covers: [CMPS-LO4]
  comparing-what-each-one-writes:
    touches: [CMPS-LO1]
  two-words-from-your-book:
    touches: [CMPS-LO4]
worlds:
  the-time-machine: The Time Machine, by H. G. Wells (1895), a journey to the far future.
  dracula: Dracula, by the Dublin-born writer Bram Stoker (1897), told in letters and diaries.
  dubliners: Dubliners, by James Joyce (1914), fifteen stories set in Dublin.
  irish-fairy-tales: Irish Fairy Tales, by James Stephens (1920), the old stories of Fionn and the Fianna.
  treasure-island: Treasure Island, by Robert Louis Stevenson (1883), pirates and a voyage by sea.
---

# N-grams: a Markov chain that remembers more words

Suppose a line of generated text sounds just like the book.
How much of that line could we find in the book, word for word?

In [A Markov chain from a whole book](tutorial:a-chain-reads-a-book)
we used the current word to choose the next one. Let's give the
chain one more word to work with. We'll listen for a difference
as we read, then check a passage against the original.

## Keying on more than one word

Both chains will use the same text from *The Time Machine*.
This cell keeps the part between the Project Gutenberg markers.
`split()` separates words at spaces and line breaks, leaving
capital letters and punctuation in place. The cell sets up
`words` without printing anything.

```python exec
id: keying-on-more-than-one-word-1
raw = await load_text("the-time-machine.txt")
start = raw.find("*** START OF")
end = raw.find("*** END OF")
book = raw[raw.index("\n", start):end].strip()
words = book.split()
```

The **order** tells us how many previous words the chain uses.
In `order1`, looking up `"Morlocks"` gives us a dictionary of
words that came next and how often each one appeared. The cell
prints the number of different followers.

```python exec
id: keying-on-more-than-one-word-2
order1 = {}
for word, next_word in zip(words, words[1:]):
    order1.setdefault(word, {})
    order1[word][next_word] = order1[word].get(next_word, 0) + 1

print(len(order1["Morlocks"]), "different words have ever followed just 'Morlocks'")
```

Now suppose we know the last two words were “the Morlocks”.
Will all the same followers still be possible?

In `order2` the pair `("the", "Morlocks")` is one dictionary key.
It's a **tuple**, an ordered group of values whose entries we
can't replace. A tuple of strings works as a key. A list of the
same two strings wouldn't.

To count what follows each pair, the loop lines up the full list
with two slices starting at positions 1 and 2. Each time
through the loop, `w1` and `w2` form the key and `w3` is the
follower.

```python exec
id: keying-on-more-than-one-word-3
order2 = {}
for w1, w2, w3 in zip(words, words[1:], words[2:]):
    key = (w1, w2)
    order2.setdefault(key, {})
    order2[key][w3] = order2[key].get(w3, 0) + 1

print(len(order2[("the", "Morlocks")]), "different words have ever followed 'the Morlocks' specifically")
```

The count drops from 24 to 17. For example, `"came"` follows
`"Morlocks"` somewhere in this text, but never immediately after
`"the Morlocks"`. You can compare the two dictionaries by printing
them without the surrounding `len(...)`.

Here an **n-gram** is a run of $n$ consecutive words. The first
chain counts pairs, or **bigrams**. The second counts groups of
three, or **trigrams**. In each case the last word is the follower.

The groups overlap. In “the Palace of Green Porcelain”, `zip`
gives us “the Palace of”, “Palace of Green” and “of Green
Porcelain”. Each step brings in one new word.

So far we've counted followers of one key. Let's count the keys
themselves. Does using a longer key give us more entries in the
outer dictionary or fewer?

```python exec
id: keying-on-more-than-one-word-4
print(len(order1), len(order2))
print(len(order2) > len(order1))
```

```predict
type: choice

What will the last line print?

- True
- False
  - A longer key can narrow the choices that follow it. How many
    different pairs could end in the same word?
```

The first line gives 6,991 and 22,457, so the comparison prints
`True`. A word like `"the"` can begin many different keys. Each
key needs a follower somewhere in the text, so the 32,465 places
where a trigram begins put a limit on the number of keys.

## Comparing what each one writes

Each function keeps the words it starts with and adds up to 20
more in this example. The counts act as weights, so a word seen
four times after a key has four times the chance of a word seen
once after that key.

As you read the two lines, pick a stretch that sounds natural
to you. Where would you expect to find an exact match in the book?

```python exec
id: comparing-what-each-one-writes-1
import random

random.seed(1)    # change the 1 to any other number for a different run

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

print("order1:", generate1("the", 20))
print("order2:", generate2("the", "Morlocks", 20))
```

The first line has 21 words and the second has 22. We set the
seed once, so `generate1` takes the first 20 random draws and
`generate2` takes the next 20.

For a different opening, you could try `generate2("the", "Time", 20)`. What would `generate2("Morlocks", "zzz", 20)` return if that
pair has no recorded follower?

<details class="dl-answer"><summary>How generate2 moves its key</summary>

In the original run, the first choice after `("the", "Morlocks")`
is `"taken"`. In `current = (current[1], next_word)`, `current[1]`
keeps `"Morlocks"`. The next lookup is for `("Morlocks", "taken")`.

If a lookup would fail, `break` ends the loop. With a missing
starting key we get back just the two words we supplied.

</details>

Here are the original lines with seed 1 and both calls in
their original order.

> order1: the machine below grew scattered, as the eyes glared at work as
> the heavy smell, the appearances of fire. Upon these
>
> order2: the Morlocks taken my Time Machine and the latter, because it
> happens that our consciousness moves intermittently in one hand and the

Of the 20 pairs `generate2` looked up, 11 had only one possible
follower. Even a long match can include choices. For instance,
`("and", "the")` has 91 different followers in this book.

Let's test the 13 words from `"and"` to `"one"` below. The first
search keeps the book's line breaks. The second puts a single
space between words, as the generator does. Would you expect
the two searches to agree?

```python exec
id: comparing-what-each-one-writes-check
phrase = "and the latter, because it happens that our consciousness moves intermittently in one"
print(phrase in book)
print(phrase in " ".join(words))
```

The first search prints `False`. There's a line break between
“our” and “consciousness”. The second prints `True`, so all 13
words appear together once we allow for spacing.

Within that passage, `"consciousness moves"` could lead to
`"intermittently"` or `"along"`. The match tells us which path
the chain took. It didn't need to look up all 13 words at once.

You could try a phrase you picked yourself by changing `phrase`.
Keep the punctuation and capitals. For a whole-word check, a space
at both ends of each string stops `"he"` matching inside `"the"`.

## Two words from your book

The cell in your world loads the book and makes `my_words`.
Let's see how long a match you can find.

1. Can you write `chain_from2(words)` to return the counts for
   each pair and its followers? Below the function, save the
   result with `my_order2 = chain_from2(my_words)`.
2. **Compare with a solution** checks the number of keys and the
   number of different followers of your starting pair. You'll
   need a separate run to see what the chain writes.
3. You can adapt a copy of `generate2` under a new name. Change
   both references to `order2` to `my_order2`. With `random`
   imported, set `random.seed(1)` immediately before calling
   your function with the two starting words and 20 steps.
   When you print the result, look for 22 words in a full run.

For the check, choose a few words from your output and put them
in a string called `phrase`. You can check for it with
`print(" " + phrase + " " in " " + " ".join(my_words) + " ")`.
If you find a match, try extending it one word at a time at
either end.

<div class="dl-world" data-world="the-time-machine">

Start with `("Time", "Traveller")`. How far can you extend the
opening of your run before it leaves Wells's text?

```python exec
id: two-words-from-your-book-1--the-time-machine
mine = await load_text("the-time-machine.txt")
start = mine.find("*** START OF")
end = mine.find("*** END OF")
my_words = mine[mine.index("\n", start):end].split()


def chain_from2(words):
    """An order-2 chain: each pair of words, and the words that followed it."""
    # Your code here.
```

```hint
The first two words in each triple give the key. What needs
to happen to the count for the third word if you see the
same triple again? The dictionary should be ready to return
after the loop.

If you're building a list called `sentence`, its current key
is `(sentence[-2], sentence[-1])`.
```

```inputs
len(my_order2)
len(my_order2[("Time", "Traveller")])
```

```solution
def chain_from2(words):
    """An order-2 chain: each pair of words, and the words that followed it."""
    chain = {}
    for w1, w2, w3 in zip(words, words[1:], words[2:]):
        chain.setdefault((w1, w2), {})
        chain[(w1, w2)][w3] = chain[(w1, w2)].get(w3, 0) + 1
    return chain


my_order2 = chain_from2(my_words)
random.seed(1)
sentence = ["Time", "Traveller"]
for _ in range(20):
    followers = my_order2[(sentence[-2], sentence[-1])]
    sentence.append(random.choices(list(followers.keys()), weights=list(followers.values()))[0])
print(" ".join(sentence))
---
There are 22,457 keys and 28 different followers of this pair.
With seed 1 the first nine words, from “Time Traveller” to
“we can”, occur together. Adding “the” breaks the match. The
pair “we can” has four different followers, so the chain had
a choice at that point.
```

</div>

<div class="dl-world" data-world="dracula">

For *Dracula*, try `("the", "Count")`. Can you find a longer
match in the middle of the output than at the start?

```python exec
id: two-words-from-your-book-1--dracula
mine = await load_text("dracula.txt")
start = mine.find("*** START OF")
end = mine.find("*** END OF")
my_words = mine[mine.index("\n", start):end].split()


def chain_from2(words):
    """An order-2 chain: each pair of words, and the words that followed it."""
    # Your code here.
```

```hint
The first two words in each triple give the key. What needs
to happen to the count for the third word if you see the
same triple again? The dictionary should be ready to return
after the loop.

If you're building a list called `sentence`, its current key
is `(sentence[-2], sentence[-1])`.
```

```inputs
len(my_order2)
len(my_order2[("the", "Count")])
```

```solution
def chain_from2(words):
    """An order-2 chain: each pair of words, and the words that followed it."""
    chain = {}
    for w1, w2, w3 in zip(words, words[1:], words[2:]):
        chain.setdefault((w1, w2), {})
        chain[(w1, w2)][w3] = chain[(w1, w2)].get(w3, 0) + 1
    return chain


my_order2 = chain_from2(my_words)
random.seed(1)
sentence = ["the", "Count"]
for _ in range(20):
    followers = my_order2[(sentence[-2], sentence[-1])]
    sentence.append(random.choices(list(followers.keys()), weights=list(followers.values()))[0])
print(" ".join(sentence))
---
The chain has 85,621 keys and 55 different followers of
“the Count”. The opening matches for five words. Starting
again at “in the limitations” gives nine consecutive words
through “He did not”.
```

</div>

<div class="dl-world" data-world="dubliners">

In *Dubliners*, try `("Mr", "Duffy")` from *A Painful Case*.
Does the match survive the end of the first sentence?

```python exec
id: two-words-from-your-book-1--dubliners
mine = await load_text("dubliners.txt")
start = mine.find("*** START OF")
end = mine.find("*** END OF")
my_words = mine[mine.index("\n", start):end].split()


def chain_from2(words):
    """An order-2 chain: each pair of words, and the words that followed it."""
    # Your code here.
```

```hint
The first two words in each triple give the key. What needs
to happen to the count for the third word if you see the
same triple again? The dictionary should be ready to return
after the loop.

If you're building a list called `sentence`, its current key
is `(sentence[-2], sentence[-1])`.
```

```inputs
len(my_order2)
len(my_order2[("Mr", "Duffy")])
```

```solution
def chain_from2(words):
    """An order-2 chain: each pair of words, and the words that followed it."""
    chain = {}
    for w1, w2, w3 in zip(words, words[1:], words[2:]):
        chain.setdefault((w1, w2), {})
        chain[(w1, w2)][w3] = chain[(w1, w2)].get(w3, 0) + 1
    return chain


my_order2 = chain_from2(my_words)
random.seed(1)
sentence = ["Mr", "Duffy"]
for _ in range(20):
    followers = my_order2[(sentence[-2], sentence[-1])]
    sentence.append(random.choices(list(followers.keys()), weights=list(followers.values()))[0])
print(" ".join(sentence))
---
There are 43,092 keys. Six different words follow “Mr Duffy”.
The opening matches Joyce for 15 words, across the full stop
after “disorder.” and on to “would have”. The loop treats the
full stop as part of a word, so it can carry on across a sentence
boundary.
```

</div>

<div class="dl-world" data-world="irish-fairy-tales">

The Fianna are Fionn's band of warriors. Starting with
`("the", "Fianna")`, look for a match that includes the
punctuation in the opening line.

```python exec
id: two-words-from-your-book-1--irish-fairy-tales
mine = await load_text("irish-fairy-tales.txt")
start = mine.find("*** START OF")
end = mine.find("*** END OF")
my_words = mine[mine.index("\n", start):end].split()


def chain_from2(words):
    """An order-2 chain: each pair of words, and the words that followed it."""
    # Your code here.
```

```hint
The first two words in each triple give the key. What needs
to happen to the count for the third word if you see the
same triple again? The dictionary should be ready to return
after the loop.

If you're building a list called `sentence`, its current key
is `(sentence[-2], sentence[-1])`.
```

```inputs
len(my_order2)
len(my_order2[("the", "Fianna")])
```

```solution
def chain_from2(words):
    """An order-2 chain: each pair of words, and the words that followed it."""
    chain = {}
    for w1, w2, w3 in zip(words, words[1:], words[2:]):
        chain.setdefault((w1, w2), {})
        chain[(w1, w2)][w3] = chain[(w1, w2)].get(w3, 0) + 1
    return chain


my_order2 = chain_from2(my_words)
random.seed(1)
sentence = ["the", "Fianna"]
for _ in range(20):
    followers = my_order2[(sentence[-2], sentence[-1])]
    sentence.append(random.choices(list(followers.keys()), weights=list(followers.values()))[0])
print(" ".join(sentence))
---
*Irish Fairy Tales* gives 40,521 keys. There are 24 different
followers of “the Fianna”. The first eight words through
“how he” match, including the full stop in `"h-Eirinn."`.
Adding “ran” takes us away from that passage.
```

</div>

<div class="dl-world" data-world="treasure-island">

For *Treasure Island*, start with `("the", "captain")`. Try
working backwards from the last word of the output. How does
the match compare with one starting at the beginning?

```python exec
id: two-words-from-your-book-1--treasure-island
mine = await load_text("treasure-island.txt")
start = mine.find("*** START OF")
end = mine.find("*** END OF")
my_words = mine[mine.index("\n", start):end].split()


def chain_from2(words):
    """An order-2 chain: each pair of words, and the words that followed it."""
    # Your code here.
```

```hint
The first two words in each triple give the key. What needs
to happen to the count for the third word if you see the
same triple again? The dictionary should be ready to return
after the loop.

If you're building a list called `sentence`, its current key
is `(sentence[-2], sentence[-1])`.
```

```inputs
len(my_order2)
len(my_order2[("the", "captain")])
```

```solution
def chain_from2(words):
    """An order-2 chain: each pair of words, and the words that followed it."""
    chain = {}
    for w1, w2, w3 in zip(words, words[1:], words[2:]):
        chain.setdefault((w1, w2), {})
        chain[(w1, w2)][w3] = chain[(w1, w2)].get(w3, 0) + 1
    return chain


my_order2 = chain_from2(my_words)
random.seed(1)
sentence = ["the", "captain"]
for _ in range(20):
    followers = my_order2[(sentence[-2], sentence[-1])]
    sentence.append(random.choices(list(followers.keys()), weights=list(followers.values()))[0])
print(" ".join(sentence))
---
The chain has 43,516 keys, with 37 different followers of
“the captain”. The first four words occur together. At the
other end, the last 12 words from `"you."` to `"not"` match.
Keeping both hyphens in `"word--no,"` matters here.
```

</div>

## Reflection

Did the stretch that sounded most like the book also give you
the longest match? A familiar turn of phrase can sound convincing
even when the rest of the line is new.

The notebook challenge gives you two more samples. You could
read them aloud or ask someone else to pick the one that sounds
more like Wells. Which words influenced the choice? The practice
page offers a way to measure the longest match in each sample.

Here the two chains take turns drawing from one random sequence.
Changing the seed lets you try another comparison. If you also
change the opening, choose a key with a follower. This loop looks
up each key directly, so a missing key raises `KeyError`.

```python challenge
import random

raw = await load_text("the-time-machine.txt")
start = raw.find("*** START OF")
end = raw.find("*** END OF")
words = raw[raw.index("\n", start):end].split()

order1 = {}
for w1, w2 in zip(words, words[1:]):
    order1.setdefault(w1, {})
    order1[w1][w2] = order1[w1].get(w2, 0) + 1

order2 = {}
for w1, w2, w3 in zip(words, words[1:], words[2:]):
    order2.setdefault((w1, w2), {})
    order2[(w1, w2)][w3] = order2[(w1, w2)].get(w3, 0) + 1

random.seed(1)                 # your seed
one = ["the"]                  # your start word
two = ["the", "Time"]          # your start pair
for _ in range(20):
    followers = order1[one[-1]]
    one.append(random.choices(list(followers.keys()), weights=list(followers.values()))[0])
    followers = order2[(two[-2], two[-1])]
    two.append(random.choices(list(followers.keys()), weights=list(followers.values()))[0])
print("A:", " ".join(one))
print("B:", " ".join(two))
```

In [Writing style: comparing two writers with Markov chains](tutorial:whose-voice-is-this)
we'll ask whether a chain can help us identify the writer of
a passage it hasn't seen before.

## Where to read more

3Blue1Brown (2024). *Large Language Models explained briefly.*
<https://www.youtube.com/watch?v=LPZh9BOjkQs>. A language model
can draw on a much longer stretch of text when choosing the next
token. A token can be part of a word.
