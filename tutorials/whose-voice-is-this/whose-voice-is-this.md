---
title: "Writing style: comparing two writers with Markov chains"
year: "2026-2027"
version: 2026.12.22.1
datasets: [democracy-and-education, the-montessori-method, dracula, frankenstein, treasure-island, the-lost-world]
covers:
  cleaning-two-different-books:
    touches: [CMPS-LO1]
  two-writers-two-chains:
    covers: [CMPS-LO4]
  investigating-the-difference:
    touches: [CMPS-LO2]
  whose-passage-is-it:
    covers: [CMPS-LO6]
worlds:
  dewey-and-montessori: John Dewey and Maria Montessori, two writers on education, from the same few years.
  stoker-and-shelley: Bram Stoker's Dracula (1897) and Mary Shelley's Frankenstein (first published 1818), two tales of horror.
  stevenson-and-doyle: Robert Louis Stevenson's Treasure Island (1883) and Arthur Conan Doyle's The Lost World (1912), two adventures.
---

# Writing style: comparing two writers with Markov chains

What might come after “education”? Two possibilities are
“education is” and “education of”. Could small differences like
these help us tell which of two books a passage came from?

We'll compare John Dewey's *Democracy and Education* (1916) with
*The Montessori Method*. Maria Montessori wrote in Italian.
We're reading Anne E. George's English translation from 1912,
so the wording we count reflects a translator's choices too.

We'll use a Markov chain to count word pairs in each text.
Then we'll set aside the end of each book and build fresh
chains to test on those passages. You can also try the test
with horror stories or adventure novels.

## Cleaning two different books

In [A Markov chain from a whole book](tutorial:a-chain-reads-a-book)
we used Project Gutenberg markers to find the text. These files
have no `*** START OF` line. Let's look at the first 400 characters
of Dewey's file and decide where we want to start counting.

```python exec
id: cleaning-two-different-books-1
dewey_raw = await load_text("democracy-and-education.txt")
print(dewey_raw[:400])
```

The scan starts with a publisher's list of books. Even searching
for the title of Chapter I takes us to the contents page first.
We want the second occurrence, where the chapter itself begins.

```python exec
id: cleaning-two-different-books-2
marker = "EDUCATION AS A NECESSITY OF LIFE"
first = dewey_raw.find(marker)
second = dewey_raw.find(marker, first + 1)
dewey_end = dewey_raw.find("INDEX")
dewey_book = dewey_raw[second:dewey_end].strip()
print(len(dewey_book.split()), "words of real Dewey")
```

The output calls these “words of real Dewey”. To check what
we've actually kept, you could add `print(dewey_book[:200])`
and `print(dewey_book[-200:])`. What would a check at the two
ends miss?

<details class="dl-answer"><summary>What each line does</summary>

1. `find` gives the position of the first character of a match.
   Here the first match is in the contents.
2. `first + 1` starts the next search one character further on.
   That rules out the first match and finds the chapter heading.
3. `dewey_raw.find("INDEX")` locates the start of the index.
4. The slice includes the chapter heading and stops just before
   `INDEX`. We use `strip()` to remove whitespace at the ends.

</details>

Here's a sentence that crosses a page break. As you read it,
see if you can put the interrupted word back together.

```python exec
id: cleaning-two-different-books-scan-1
where = dewey_book.find("assimilate, imaginatively")
print(dewey_book[where:where + 160])
```

Between `some-` and `thing` sits a **running header**, the title
and page number printed at the top of a page. A chain built from
this scan would record “some- Education” as a pair.

How often might this happen? Let's count the pieces of text
ending in a hyphen. This gives us places to investigate.

```python exec
id: cleaning-two-different-books-scan-2
split_words = [word for word in dewey_book.split() if word.endswith("-")]
print(len(split_words), "words end in a hyphen")
print(split_words[:10])
```

There are 2,119 such pieces. Some may already be complete words.
Here's one rule to try. First we skip blank lines and short lines
that start or end with a number. Then we join the remaining lines
where a hyphen comes just before a line break.

Why might the order of those two steps matter for `some-` and
`thing`?

