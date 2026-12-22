---
title: "A Markov chain from a whole book: a dictionary of dictionaries — Practice"
practice_for: a-chain-reads-a-book
year: "2026-2027"
version: 2026.12.22.1
datasets: [the-time-machine, dracula, dubliners, irish-fairy-tales, treasure-island, the-war-of-the-worlds, frankenstein, a-princess-of-mars, the-lost-world, pride-and-prejudice]
worlds:
  the-time-machine: The Time Machine, by H. G. Wells (1895), a journey to the far future.
  dracula: Dracula, by the Dublin-born writer Bram Stoker (1897), told in letters and diaries.
  dubliners: Dubliners, by James Joyce (1914), fifteen stories set in Dublin.
  irish-fairy-tales: Irish Fairy Tales, by James Stephens (1920), the old stories of Fionn and the Fianna.
  treasure-island: Treasure Island, by Robert Louis Stevenson (1883), pirates and a voyage by sea.
---

# A Markov chain from a whole book: a dictionary of dictionaries — Practice

How often does the chain have a choice? We can count the words
that have just one follower, or we can follow a run and see how
often we meet those words. Do you expect the answers to agree?

## Tools

Running this cell sets up the examples from *The Time Machine*.
It gives us the original file (`raw`), the text between the markers
(`book`), the list of words (`words`) and their chain (`next_words`).
You can start with the text, try a few runs or go straight to
**Your world** to compare books.

```python exec
id: tools-1
import random

raw = await load_text("the-time-machine.txt")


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


book = strip_gutenberg(raw)
words = book.split()
next_words = chain_from(words)
print(len(words), "words,", len(next_words), "different")
```

## Cleaning the text

**1.** How many characters did we remove from `raw` to get `book`?
Which parts of the file does that difference include?

<details class="dl-answer"><summary>answer</summary>

```python
print(len(raw) - len(book))
```

We removed 19,377 characters. They include the header, licence,
marker lines and whitespace at the ends. One closing credit
remains. You can see it with `print(book[-100:])`.

The same calculation for `dracula.txt` gives 19,318. The marker
lines let us use the same method even when the lengths differ.

</details>

**2.** In *The Time Machine*, each numbered chapter has a line
with just a Roman numeral, such as `XII`. In the contents list the
title appears on the same line as the number.

Could `count_chapters(text)` tell those lines apart? For this file,
count a line if, after trimming whitespace, it contains one or
more characters, all drawn from `IVXLC`.

```python exec
id: cleaning-the-text-1
def count_chapters(text):
    """How many lines hold nothing but a Roman numeral."""
    # Your code here.
```

```hint
`text.split("\n")` gives every line. A heading, once `.strip()` has
removed its spaces, uses only the letters in `"IVXLC"`. The test
`set(line.strip()) <= set("IVXLC")` is `True` when every letter in the
line is one of those. An empty line passes that test too, so check that
the line is not empty first.
```

```inputs
count_chapters(book)
count_chapters("I\nThe start\n\nII\nThe end")
```

```solution
def count_chapters(text):
    """How many lines hold nothing but a Roman numeral."""
    roman = set("IVXLC")
    count = 0
    for line in text.split("\n"):
        if line.strip() and set(line.strip()) <= roman:
            count += 1
    return count
---
The function counts 16 headings in the book and two in the short
example. The contents list includes other characters, and the blank
line fails the first test. A line containing just `VX` would pass.
That's a limit of our rule if we want to check whether a numeral
is valid.
```

## How many words does the chain know?

**3.** One word might be followed by the same neighbour a hundred
times. Another might have ten different neighbours. Which would
give the chain more choices?

Let's have `busiest(chain)` return the key with the most different
followers in a non-empty chain. If there's a tie, the first such
key in the dictionary will do.

```python exec
id: how-many-words-1
def busiest(chain):
    """The word with the most different words after it."""
    # Your code here.
```

```hint
`len(chain[word])` counts how many different words have followed
`word`. You could loop over the chain and keep the word with the biggest
count so far. Or `max()` can do the loop: `key=` tells it what to
compare.
```

```inputs
busiest(next_words)
len(next_words[busiest(next_words)])
busiest({"a": {"b": 1}, "b": {"a": 1, "c": 2}})
```

```solution
def busiest(chain):
    """The word with the most different words after it."""
    return max(chain, key=lambda word: len(chain[word]))
---
`"the"` has 1,162 different followers. In the smaller example
`"b"` has two followers and `"a"` has one. The function after
`key=` tells `max` how to compare words. It measures each inner
dictionary, and `max` returns the word with the largest one.
```

