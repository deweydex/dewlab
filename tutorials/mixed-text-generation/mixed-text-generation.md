---
title: "Mixed problems: text generation"
practice_across:
  - a-chain-reads-a-book
  - how-much-it-remembers
  - whose-voice-is-this
year: "2026-2027"
version: 2026.12.29.1
datasets: [the-time-machine, dracula, dubliners, irish-fairy-tales, treasure-island]
worlds:
  the-time-machine: The Time Machine, by H. G. Wells (1895), a journey to the far future.
  dracula: Dracula, by the Dublin-born writer Bram Stoker (1897), told in letters and diaries.
  dubliners: Dubliners, by James Joyce (1914), fifteen stories set in Dublin.
  irish-fairy-tales: Irish Fairy Tales, by James Stephens (1920), the old stories of Fionn and the Fianna.
  treasure-island: Treasure Island, by Robert Louis Stevenson (1883), pirates and a voyage by sea.
---

# Mixed problems: text generation

Could a passage get a high score from a word chain even if the
chain could never write it? You can explore the puzzle in problem 5
or try a related question in your book. How well can a program
spot the start of a sentence?

The first cell builds a chain called `tiny`. Each word with a
follower has a dictionary of counts. For example, `tiny["cat"]`
tells us how often each word came straight after `cat`.
Start here for problems 1, 2, 3 and 5. The other problems each
stand on their own.

```python exec
id: mixed-text-generation-tools
import random


def chain_from(words):
    """A dictionary of dictionaries: each word, and the words that followed it."""
    chain = {}
    for word, next_word in zip(words, words[1:]):
        chain.setdefault(word, {})
        chain[word][next_word] = chain[word].get(next_word, 0) + 1
    return chain


tiny = chain_from("the cat sat on the mat and the cat ran on the mat".split())
```

## 1.

Suppose we finish a little earlier than `tiny` does, at the word `ran`.

> the cat sat on the mat and the cat ran

If we pick at random from the three places where `the` appears,
what’s the chance the next word is `cat`? Which word has no
followers in this shorter text?

```python exec
id: mixed-text-generation-by-hand
```

<details class="dl-hint"><summary>Finding the pairs</summary>

You could mark each `the` and the word beside it on the right.
Which pair appears twice?

</details>

<details class="dl-answer"><summary>Comparing the two chains</summary>

We find `the cat` twice and `the mat` once, so the chance is
2 in 3. The only `ran` comes at the end. You can check the
dictionary in the blank cell above with
`print(chain_from("the cat sat on the mat and the cat ran".split()))`.

There’s no key for `ran`. The generator in problem 2 would raise
a `KeyError` if we asked for another word after `ran` in this chain.

In `tiny`, the extra words are `on the mat`. Try `print(tiny["the"])`.
How can three more words change the chance of `cat` without
adding a single cat?

</details>

## 2.

Let’s try to repeat a random sequence. Each call to `generate`
starts with `the` and adds eight words. A follower with twice the
count has twice the chance of being chosen. Just before each call,
`random.seed(7)` sets the starting point for the random numbers.

```python exec
id: mixed-text-generation-same-seed
def generate(chain, start, steps):
    result = [start]
    for _ in range(steps):
        followers = chain[result[-1]]
        result.append(random.choices(list(followers), weights=list(followers.values()))[0])
    return result


random.seed(7)
first = generate(tiny, "the", 8)
random.seed(7)
second = generate(tiny, "the", 8)
print(" ".join(first))
print(" ".join(second))
print(first == second)
```

```predict
type: choice

What will `print(first == second)` show?

- True
  - Both calls start the same sequence of random numbers. Where does the chain offer a choice?
- False
  - A random choice can go either way. What does resetting the seed repeat?
```

Would two matching lines be enough to tell us the seeds were the
same? You can test the idea by changing **only the second** seed
to 49.

<details class="dl-answer"><summary>Two ways to get the same words</summary>

With 7 both times, the last line is `True`. We repeat the same
random choices with the same starting word, followers in the same
order, weights and number of steps.