```python exec
id: cleaning-two-different-books-scan-3
def clean_scan(text):
    """Remove blank lines and page headers, then join words split at a line end."""
    kept = []
    for line in text.split("\n"):
        words = line.split()
        if not words:
            continue    # a blank line
        if len(words) <= 8 and (words[0].isdigit() or words[-1].isdigit()):
            continue    # a header: a short line that starts or ends with a page number
        kept.append(line.strip())
    return "\n".join(kept).replace("-\n", "")


dewey_book = clean_scan(dewey_book)
print(len(dewey_book.split()), "words of real Dewey")
print(len([word for word in dewey_book.split() if word.endswith("-")]), "words still end in a hyphen")
```

The count falls to 24. To check a repair, you can rerun the
cell that starts with `where = dewey_book.find(...)`. This time
we get `something`.

The rule could also drop a short line that happens to end in
a year, or remove a hyphen we want to keep. A smaller count
alone can't tell us how many repairs were right.

### Your turn

In *The Montessori Method*, the opening words of Chapter I
also appear in the contents. The cell supplies those words
as `marker2`. Can you save the text from its second occurrence
to the end of the file as `montessori_book`?

This file finishes with “THE END”. You can check the first
few words and the length against the solution.

```python exec
id: cleaning-two-different-books-3
montessori_raw = await load_text("the-montessori-method.txt")
marker2 = "A CRITICAL CONSIDERATION OF THE NEW PEDAGOGY IN ITS RELATION TO"
# Your code here.
```

```hint
Once you've found the first position, where could the next
search begin? A slice with nothing after the colon keeps
everything from its starting position to the end.
```

```inputs
montessori_book[:40]
len(montessori_book.split())
```

```solution
montessori_raw = await load_text("the-montessori-method.txt")
marker2 = "A CRITICAL CONSIDERATION OF THE NEW PEDAGOGY IN ITS RELATION TO"
first2 = montessori_raw.find(marker2)
second2 = montessori_raw.find(marker2, first2 + 1)
montessori_book = montessori_raw[second2:].strip()
---
The first 40 characters begin with the chapter heading. Splitting
the slice at whitespace gives 108,800 words, including “THE END”.
```

## Two writers, two chains

This cell repeats the Montessori slice so we can carry on with
the same text. It uses the cleaned `dewey_book` from above, so
the scan cleaning cell needs to have run too.

`build_chain` counts neighbouring pairs. Looking up the first
word gives us a dictionary of the words that followed it and
their counts. We'll use the whole texts for this first comparison.

```python exec
id: two-writers-two-chains-1
montessori_raw = await load_text("the-montessori-method.txt")
marker2 = "A CRITICAL CONSIDERATION OF THE NEW PEDAGOGY IN ITS RELATION TO"
first2 = montessori_raw.find(marker2)
second2 = montessori_raw.find(marker2, first2 + 1)
montessori_book = montessori_raw[second2:].strip()

def build_chain(book_text):
    words = book_text.split()
    chain = {}
    for word, next_word in zip(words, words[1:]):
        chain.setdefault(word, {})
        chain[word][next_word] = chain[word].get(next_word, 0) + 1
    return chain

dewey_chain = build_chain(dewey_book)
montessori_chain = build_chain(montessori_book)

print(len(dewey_chain), "distinct words in Dewey's chain")
print(len(montessori_chain), "distinct words in Montessori's chain")
```

The numbers printed are counts of dictionary keys. A word needs
a follower to become a key. For instance, `"END"` occurs only at
the very end of Montessori's text, so there's no entry for it.

Let's start both chains with `"education"`. Each step picks a
follower, giving more weight to words that followed more often.
The first argument to `generate` selects the chain.

```python exec
id: two-writers-two-chains-2
import random

random.seed(1)    # change the 1 to any other number for a different run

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

print("Dewey:", generate(dewey_chain, "education", 20))
print("Montessori:", generate(montessori_chain, "education", 20))
```

The seed is set once for the two calls. Running the cell again
repeats both lines. Changing the seed lets us see which patterns
persist across several runs.

### Your turn

You could start with `"child"`, `"life"` or a word of your own.
Try the same starting word in both calls and print the results.
With 20 steps, each line can have up to 21 words including the
one you supplied. Pick a difference you'd like to check against
the books.

```python exec
id: two-writers-two-chains-3
hint: Both chains have an entry for "child". If you try another word and get just that word back, check the spelling and capital letters against the keys in the chain.
```

## Investigating the difference

A few generated lines can give us an idea to test. Let's go
back to the counts and see which words most often follow
`"education"` in each text.