**4.** Which pairs turn up repeatedly without a change of
follower? In `fixed_pairs(chain, at_least)` we're looking for
keys with just one follower. The argument `at_least` sets the
minimum number of times the pair must occur. Can you return a list of `(word, follower, count)`
tuples in dictionary order?

```python exec
id: how-many-words-2
def fixed_pairs(chain, at_least):
    """Words with only one follower, seen at least at_least times."""
    # Your code here.
```

```hint
A word with exactly one follower has `len(chain[word]) == 1`. Its inner
dictionary then has one key and one value, and the value is how many
times that follower appeared.
```

```inputs
len(fixed_pairs(next_words, 5))
fixed_pairs(next_words, 9)
```

```solution
def fixed_pairs(chain, at_least):
    """Words with only one follower, seen at least at_least times."""
    found = []
    for word, followers in chain.items():
        if len(followers) == 1:
            for follower, count in followers.items():
                if count >= at_least:
                    found.append((word, follower, count))
    return found
---
Ten pairs meet the threshold of five. At nine we're left with
“sense of” (11) and “determined to” (9). That's evidence about
the text we used. If we added “sense danger”, which pair would
drop out of the list, even though its count stayed the same?
```

**5.** Starting with a word from this book, could `generate` ever
stop early because it reaches a word with no recorded follower?
The last word is worth a look. What would matter about its
earlier appearances?

<details class="dl-hint"><summary>Comparing two sets</summary>

1. `set(words)` is every distinct word in the book.
2. `set(next_words.keys())` is every word that has at least one recorded
   follower.
3. If you take one set away from the other,
   `set(words) - set(next_words.keys())`, only the words that are in the
   first set and not in the second are left.

</details>

<details class="dl-answer"><summary>answer</summary>

```python
missing = set(words) - set(next_words.keys())
print(missing)
```

`set()` is the empty set. All 6,991 distinct words have followers,
so a run starting with any of them can always take another step.

The final word, `"Wells"`, is in the closing credit. The author's
name also appears near the start, where `"Wells"` is followed by
`"CONTENTS"`. Whenever the chain reaches `"Wells"`, its next
choice is fixed.

In a different book the last word might appear only once. The
check in `generate` lets the run end there.

</details>

## Seeds and runs

**6.** Choose a word from `next_words` and try three runs of
25 words each. For instance, `print(generate("the", 24))` gives
us the starting word and 24 further choices. This time, leave
out `random.seed` and run the cell three times.

How far do the openings agree? A look at your starting word's
followers might help explain what you see.

```python exec
id: seeds-and-runs-1
```

**7.** With seed 1 and 20 steps, the run in the lesson began
“Weena was Weena would still remained one by their features”.
This time we're resetting the same seed and asking for five
steps.

```python exec
id: seeds-and-runs-2
random.seed(1)
print(generate("Weena", 5))
```

```predict
type: choice

What will the cell print?

- Weena was Weena would still remained
- Six different words from the book, starting with Weena
  - A shorter run makes fewer choices. Does the number of steps
    enter into any individual pick?
```

<details class="dl-answer"><summary>why</summary>

The first six words match. We started from the same word, reset
the seed and used the same followers in the same order with the
same weights. The loop ends sooner, after five picks.

What if you add a second `print(generate("Weena", 5))` below the
first? Both runs start at Weena, but only the first starts at
the beginning of the random sequence.

</details>

## Your world

**8.** Which words leave the chain just one possible next move?
For your book, let `share_with_one_follower(chain)` return the
fraction of keys with exactly one distinct follower.

In the small comparison case, `"a"` leads only to `"b"` and `"b"`
leads to two different words. If we saw the pair “a b” another
hundred times, would the fraction of keys change?

To go further, you could count how often those keys start a pair
in the text. If `followers` is an inner dictionary with just one
entry, `sum(followers.values())` tells us how many pairs that key
contributes. Each occurrence counts this time.

<div class="dl-world" data-world="the-time-machine">

```python exec
id: your-world-1--the-time-machine
mine = await load_text("the-time-machine.txt")
my_chain = chain_from(strip_gutenberg(mine).split())


def share_with_one_follower(chain):
    """The share of words in the chain with exactly one follower."""
    # Your code here.
```

```hint
Count the words where `len(chain[word]) == 1`, then divide by
`len(chain)`.
```

```inputs
round(share_with_one_follower(my_chain), 3)
share_with_one_follower({"a": {"b": 1}, "b": {"a": 2, "c": 1}})
```