With 7 and 49, the last line is still `True` here. Both runs give
`the cat sat on the mat and the mat`. Different random numbers can
pick the same word. And after `sat`, the only option is `on`.

</details>

## 3.

The next cell prints the result of `generate_broken`. Which
pair of neighbours in the output is the first to break the
rules of `tiny`?

Can you complete `generate(chain, start, steps, seed)` so each
choice follows the **last word added**? Keep the weighted choice
from the loop and set the seed once at the start of the function.
Use `tiny`, where every word has a follower.

The print line still calls the broken version. **Compare with a
solution** tries your function with two starting words. This cell
replaces the three-argument `generate` from problem 2. If you go
back to that problem, run this cell again before comparing here.

```python exec
id: mixed-text-generation-never-moves
def generate_broken(chain, start, steps, seed):
    random.seed(seed)
    result = [start]
    current = start
    for _ in range(steps):
        followers = chain[current]
        next_word = random.choices(list(followers), weights=list(followers.values()))[0]
        result.append(next_word)
    return result


print(" ".join(generate_broken(tiny, "the", 6, seed=3)))


def generate(chain, start, steps, seed):
    """`steps` more words after start, each chosen from the last word's followers."""
    # Your code here.
```

```hint
After the first pass through the loop, compare `current` with
`result[-1]`. Which one does `chain[current]` use on the next pass?
```

```inputs
generate(tiny, "the", 6, seed=3)
generate(tiny, "cat", 4, seed=1)
```

```solution
def generate(chain, start, steps, seed):
    """`steps` more words after start, each chosen from the last word's followers."""
    random.seed(seed)
    result = [start]
    current = start
    for _ in range(steps):
        followers = chain[current]
        current = random.choices(list(followers), weights=list(followers.values()))[0]
        result.append(current)
    return result
---
The broken version prints `the cat mat cat mat mat cat`.
We have `the cat`, but `cat mat` never occurs. The loop keeps
looking up `the` because `current` never changes.

Here the chosen word becomes `current` before we add the word to
the list. With seed 3 the result begins `the cat ran`. The next
choice has to be `on`. You can check why with `print(tiny["ran"])`.
```

## 4.

To choose a word after `the cat`, we could look up both words
together. Try `print({["the", "cat"]: 1})` in the blank cell.
Python will raise an error. What changes if you replace the
square brackets with round brackets?

```python exec
id: mixed-text-generation-tuple-keys
```

<details class="dl-answer"><summary>What makes a useful key?</summary>

Python reports `TypeError: unhashable type: 'list'`. A dictionary
uses a number called a *hash* to help find a key. The hash must
stay the same while the key is in use. Lists can change and
Python gives them no hash.

`("the", "cat")` is a tuple of two strings. Both strings are
hashable, so the tuple is too. For a further test, try
`print({("the", ["cat"]): 1})`. The list inside
prevents Python from hashing the tuple.

</details>

## 5.

For each neighbouring pair, `score` looks up the chance of the
second word following the first. A missing pair contributes zero.
The function returns the average of those chances, so we need
at least two words.

For `cat sat on the mat`, we start with `cat sat`, then `sat on`.
You can check the counts with `print(tiny)` in problem 1.

```python exec
id: mixed-text-generation-score
def score(chain, passage):
    chances = []
    for word, next_word in zip(passage, passage[1:]):
        followers = chain.get(word, {})
        chances.append(followers.get(next_word, 0) / sum(followers.values()) if followers else 0)
    return sum(chances) / len(chances)


print(score(tiny, "cat sat on the mat".split()))
```

```predict
type: number

Using `tiny`, what number will the cell print for `cat sat on the mat`?
```

**Same score, different story.** Try `sat on the sat on` in the
print line. Could the chain generate both passages? A single
pair of words can settle the question.

<details class="dl-answer"><summary>Comparing the four chances</summary>

For `cat sat on the mat`, the chances are 0.5, 1, 1 and 0.5.
Half the visits to `cat` lead to `sat`. Both `sat` and `on` have
only one follower each. In `tiny`, `mat` follows `the` twice
out of four. The average is 0.75.