```python exec
id: investigating-the-difference-1
dewey_after = sorted(dewey_chain["education"].items(), key=lambda kv: -kv[1])[:5]
montessori_after = sorted(montessori_chain["education"].items(), key=lambda kv: -kv[1])[:5]
print("Dewey, most common words after 'education':", dewey_after)
print("Montessori, most common words after 'education':", montessori_after)
```

Which followers appear on both lists? If you want to see more
of the pattern, try changing both slices from `[:5]` to `[:10]`.

<details class="dl-answer"><summary>How the cell finds the most common words</summary>

- `.items()` gives each follower with its count, as a pair such as
  `("is", 58)`.
- `sorted(..., key=...)` puts the pairs in order. `key=` says what to
  sort them by.
- `lambda kv: -kv[1]` is a small function written in one line. It takes
  a pair `kv` and returns its count, `kv[1]`, with a minus sign. The
  minus sign puts the biggest count first.
- `[:5]` keeps the first five. `[:10]` keeps ten.

</details>

The most frequent follower in Dewey's text is `"is"`. In the
translation of Montessori it's `"of"`. The two texts give us
different numbers of examples, so let's compare like with like.

| After `"education"` | Dewey | Montessori |
|---|---|---|
| `"is"` | 58 out of 301 | 8 out of 133 |
| `"of"` | 13 out of 301 | 68 out of 133 |

For example, “education of” accounts for just over half of
Montessori's 133 pairs beginning with `"education"`. In Dewey
it's about 4%. To find a total like 301, we can add up the
counts with `sum(dewey_chain["education"].values())`.

These counts depend on what we call a word. `split()` separates
text at whitespace. It keeps `"education"`, `"Education"` and
`"education,"` separate, along with any marks for italics.

### Your turn

For a shared word of your choice, compare the number of different
followers with the total number of pairs beginning with that word.
Which follower tops each list? You could try another spelling
or capital letter to see how much your conclusion depends on it.

```python exec
id: investigating-the-difference-2
```

## Whose passage is it?

If we tested the two chains above on a passage from either book,
that passage would already have contributed to one set of counts.

Instead, let's make a cut about 90% of the way through each
word list. We'll build two new chains from the part before the
cut. These are our **training** texts. The words from the cut
onwards are the **held-back text** for testing.

A familiar pair like “education of” can appear on both sides.
What we've kept out of training is the passage at that position
in the book.

```python exec
id: whose-passage-is-it-1
dewey_words = dewey_book.split()
montessori_words = montessori_book.split()
dewey_cut = int(len(dewey_words) * 0.9)
montessori_cut = int(len(montessori_words) * 0.9)

dewey_train = build_chain(" ".join(dewey_words[:dewey_cut]))
montessori_train = build_chain(" ".join(montessori_words[:montessori_cut]))
dewey_held = dewey_words[dewey_cut:]
montessori_held = montessori_words[montessori_cut:]

print(len(dewey_held), "words of Dewey held back")
print(len(montessori_held), "words of Montessori held back")
```

`" ".join(...)` turns the training words back into the string
`build_chain` expects. From here on we'll use the chains with
`_train` in their names to score passages from the `_held` lists.

Imagine the next pair is “education is”. In Dewey's training
text, `"is"` follows `"education"` 52 times out of 275. That pair
contributes 52/275, about 0.189. The counts have changed because
we set aside the end of the book.

A 100-word passage has 99 neighbouring pairs. Our **score** is
the average of their contributions, counting a pair each time
it occurs. A pair missing from the training text contributes
zero. A higher score means a closer match by this rule. It
doesn't give the probability that a particular person wrote
the passage.

```python exec
id: whose-passage-is-it-2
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


passage = dewey_held[:100]
print(" ".join(passage[:30]), "...")
print("Dewey's chain:", round(score(dewey_train, passage), 3))
print("Montessori's chain:", round(score(montessori_train, passage), 3))
```

We see the first 30 words, but the scores use all 100.
Dewey's chain scores 0.066 and Montessori's scores 0.055.
What happens to the ranking if you change the passage to
`montessori_held[:100]`?

<details class="dl-answer"><summary>What each line of score() does</summary>

1. `zip(passage, passage[1:])` pairs each word with the word after it,
   just as the chains do.
2. `chain.get(word, {})` gives the word's followers, or an empty
   dictionary if the chain has never seen the word.
3. If `next_word` is one of those followers, its count divided by the
   total of all the counts is the probability the chain gives it.
