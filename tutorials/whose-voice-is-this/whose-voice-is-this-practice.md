---
title: "Writing style: comparing two writers with Markov chains — Practice"
practice_for: whose-voice-is-this
year: "2026-2027"
version: 2026.12.22.1
datasets: [democracy-and-education, the-montessori-method, dracula, frankenstein, treasure-island, the-lost-world]
worlds:
  dewey-and-montessori: John Dewey and Maria Montessori, two writers on education, from the same few years.
  stoker-and-shelley: Bram Stoker's Dracula (1897) and Mary Shelley's Frankenstein (first published 1818), two tales of horror.
  stevenson-and-doyle: Robert Louis Stevenson's Treasure Island (1883) and Arthur Conan Doyle's The Lost World (1912), two adventures.
---

# Writing style: comparing two writers with Markov chains — Practice

One chain recognises more pairs in a passage. The other gives
it a higher score. How could both be true?

We'll try two ways of comparing books and see what happens
when we change what we count.

## Tools

Running this cell sets up the examples from Dewey and Montessori.
When it prints `ready`, you have two sets of chains.

- The names ending in `_chain` use the whole texts. We'll use
  them to explore the words that follow `"child"`.
- The names ending in `_train` use only the first 90% of each
  text. We'll use them with `score` to test passages from the
  remaining words, saved in the `_held` lists.

```python exec
id: tools-1
import random

dewey_raw = await load_text("democracy-and-education.txt")
dewey_marker = "EDUCATION AS A NECESSITY OF LIFE"
dewey_first = dewey_raw.find(dewey_marker)
dewey_second = dewey_raw.find(dewey_marker, dewey_first + 1)
dewey_end = dewey_raw.find("INDEX")
dewey_book = dewey_raw[dewey_second:dewey_end].strip()


def clean_scan(text):
    """Remove blank lines and page headers, then join words split at a line end."""
    kept = []
    for line in text.split("\n"):
        words = line.split()
        if not words:
            continue
        if len(words) <= 8 and (words[0].isdigit() or words[-1].isdigit()):
            continue
        kept.append(line.strip())
    return "\n".join(kept).replace("-\n", "")


dewey_book = clean_scan(dewey_book)

montessori_raw = await load_text("the-montessori-method.txt")
montessori_marker = "A CRITICAL CONSIDERATION OF THE NEW PEDAGOGY IN ITS RELATION TO"
montessori_first = montessori_raw.find(montessori_marker)
montessori_second = montessori_raw.find(montessori_marker, montessori_first + 1)
montessori_book = montessori_raw[montessori_second:].strip()


def build_chain(book_text):
    words = book_text.split()
    chain = {}
    for word, next_word in zip(words, words[1:]):
        chain.setdefault(word, {})
        chain[word][next_word] = chain[word].get(next_word, 0) + 1
    return chain


def generate(chain, start_word, steps):
    result = [start_word]
    current = start_word
    for _ in range(steps):
        if current not in chain:
            break
        candidates = chain[current]
        current = random.choices(list(candidates.keys()), weights=list(candidates.values()))[0]
        result.append(current)
    return " ".join(result)


def score(chain, passage):
    """The average probability the chain gives each next word in the passage."""
    probabilities = []
    for word, next_word in zip(passage, passage[1:]):
        followers = chain.get(word, {})
        if next_word in followers:
            probabilities.append(followers[next_word] / sum(followers.values()))
        else:
            probabilities.append(0)
    return sum(probabilities) / len(probabilities)


dewey_chain = build_chain(dewey_book)
montessori_chain = build_chain(montessori_book)

dewey_words = dewey_book.split()
montessori_words = montessori_book.split()
dewey_cut = int(len(dewey_words) * 0.9)
montessori_cut = int(len(montessori_words) * 0.9)
dewey_train = build_chain(" ".join(dewey_words[:dewey_cut]))
montessori_train = build_chain(" ".join(montessori_words[:montessori_cut]))
dewey_held = dewey_words[dewey_cut:]
montessori_held = montessori_words[montessori_cut:]
print("ready")
```

## Comparing one word

**1.** Imagine four pairs beginning with “a”. Three continue
with “b” and one with “c”. We have two different followers
in four pairs, giving a ratio of 2/4.

Can you write `variety(chain, word)` to return that ratio for
any key in one of our chains? Let's try it with `"child"`.
The two texts give us 53 and 604 pairs starting with that word.

```python exec
id: comparing-one-word-1
def variety(chain, word):
    """Different followers of word, per use of word."""
    # Your code here.
```

```hint
`len(chain[word])` counts the different followers.
`sum(chain[word].values())` counts all the pairs starting with that key.
```