For `sat on the sat on`, the chances are 1, 1, 0 and 1.
The average is still 0.75. But `the` never leads to `sat`, so
the chain has no way through the middle of the passage.

To find the chance of generating a particular sequence from its
first word, we’d multiply the chances along the way. A single
zero makes the product zero.

</details>

## 6.

If we count words in a downloaded book, we might end up learning
the language of the licence. The sample below has one start marker
and one end marker, each on a line of its own.

Can you write `strip_gutenberg(raw)` to return just the two lines
of the story, keeping the line break between them? Leave out the
marker lines and any spaces or blank lines at the two ends.

```python exec
id: mixed-text-generation-strip
raw = """The Project Gutenberg eBook of A Test
*** START OF THE PROJECT GUTENBERG EBOOK A TEST ***

Once upon a time.
The end.

*** END OF THE PROJECT GUTENBERG EBOOK A TEST ***
Licence text."""


def strip_gutenberg(raw):
    """The text between the START OF and END OF marker lines."""
    # Your code here.
```

```hint
`raw.find("*** START OF")` gives the position of the first star.
How far along the line do we need to go? `raw.index("\n", start)`
finds the first line break from position `start` onwards.
```

```inputs
strip_gutenberg(raw)
```

```solution
def strip_gutenberg(raw):
    """The text between the START OF and END OF marker lines."""
    start = raw.find("*** START OF")
    end = raw.find("*** END OF")
    return raw[raw.index("\n", start):end].strip()
---
The slice starts at the line break after the first marker and
stops before the second marker. `.strip()` removes whitespace at
both ends. The line break between `Once upon a time.` and
`The end.` stays in place. A contents page between the markers
would stay too.
```

## 7.

Suppose a chain using the previous three words often repeats
whole lines from *Dracula*. A chain using just one word jumps
between phrases. Now we want to tell whether a passage comes
from *Dracula* or *Frankenstein*.

We can build a chain from each book and see which gives the
passage a higher score. How would you decide whether to use
one, two or three words as the key?

<details class="dl-answer"><summary>Giving each key length a fair trial</summary>

We could set aside passages from both books before building any
chains. For each key length, we’d train on the same sections of
each book and test on the passages we set aside. To compare like with like, we can
start scoring at the fourth word so even the longest key has
enough words to look back at.

For each passage we can record which chain scored higher or
whether the scores tied. Keeping
separate results for each book could reveal a method that nearly
always picks the same book.

A longer key can pick up a distinctive phrase. But if neither
book has the three words together in the training text, both
chains give the next word zero. How often do those gaps
occur with each key length? Even a good result here might depend on
names or places particular to these two books.

</details>

## In your world

Which word most often starts a sentence in your book? Let’s see
how close we can get with one rule. The cell splits the text at
spaces, line breaks and other whitespace. We keep the punctuation.
Each piece we get from `.split()` is a **token**.

Can you write `most_common_start(words)` to return the most
frequent token that meets both conditions?

- The previous token ends in a full stop.
- The token itself begins with a capital letter.

For example, `night. The` counts towards `The`, but `night. “The`
doesn’t. Keep the spelling and punctuation of each token you count.
In a tie, return the one you counted first. Each book has matches.

**Compare with a solution** checks the winning token. To see the
evidence behind the result, you can print a count inside your
function before returning, for example `print(counts.get("I", 0))`
if you named your dictionary `counts`. To call the function, add
`print(most_common_start(words))` below the function. The book
cell loads its own text.

<div class="dl-world" data-world="the-time-machine">

In *The Time Machine*, the traveller describes his own journey.
Which would you expect to lead the count, `I` or `The`? Two
other tokens, `And` and `It`, give us a way to test the tie rule.

```python exec
id: in-your-world-1--the-time-machine
raw = await load_text("the-time-machine.txt")
start = raw.find("*** START OF")
end = raw.find("*** END OF")
words = raw[raw.index("\n", start):end].split()


def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    # Your code here.
```

```hint
`zip(words, words[1:])` gives neighbouring pairs. When a pair
qualifies, add one to the second token’s count. If two totals
match, should a later token replace the first one?
```

```inputs
most_common_start(words)
```