```solution
def share_with_one_follower(chain):
    """The share of words in the chain with exactly one follower."""
    one = [word for word in chain if len(chain[word]) == 1]
    return len(one) / len(chain)
---
In *The Time Machine*, 4,652 of the 6,991 keys have a single
follower, giving `0.665` to three decimal places.

Those keys start 4,931 of the 32,466 pairs in the text, about 15.2%.
A frequent word with many followers counts once among the keys
but can start hundreds of pairs. In the small example the share
stays at `0.5` however often we repeat “a b”.
```

</div>

<div class="dl-world" data-world="dracula">

```python exec
id: your-world-1--dracula
mine = await load_text("dracula.txt")
my_chain = chain_from(strip_gutenberg(mine).split())


def share_with_one_follower(chain):
    """The share of words in the chain with exactly one follower."""
    # Your code here.
```

```hint
Count the words where `len(chain[word]) == 1`, then divide by
`len(chain)`.
```

```inputs
round(share_with_one_follower(my_chain), 3)
share_with_one_follower({"a": {"b": 1}, "b": {"a": 2, "c": 1}})
```

```solution
def share_with_one_follower(chain):
    """The share of words in the chain with exactly one follower."""
    one = [word for word in chain if len(chain[word]) == 1]
    return len(one) / len(chain)
---
In *Dracula*, the fraction is 11,353 out of 18,462, or `0.615`
rounded to three places.

Those keys account for just 11,908 of the 161,320 steps from one word to the next in the book.
A frequent word with many followers counts once among the keys
but can start hundreds of pairs. In the small example the share
stays at `0.5` however often we repeat “a b”.
```

</div>

<div class="dl-world" data-world="dubliners">

```python exec
id: your-world-1--dubliners
mine = await load_text("dubliners.txt")
my_chain = chain_from(strip_gutenberg(mine).split())


def share_with_one_follower(chain):
    """The share of words in the chain with exactly one follower."""
    # Your code here.
```

```hint
Count the words where `len(chain[word]) == 1`, then divide by
`len(chain)`.
```

```inputs
round(share_with_one_follower(my_chain), 3)
share_with_one_follower({"a": {"b": 1}, "b": {"a": 2, "c": 1}})
```

```solution
def share_with_one_follower(chain):
    """The share of words in the chain with exactly one follower."""
    one = [word for word in chain if len(chain[word]) == 1]
    return len(one) / len(chain)
---
For *Dubliners*, 7,775 of the 11,949 keys have one follower.
The fraction rounds to `0.651`.

Across all fifteen stories, those keys start 8,229 of the 67,558 pairs.
A frequent word with many followers counts once among the keys
but can start hundreds of pairs. In the small example the share
stays at `0.5` however often we repeat “a b”.
```

</div>

<div class="dl-world" data-world="irish-fairy-tales">

```python exec
id: your-world-1--irish-fairy-tales
mine = await load_text("irish-fairy-tales.txt")
my_chain = chain_from(strip_gutenberg(mine).split())


def share_with_one_follower(chain):
    """The share of words in the chain with exactly one follower."""
    # Your code here.
```

```hint
Count the words where `len(chain[word]) == 1`, then divide by
`len(chain)`.
```

```inputs
round(share_with_one_follower(my_chain), 3)
share_with_one_follower({"a": {"b": 1}, "b": {"a": 2, "c": 1}})
```

```solution
def share_with_one_follower(chain):
    """The share of words in the chain with exactly one follower."""
    one = [word for word in chain if len(chain[word]) == 1]
    return len(one) / len(chain)
---
In *Irish Fairy Tales*, 6,499 out of 10,417 gives `0.624`
to three decimal places.

Counting each appearance instead, these keys start 6,870 of the 66,088 pairs.
A frequent word with many followers counts once among the keys
but can start hundreds of pairs. In the small example the share
stays at `0.5` however often we repeat “a b”.
```

</div>

<div class="dl-world" data-world="treasure-island">

```python exec
id: your-world-1--treasure-island
mine = await load_text("treasure-island.txt")
my_chain = chain_from(strip_gutenberg(mine).split())


def share_with_one_follower(chain):
    """The share of words in the chain with exactly one follower."""
    # Your code here.
```

```hint
Count the words where `len(chain[word]) == 1`, then divide by
`len(chain)`.
```

```inputs
round(share_with_one_follower(my_chain), 3)
share_with_one_follower({"a": {"b": 1}, "b": {"a": 2, "c": 1}})
```