```inputs
round(variety(dewey_chain, "child"), 2)
round(variety(montessori_chain, "child"), 2)
variety({"a": {"b": 3, "c": 1}}, "a")
```

```solution
def variety(chain, word):
    """Different followers of word, per use of word."""
    return len(chain[word]) / sum(chain[word].values())
---
In Dewey's text, 38 different followers in 53 pairs give
about 0.72. In Montessori's, 230 in 604 give about 0.38.
Montessori's text has more different followers and a smaller
ratio. How might the number of examples affect the result?
```

**2.** How could we give both texts the same number of chances
to show us a new follower? The cell in question 1 is available
if you'd like to try an approach before opening the answer.

<details class="dl-answer"><summary>Sampling the same number of pairs</summary>

Let's take 53 of the 604 Montessori examples at random, matching
the number we have for Dewey. In `uses`, a word that followed
`"child"` 50 times gets 50 entries. `random.sample` picks 53
entries without replacement, so the same word can still come
up several times.

Repeating the sample 1,000 times lets us see what we get on
average.

```python
random.seed(1)
uses = []
for follower, count in montessori_chain["child"].items():
    uses = uses + [follower] * count

counts = [len(set(random.sample(uses, 53))) for _ in range(1000)]
print(sum(counts) / len(counts))
```

With seed 1 the mean is 37.47 different followers. That's
close to Dewey's 38. Matching the number of examples changes
the comparison, but two lists of similar length could still
contain quite different words.

Let's go back to both full texts to see which words turn up
most often.

```python
print(sorted(montessori_chain["child"].items(), key=lambda kv: -kv[1])[:3])
print(sorted(dewey_chain["child"].items(), key=lambda kv: -kv[1])[:3])
```

In Montessori's text, `"to"`, `"is"` and `"who"` follow
`"child"` 50, 42 and 32 times. In Dewey's, `"and"` and `"is"`
tie at five, followed by `"has"` at four. To compare how often
`"is"` comes next, we'd compare 42 out of 604 with 5 out of 53.

</details>

## Comparing the whole vocabulary

**3.** How many keys do the two chains share? Let
`overlap(chain_a, chain_b)` return three counts in order.
First count the shared keys, then the keys only in
`chain_a` and finally those only in `chain_b`.

```python exec
id: comparing-the-whole-vocabulary-1
def overlap(chain_a, chain_b):
    """How many keys are shared, only in chain_a, and only in chain_b."""
    # Your code here.
```

```hint
`set(chain_a)` is the set of its keys. `&` between two sets keeps what
they share, and `-` keeps what is only in the set on the left.
```

```inputs
overlap(dewey_chain, montessori_chain)
overlap({"a": {}, "b": {}}, {"b": {}, "c": {}})
```

```solution
def overlap(chain_a, chain_b):
    """How many keys are shared, only in chain_a, and only in chain_b."""
    a = set(chain_a)
    b = set(chain_b)
    return len(a & b), len(a - b), len(b - a)
---
The result is `(5099, 9284, 9294)`. There are 5,099 shared
keys. A frequent word like `"the"` counts once, just like
a word that turns up only once with a follower.

`split()` separates words at whitespace. It keeps punctuation
and capitals, so `"child"` and `"child,"` can appear in
different parts of this comparison. A key found in one chain
alone may tell us something about how the file was prepared.
```

**4.** Choose a shared key, perhaps `"child"` or `"life"`.
You could print `generate(dewey_chain, "child", 20)` and the
same call with `montessori_chain`. Each chain starts with your
word and can add up to 20 more.

Pick a difference between the two lines. Does it persist if
you run the cell again?

```python exec
id: comparing-the-whole-vocabulary-2
```

## Whose passage is it?

**5.** Here's a passage from Dewey's held-back text. After
reading it, pick a pair you think might favour one chain.
Let's see which chain scores higher overall and how much
your pair contributes.

```python exec
id: whose-passage-is-it-1
passage = dewey_held[2600:2700]
print(" ".join(passage))
print("Dewey's chain:", round(score(dewey_train, passage), 3))
print("Montessori's chain:", round(score(montessori_train, passage), 3))
```

<details class="dl-hint"><summary>Tracing the difference</summary>

For each neighbouring pair, compare the two contributions
that go into `score`. You can borrow the loop from Tools.
Which pairs give Montessori's chain an advantage of more
than 0.3?

</details>

<details class="dl-answer"><summary>answer</summary>

```python
for word, next_word in zip(passage, passage[1:]):
    d = dewey_train.get(word, {})
    m = montessori_train.get(word, {})
    p_d = d.get(next_word, 0) / sum(d.values()) if d else 0
    p_m = m.get(next_word, 0) / sum(m.values()) if m else 0
    if p_m - p_d > 0.3:
        print(word, next_word, round(p_d, 3), round(p_m, 3))
```