```solution
title: Keeping the highest count in a loop
def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    counts = {}
    for word, next_word in zip(words, words[1:]):
        if word.endswith(".") and next_word[:1].isupper():
            counts[next_word] = counts.get(next_word, 0) + 1
    best = None
    for word in counts:
        if best is None or counts[word] > counts[best]:
            best = word
    return best
---
`I` comes first with 305 matches, ahead of `The` with 167.
We also get 72 each for `And` and `It`. The loop visits the
dictionary in the order we first counted each token. A strict
`>` keeps the earlier one in a tie.
```

```solution
title: Choosing a key with max
def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    counts = {}
    for word, next_word in zip(words, words[1:]):
        if word.endswith(".") and next_word[:1].isupper():
            counts[next_word] = counts.get(next_word, 0) + 1
    return max(counts, key=counts.get)
---
`max` compares the counts using `counts.get` and returns the
first key with the highest count. After counting, you could try
`print(max(["And", "It"], key=counts.get))` inside the function.
Would reversing the list change the result?
```

</div>

<div class="dl-world" data-world="dracula">

In *Dracula*, `Dr. Van Helsing` gives us a test case. Does
`Van` pass both checks? Would you count the name as the start
of a sentence?

```python exec
id: in-your-world-1--dracula
raw = await load_text("dracula.txt")
start = raw.find("*** START OF")
end = raw.find("*** END OF")
words = raw[raw.index("\n", start):end].split()


def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    # Your code here.
```

```hint
Try `"Dr.".endswith(".")` and `"Van"[:1].isupper()`. For
each pair from `zip(words, words[1:])` where both tests pass,
which token goes into the dictionary of counts?
```

```inputs
most_common_start(words)
```

```solution
title: Keeping the highest count in a loop
def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    counts = {}
    for word, next_word in zip(words, words[1:]):
        if word.endswith(".") and next_word[:1].isupper():
            counts[next_word] = counts.get(next_word, 0) + 1
    best = None
    for word in counts:
        if best is None or counts[word] > counts[best]:
            best = word
    return best
---
`I` leads with 1,049 matches. Several people write letters and
diary entries in *Dracula*. How many of them could the word
`I` refer to? The count alone can’t tell us.

`Van` has 135 matches. To check the effect of one abbreviation,
try excluding pairs where the first token is exactly `Dr.`.
Would the winner change?
```

```solution
title: Choosing a key with max
def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    counts = {}
    for word, next_word in zip(words, words[1:]):
        if word.endswith(".") and next_word[:1].isupper():
            counts[next_word] = counts.get(next_word, 0) + 1
    return max(counts, key=counts.get)
---
`max` uses the count for each key to choose the winner. We
can learn something from the other counts too. Excluding just
`Dr.` brings `Van` down to 78. The 57 pairs we removed show how
a full stop can mark an abbreviation inside a sentence.
```

</div>

<div class="dl-world" data-world="dubliners">

In *Dubliners*, would you expect `I` or `She` to appear more
often in the count? We can also try letting in speech that
begins with an opening quotation mark.

```python exec
id: in-your-world-1--dubliners
raw = await load_text("dubliners.txt")
start = raw.find("*** START OF")
end = raw.find("*** END OF")
words = raw[raw.index("\n", start):end].split()


def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    # Your code here.
```

```hint
For each pair in `zip(words, words[1:])`, look for a full
stop at the end of the first token. Test the first character
of the second with `next_word[:1].isupper()`. Does `“I` pass?
```

```inputs
most_common_start(words)
```

```solution
title: Keeping the highest count in a loop
def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    counts = {}
    for word, next_word in zip(words, words[1:]):
        if word.endswith(".") and next_word[:1].isupper():
            counts[next_word] = counts.get(next_word, 0) + 1
    best = None
    for word in counts:
        if best is None or counts[word] > counts[best]:
            best = word
    return best
---
`He` leads with 487 matches. `She` has 170 and `I` has 129.
But the rule leaves out a speaker who begins with `“I`.

After checking the original rule, try adding
`next_word = next_word.lstrip("“")` inside the loop, before
the test. How does the order of `She` and `I` change?
```