```solution
def share_with_one_follower(chain):
    """The share of words in the chain with exactly one follower."""
    one = [word for word in chain if len(chain[word]) == 1]
    return len(one) / len(chain)
---
In *Treasure Island*, 7,250 keys have just one follower.
Dividing by 11,318 gives `0.641` to three decimal places.

Those keys start 7,596 of the 68,636 pairs in the book.
A frequent word with many followers counts once among the keys
but can start hundreds of pairs. In the small example the share
stays at `0.5` however often we repeat “a b”.
```

</div>

**9.** Choose a second book to compare with yours. If you're
curious about the stopping rule in question 5, *The Lost World*
makes an interesting test.

- *The Time Machine*, `the-time-machine.txt`
- *Dracula*, `dracula.txt`
- *Dubliners*, `dubliners.txt`
- *Irish Fairy Tales*, `irish-fairy-tales.txt`
- *Treasure Island*, `treasure-island.txt`
- *The War of the Worlds*, `the-war-of-the-worlds.txt`
- *Frankenstein*, `frankenstein.txt`
- *A Princess of Mars*, `a-princess-of-mars.txt`
- *The Lost World*, `the-lost-world.txt`
- *Pride and Prejudice*, `pride-and-prejudice.txt`

Using the same way of splitting the text, build a second chain.
Which book has the larger share of keys with one follower?

You can also revisit a run from question 6. For each step, mark
whether the word you left had only one follower in `next_words`.
Out of the 24 steps, how many gave the chain just one option?
Compare that fraction with the share of keys for *The Time Machine*.

```python exec
id: your-world-2
```

<details class="dl-hint"><summary>Building and checking the second chain</summary>

1. `raw2 = await load_text("frankenstein.txt")` loads one option.
2. `words2 = strip_gutenberg(raw2).split()` keeps the word list
   available for a separate check.
3. After `chain2 = chain_from(words2)`, you can use your function
   from question 8 or count the keys with one follower yourself.

For *The Lost World*, `set(words2) - set(chain2)` leaves `"Doyle"`.
There are 13,022 distinct words but only 13,021 keys. A full grid
would need a column for `"Doyle"` because it can still come
second in a pair.

</details>

## From earlier

**10.** In [Words that follow words](tutorial:where-chains-lead#words-that-follow-words)
we turned counts into probabilities one row at a time. Here
one inner dictionary gives us the counts after a particular word.

Can you write `as_probabilities(followers)` to return a new
dictionary with each count divided by the total? The examples
all have a positive total.

```python exec
id: from-earlier-1
def as_probabilities(followers):
    """Each follower's count, divided by the total of all the counts."""
    # Your code here.
```

```hint
`sum(followers.values())` is the total. Then make a new dictionary with
the same keys, and each count divided by that total.
```

```inputs
as_probabilities({"cat": 1, "mat": 3})
round(as_probabilities(next_words["Weena"])["was"], 3)
round(sum(as_probabilities(next_words["the"]).values()), 6)
```

```solution
def as_probabilities(followers):
    """Each follower's count, divided by the total of all the counts."""
    total = sum(followers.values())
    return {word: count / total for word, count in followers.items()}
---
For `"cat"` and `"mat"` the counts 1 and 3 give probabilities
0.25 and 0.75. After `"Weena"`, four of the 24 pairs continue
with `"was"`, giving about 0.167. The probabilities after
`"the"` add up to 1 after rounding.

Dividing every weight by the same positive number leaves the
relative chances unchanged. That's why `random.choices` can use
the original counts.
```

**11.** In [Dictionaries: looking things up by name](tutorial:looking-things-up-by-name)
we saw how `get` can supply a value for a missing key. The loop
below uses square brackets instead. Before running it, follow
the first pair, “the cat”. Which key already exists when Python
tries to add 1?

```python exec
id: from-earlier-2
chain = {}
for word, next_word in zip(["the", "cat", "sat"], ["cat", "sat", "on"]):
    chain.setdefault(word, {})
    chain[word][next_word] = chain[word][next_word] + 1
print(chain)
```

<details class="dl-answer"><summary>answer</summary>

After `setdefault`, `chain` holds `{"the": {}}`. Python needs
the old count before it can add 1. Looking up `"cat"` in the
empty dictionary raises `KeyError: 'cat'`, so the final
`print` never runs.

You can test a repair by replacing the lookup on the right of
`=` with `chain[word].get(next_word, 0)`. The first count for
each pair should now be 1.

</details>