The scores are 0.032 for Dewey and 0.048 for Montessori.
Three pairs stand out in the training counts.

| Pair | Dewey | Montessori |
|---|---|---|
| dwelt in | 0 out of 2 | 1 out of 1 |
| activity of | 9 out of 150 | 8 out of 19 |
| gained through | 0 out of 15 | 1 out of 3 |

For example, after `"dwelt"` the Montessori chain gives
`"in"` a probability of 1, based on a single
example. The eight occurrences of “activity of” contribute
less because there were 19 chances to see that pair.

If we leave those three contributions out of both averages,
the other 96 pairs give Dewey about 0.033 and Montessori
0.031. The ranking changes. That's a reason to inspect the
counts behind a score.

</details>

**6.** The first 100 words of `dewey_held` score about
0.066 under `dewey_train`. The next cell uses the first 100
words of the book, which helped build that chain. We can
compare the two scores, then consider what would make a fair
test.

```python exec
id: whose-passage-is-it-2
print(score(dewey_train, dewey_words[:100]) > 0.066)
```

```predict
type: choice

What will the cell print?

- True
- False
  - A passage from the start of the book might be no more typical of
    Dewey than one from the end.
```

<details class="dl-answer"><summary>why</summary>

The cell prints `True`. The opening scores about 0.232.
Every pair in it contributed to the training counts. Testing
on that opening would give us little evidence about how the
chain handles a new passage.

It doesn't follow that every training passage scores higher.
You could compare `dewey_words[97400:97500]` with
`dewey_held[5200:5300]` using `score(dewey_train, ...)`.
This time the held-back passage scores higher, about 0.111
against 0.097.

</details>

## Your world

**7.** Let's count matches instead of averaging probabilities.
Can you write `share_seen(chain, passage)` to return the fraction
of neighbouring pairs in the passage that appear in the chain?

Count each position, including repeats. In “a b a b” there are
three pairs. If only “a b” is in the chain, the share is 2/3.
Use a list of at least two words.

The comparison uses each held-back list as one long passage.
For a shorter test, save the slice below as `passage` and
try both functions with each chain. Does the chain that
recognises more pairs also give the passage a higher score?

<div class="dl-world" data-world="dewey-and-montessori">
For the shorter comparison, revisit `dewey_held[2600:2700]`
from question 5. For example, `print(share_seen(dewey_train, passage))`
gives you one of the four results. How does it compare with
`share_seen(montessori_train, passage)`?

```python exec
id: your-world-1--dewey-and-montessori
def share_seen(chain, passage):
    """The share of the passage's pairs of words that the chain has seen."""
    # Your code here.
```

```hint
Loop over `zip(passage, passage[1:])` as `score()` does. A pair has
been seen when `word in chain` and `next_word in chain[word]`. Count
those, and divide by the number of pairs.
```

```inputs
round(share_seen(dewey_train, dewey_held), 3)
round(share_seen(montessori_train, dewey_held), 3)
round(share_seen(montessori_train, montessori_held), 3)
round(share_seen(dewey_train, montessori_held), 3)
```

```solution
def share_seen(chain, passage):
    """The share of the passage's pairs of words that the chain has seen."""
    seen = 0
    pairs = 0
    for word, next_word in zip(passage, passage[1:]):
        pairs += 1
        if word in chain and next_word in chain[word]:
            seen += 1
    return seen / pairs
---
For Dewey's held-back text the shares are 0.556 with Dewey's
chain and 0.377 with Montessori's. For Montessori's text
they're 0.489 with Montessori's and 0.422 with Dewey's.

In the shorter passage, Dewey's chain recognises 37 of the
99 pairs and Montessori's recognises 30. Yet Montessori's
score is higher, 0.048 against 0.032. For Montessori's chain,
“dwelt in” counts as one match, just like any other. In the
score it contributes the maximum possible value of 1.
```

</div>

<div class="dl-world" data-world="stoker-and-shelley">
The cell sets up *Dracula* and *Frankenstein*. For the shorter
test, try `shelley_held[2500:2600]` with `shelley_train` and
`stoker_train`. Compare the results of `share_seen` with
those of `score`.

```python exec
id: your-world-1--stoker-and-shelley
def words_of(raw):
    """The words between the START OF and END OF marker lines."""
    start = raw.find("*** START OF")
    end = raw.find("*** END OF")
    return raw[raw.index("\n", start):end].split()


stoker_words = words_of(await load_text("dracula.txt"))
shelley_words = words_of(await load_text("frankenstein.txt"))
stoker_cut = int(len(stoker_words) * 0.9)
shelley_cut = int(len(shelley_words) * 0.9)
stoker_train = build_chain(" ".join(stoker_words[:stoker_cut]))
shelley_train = build_chain(" ".join(shelley_words[:shelley_cut]))
stoker_held = stoker_words[stoker_cut:]
shelley_held = shelley_words[shelley_cut:]


def share_seen(chain, passage):
    """The share of the passage's pairs of words that the chain has seen."""
    # Your code here.
```