```solution
title: Choosing a key with max
def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    counts = {}
    for word, next_word in zip(words, words[1:]):
        if word.endswith(".") and next_word[:1].isupper():
            counts[next_word] = counts.get(next_word, 0) + 1
    return max(counts, key=counts.get)
---
The winning key is still `He` after we remove opening double
quotation marks. But now `I` has 198 matches and `She` has 171.
Looking only at the return value would hide the reversal.
```

</div>

<div class="dl-world" data-world="irish-fairy-tales">

In *Irish Fairy Tales*, a storyteller can introduce a speaker
with a full stop. Should `“I` and `I` count together? We can
try the original rule first and then compare.

```python exec
id: in-your-world-1--irish-fairy-tales
raw = await load_text("irish-fairy-tales.txt")
start = raw.find("*** START OF")
end = raw.find("*** END OF")
words = raw[raw.index("\n", start):end].split()


def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    # Your code here.
```

```hint
`zip(words, words[1:])` lets us test the end of one token
and the start of the next. In `nodded. “I`, what does
`next_word[:1]` give us? Only count a token when that first
character passes `.isupper()` and the previous token ends in `.`.
```

```inputs
most_common_start(words)
```

```solution
title: Keeping the highest count in a loop
def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    counts = {}
    for word, next_word in zip(words, words[1:]):
        if word.endswith(".") and next_word[:1].isupper():
            counts[next_word] = counts.get(next_word, 0) + 1
    best = None
    for word in counts:
        if best is None or counts[word] > counts[best]:
            best = word
    return best
---
`He` leads with 209 matches. We count `I` only 36 times.
There are another 142 cases where the token after a full stop
is `“I`. The opening quotation mark keeps every one out.

What if we removed the opening mark before testing **and**
counting? Try `next_word = next_word.lstrip("“")` at the
start of the loop after you’ve compared the original result.
```

```solution
title: Choosing a key with max
def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    counts = {}
    for word, next_word in zip(words, words[1:]):
        if word.endswith(".") and next_word[:1].isupper():
            counts[next_word] = counts.get(next_word, 0) + 1
    return max(counts, key=counts.get)
---
With the opening mark removed, `I` rises to 178, ahead of
`The` at 168. `He` rises too, to 235. We’ve changed which
words qualify as well as which spellings we group together.
```

</div>

<div class="dl-world" data-world="treasure-island">

Could the most common token after a full stop in *Treasure
Island* be another full stop? Once you’ve tested the function,
try dropping just the capital letter check. Where in the book
would you look for an explanation?

```python exec
id: in-your-world-1--treasure-island
raw = await load_text("treasure-island.txt")
start = raw.find("*** START OF")
end = raw.find("*** END OF")
words = raw[raw.index("\n", start):end].split()


def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    # Your code here.
```

```hint
As you go through `zip(words, words[1:])`, `word.endswith(".")`
accepts even a lone dot. What does `next_word[:1].isupper()`
do when the next token is also a dot?
```

```inputs
most_common_start(words)
```

```solution
title: Keeping the highest count in a loop
def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    counts = {}
    for word, next_word in zip(words, words[1:]):
        if word.endswith(".") and next_word[:1].isupper():
            counts[next_word] = counts.get(next_word, 0) + 1
    best = None
    for word in counts:
        if best is None or counts[word] > counts[best]:
            best = word
    return best
---
`I` has 233 matches, just five more than `The`. Without the
capital letter check, a lone `.` wins with 333 matches.
The contents page uses rows of spaced dots between chapter
titles and page numbers.
```

```solution
title: Choosing a key with max
def most_common_start(words):
    """The capitalised word that most often follows a word ending in a full stop."""
    counts = {}
    for word, next_word in zip(words, words[1:]):
        if word.endswith(".") and next_word[:1].isupper():
            counts[next_word] = counts.get(next_word, 0) + 1
    return max(counts, key=counts.get)
---
`max` picks the token with the largest count. To see where
the dots came from, try `print(words[:400])` below the
function. Removing the licence still leaves the contents page
in the text we count.
```

</div>