4. The code records zero for an unseen pair, even when the first
   word itself is missing. The pair could still occur in new text.
5. The last line takes the mean. It needs at least one pair,
   so the passage must have at least two words.

</details>

Let's try every complete block of 100 words in Dewey's held-back
text. The blocks start at positions 0, 100, 200 and so on.
`guess_writer` returns `"Dewey"` for a higher Dewey
score and `"Montessori"` otherwise, including a tie. It compares
the scores before rounding.

```python exec
id: whose-passage-is-it-3
def guess_writer(passage):
    if score(dewey_train, passage) > score(montessori_train, passage):
        return "Dewey"
    return "Montessori"


right = 0
tried = 0
for start in range(0, len(dewey_held) - 100 + 1, 100):
    tried += 1
    if guess_writer(dewey_held[start:start + 100]) == "Dewey":
        right += 1
print(right, "of", tried, "passages")
print(round(right / tried, 2))
```

```predict
type: number
tolerance: 0.1

What number do you expect on the last line? It's the fraction
of these blocks labelled Dewey, rounded to two decimal places.
```

The last line prints `0.91`. Dewey's chain scores higher on
124 of 137 blocks. A rule that always answered “Dewey” would
get all 137 right. How could we tell those two rules apart?

For the other half of the test, change both uses of `dewey_held`
in the loop to `montessori_held`. Change the label **after**
`==` to `"Montessori"`, leaving `guess_writer` alone. This time
98 of 108 blocks get the right label. The rule that always
answered “Dewey” would get none.

The practice page investigates a Dewey passage that scores
higher under Montessori's chain. A pair seen just once in
training can have a surprising influence.

You may also meet **perplexity**. For two predictions it
multiplies the probabilities of the observed words, takes the
square root and divides 1 by the result. For 99 predictions
we'd use the 99th root instead. Lower perplexity means a
better fit. A single zero would give infinite perplexity,
while our average can still be high.

### Your turn

Could shorter passages change the result? Let's compare 100 words
with 20. A short block has only 19 pairs to contribute to the mean.

Can you write `share_named(held, own_chain, other_chain, length)`
to return the fraction of complete, non-overlapping blocks where
the source book's chain scores **strictly higher**? A tie counts
as a block tried, with no win for either side. Use a whole number
of words from 2 up to `len(held)` so there's at least one pair
and one complete block.

The examples use `build_chain` and `score` from above. The first
two comparison rows use 100 words and the next two use 20.

<div class="dl-world" data-world="dewey-and-montessori">

The Dewey and Montessori lists are ready to use. If you tried
both books in the earlier loop, both results rounded to 0.91. Does
the difference show up if we keep three decimal places?

```python exec
id: whose-passage-is-it-4--dewey-and-montessori
def share_named(held, own_chain, other_chain, length):
    """The share of passages from held that score higher under own_chain."""
    # Your code here.
```

```hint
Which starting positions leave room for a full block?
Try replacing both the step and the block size in the earlier
loop with `length`. One counter tracks every block. The other
goes up only when `score(own_chain, passage)` is greater than
`score(other_chain, passage)`.
```

```inputs
round(share_named(dewey_held, dewey_train, montessori_train, 100), 3)
round(share_named(montessori_held, montessori_train, dewey_train, 100), 3)
round(share_named(dewey_held, dewey_train, montessori_train, 20), 3)
round(share_named(montessori_held, montessori_train, dewey_train, 20), 3)
```

```solution
def share_named(held, own_chain, other_chain, length):
    """The share of passages from held that score higher under own_chain."""
    right = 0
    tried = 0
    for start in range(0, len(held) - length + 1, length):
        passage = held[start:start + length]
        tried += 1
        if score(own_chain, passage) > score(other_chain, passage):
            right += 1
    return right / tried
---
The shares for Dewey and Montessori are 0.905 and 0.907 at
100 words. At 20 words they fall to 0.721 and 0.735.

Rounding can also disguise a difference between two scores.
Try `dewey_held[4100:4200]` in the scoring cell. Both scores
display as 0.059. With more decimal places, Montessori's is
slightly higher.
```

</div>

<div class="dl-world" data-world="stoker-and-shelley">

The cell splits *Dracula* and *Frankenstein* at the 90% mark.
Before interpreting the scores, you could add
`print(" ".join(stoker_held[-40:]))`. Whose words are we testing
at the end of *Dracula*?