```hint
Loop over `zip(passage, passage[1:])` as `score()` does. A pair has
been seen when `word in chain` and `next_word in chain[word]`. Count
those, and divide by the number of pairs.
```

```inputs
round(share_seen(stoker_train, stoker_held), 3)
round(share_seen(shelley_train, stoker_held), 3)
round(share_seen(shelley_train, shelley_held), 3)
round(share_seen(stoker_train, shelley_held), 3)
```

```solution
def share_seen(chain, passage):
    """The share of the passage's pairs of words that the chain has seen."""
    seen = 0
    pairs = 0
    for word, next_word in zip(passage, passage[1:]):
        pairs += 1
        if word in chain and next_word in chain[word]:
            seen += 1
    return seen / pairs
---
For *Dracula*, the shares are 0.527 with Stoker's chain and
0.347 with Shelley's. For *Frankenstein* they're 0.434 with
Shelley's and 0.388 with Stoker's.

In the shorter passage from *Frankenstein*, Stoker's chain
recognises 50 pairs and Shelley's recognises 45. Shelley's
chain still gives the higher score, 0.052 against 0.045.
Its matches contribute more on average.
```

</div>

<div class="dl-world" data-world="stevenson-and-doyle">
For *Treasure Island* and *The Lost World*, try the opening
100 words of Stevenson's held-back text, `stevenson_held[:100]`.
Compare `share_seen` and `score` using `stevenson_train` and
`doyle_train`.

```python exec
id: your-world-1--stevenson-and-doyle
def words_of(raw):
    """The words between the START OF and END OF marker lines."""
    start = raw.find("*** START OF")
    end = raw.find("*** END OF")
    return raw[raw.index("\n", start):end].split()


stevenson_words = words_of(await load_text("treasure-island.txt"))
doyle_words = words_of(await load_text("the-lost-world.txt"))
stevenson_cut = int(len(stevenson_words) * 0.9)
doyle_cut = int(len(doyle_words) * 0.9)
stevenson_train = build_chain(" ".join(stevenson_words[:stevenson_cut]))
doyle_train = build_chain(" ".join(doyle_words[:doyle_cut]))
stevenson_held = stevenson_words[stevenson_cut:]
doyle_held = doyle_words[doyle_cut:]


def share_seen(chain, passage):
    """The share of the passage's pairs of words that the chain has seen."""
    # Your code here.
```

```hint
Loop over `zip(passage, passage[1:])` as `score()` does. A pair has
been seen when `word in chain` and `next_word in chain[word]`. Count
those, and divide by the number of pairs.
```

```inputs
round(share_seen(stevenson_train, stevenson_held), 3)
round(share_seen(doyle_train, stevenson_held), 3)
round(share_seen(doyle_train, doyle_held), 3)
round(share_seen(stevenson_train, doyle_held), 3)
```

```solution
def share_seen(chain, passage):
    """The share of the passage's pairs of words that the chain has seen."""
    seen = 0
    pairs = 0
    for word, next_word in zip(passage, passage[1:]):
        pairs += 1
        if word in chain and next_word in chain[word]:
            seen += 1
    return seen / pairs
---
For *Treasure Island*, the shares are 0.422 with Stevenson's
chain and 0.344 with Doyle's. For *The Lost World* they're
0.424 with Doyle's and 0.323 with Stevenson's.

In the shorter passage Doyle's chain recognises 41 pairs,
just one more than Stevenson's. The scores go the other way,
0.062 for Stevenson and 0.058 for Doyle. A pair that occurred
once and a pair that occurred often each add one to the
match count. Their contributions to the score can differ.
```

</div>


## From earlier

**8.** In [Repeating steps with loops](tutorial:repeating-yourself)
we used `range` to choose the values a loop visits. Here we're
looking for starting positions that leave room for a full
100-word passage in a list of 250 words.

```python exec
id: from-earlier-1
print(list(range(0, 250 - 100 + 1, 100)))
```

```predict
type: choice

What will the cell print?

- `[0, 100]`
- `[0, 100, 200]`
  - The list has 250 words, and 200 is less than 250.
```

<details class="dl-answer"><summary>why</summary>

`range` stops before 151, so we get `[0, 100]`. A block
starting at 200 would have just 50 words.

To see why the code adds 1, you could change 250 to 300 and
compare the result with and without the `+ 1`. Which version
keeps all three complete blocks?

</details>