```python exec
id: whose-passage-is-it-4--stoker-and-shelley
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


def share_named(held, own_chain, other_chain, length):
    """The share of passages from held that score higher under own_chain."""
    # Your code here.
```

```hint
Which starting positions leave room for a full block?
Try replacing both the step and the block size in the earlier
loop with `length`. One counter tracks every block. The other
goes up only when `score(own_chain, passage)` is greater than
`score(other_chain, passage)`.
```

```inputs
round(share_named(stoker_held, stoker_train, shelley_train, 100), 3)
round(share_named(shelley_held, shelley_train, stoker_train, 100), 3)
round(share_named(stoker_held, stoker_train, shelley_train, 20), 3)
round(share_named(shelley_held, shelley_train, stoker_train, 20), 3)
```

```solution
def share_named(held, own_chain, other_chain, length):
    """The share of passages from held that score higher under own_chain."""
    right = 0
    tried = 0
    for start in range(0, len(held) - length + 1, length):
        passage = held[start:start + length]
        tried += 1
        if score(own_chain, passage) > score(other_chain, passage):
            right += 1
    return right / tried
---
At 100 words the shares are 0.857 for *Dracula* and 0.960
for *Frankenstein*. At 20 words they're 0.720 and 0.723.

The end of the *Dracula* file includes a publisher's catalogue.
Try reading `stoker_held[15900:16000]`. This block of advertising
scores 0.059 under Stoker's chain and 0.030 under Shelley's.
It counts as a win for the source file. Would you keep it in
a test of Stoker's writing?
```

</div>

<div class="dl-world" data-world="stevenson-and-doyle">

Here we compare *Treasure Island* with *The Lost World*.
Which book's result changes more when the blocks get shorter?
You can also inspect the last 20 words of each held-back list
to see where the story ends.

```python exec
id: whose-passage-is-it-4--stevenson-and-doyle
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


def share_named(held, own_chain, other_chain, length):
    """The share of passages from held that score higher under own_chain."""
    # Your code here.
```

```hint
Which starting positions leave room for a full block?
Try replacing both the step and the block size in the earlier
loop with `length`. One counter tracks every block. The other
goes up only when `score(own_chain, passage)` is greater than
`score(other_chain, passage)`.
```

```inputs
round(share_named(stevenson_held, stevenson_train, doyle_train, 100), 3)
round(share_named(doyle_held, doyle_train, stevenson_train, 100), 3)
round(share_named(stevenson_held, stevenson_train, doyle_train, 20), 3)
round(share_named(doyle_held, doyle_train, stevenson_train, 20), 3)
```

```solution
def share_named(held, own_chain, other_chain, length):
    """The share of passages from held that score higher under own_chain."""
    right = 0
    tried = 0
    for start in range(0, len(held) - length + 1, length):
        passage = held[start:start + length]
        tried += 1
        if score(own_chain, passage) > score(other_chain, passage):
            right += 1
    return right / tried
---
At 100 words the shares are 0.912 for Stevenson and 0.880
for Doyle. At 20 words they're 0.738 and 0.728. The drop is
larger for Stevenson.

The last words of *The Lost World* include a Project Gutenberg
credit. There are 79 words left over after the last complete
100-word block, but only 19 after the last 20-word block.
Changing the length can change which words enter the test.
```

</div>

## Reflection

In all three comparisons, the source book's chain scored higher
more often with 100 words than with 20. The topic, the translation
and even the way the file was prepared can all leave clues.
What would you want to test on a second book by the same writer?

The last cell uses the two education books in every world.
Try setting `mine` to `"education is"` and then `"education of"`.
Which chain scores higher each time?

For a challenge, write a few sentences of your own. Can you
change which chain scores higher while keeping the main idea?
You know who wrote both versions.

```python exec
id: reflection-1
mine = "Write your own sentences here, in the style of one of the two writers."
print("Dewey's chain:", round(score(dewey_train, mine.split()), 3))
print("Montessori's chain:", round(score(montessori_train, mine.split()), 3))
```

## Where to read more

CrashCourse (2019). *Make an AI sound like a YouTuber (LAB): Crash Course
AI #8.* <https://www.youtube.com/watch?v=kZWum5omEv4>. This lab trains a
program on one person's writing and asks it to write more in the same
style. It builds its model differently from our chain, and comes with a
notebook you can follow. Fifteen minutes.
