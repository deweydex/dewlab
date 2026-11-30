---
title: "Mixed problems: programming"
practice_across:
  - first-steps
  - storing-and-computing
  - making-decisions
  - reading-an-error-message
  - repeating-yourself
  - writing-your-own-functions
  - lists-and-sequences
  - comprehensions-and-grids
  - looking-things-up-by-name
  - finding-things
  - putting-things-in-order
  - building-reusable-tools
  - when-it-goes-wrong
  - how-we-got-here
year: "2026-2027"
version: 2026.09.26.1
---

# Mixed problems: programming

These problems bring together ideas from across Programming Foundations.
Part of the work is recognising which operations, representations and
algorithms would help us solve a new problem.

The example calls let us work out expected results and test a solution.
Some problems also leave a design decision open. We can describe our
assumptions, compare alternative approaches and investigate what happens
at their boundaries. Hints and solutions are available for comparison
as we work.

## 1. Even, odd and zero

Could we write `parity_counts(numbers)` for a list of integers? Its
result is `[even, odd, zero]`: the counts of even integers, odd integers
and zeros. Zero is even, so it contributes to two counts. How could we
check that the even and odd counts together equal the length of the list?

```python exec
id: even-odd-and-zero-1
def parity_counts(numbers):
    return [0, 0, 0]
```

```inputs
guess: yes
parity_counts([1, 2, 3, 4])
parity_counts([0, 0, 5])
parity_counts([])
```

```solution
def parity_counts(numbers):
    """Give back [even, odd, zero]. Zero counts as even, and again as zero."""
    even = 0
    zero = 0
    for number in numbers:
        if number % 2 == 0:
            even = even + 1
        if number == 0:
            zero = zero + 1
    return [even, len(numbers) - even, zero]
---
Zero is mathematically even because it is divisible by 2. In this
contract the zero count is an additional statistic, so adding all three
counts double-counts the zeros. If we wanted three mutually exclusive
categories, we could instead count nonzero even integers, odd integers
and zeros, and describe that different contract.
```

## 2. Above the average

A function `above_average(marks)` should return the marks strictly
above their arithmetic mean, preserving their original order. For an
empty input it should return `[]`. What should happen if all the marks
are equal? Could we test a list in which some above-average marks repeat?

```python exec
id: above-the-average-1
def above_average(marks):
    return []
```

```inputs
guess: yes
above_average([4, 8, 15, 16, 23, 42])
above_average([5, 5, 5])
above_average([])
```

```solution
def above_average(marks):
    """Give back the marks above the average. No marks gives []."""
    if len(marks) == 0:
        return []
    average = sum(marks) / len(marks)
    return [mark for mark in marks if mark > average]
---
This approach makes two passes: one to calculate the mean and another
to filter the marks. An empty input returns `[]` by our chosen contract;
we avoid attempting to calculate its undefined mean.
```

## 3. The second largest

The phrase "second largest" can mean the second element in descending
order or the second-largest distinct value. What would each definition
return for `[5, 5, 3]`? For the example calls below, our contract uses the
distinct-value interpretation and returns `None` when fewer than two
distinct values exist. Could we implement that as `second_largest(numbers)`?

```python exec
id: the-second-largest-1
def second_largest(numbers):
    return None
```

```inputs
guess: yes
second_largest([3, 9, 4])
second_largest([5, 5, 3])
second_largest([7])
```

```hint
Build a list of the different values first, with each one once. Then sort
it, largest first. What should come back when there is only one value?
```

```solution
title: with what you've met so far
def second_largest(numbers):
    """The second-largest different value, or None if there is none."""
    different = []
    for number in numbers:
        if number not in different:
            different.append(number)
    different = sorted(different, reverse=True)
    if len(different) < 2:
        return None
    return different[1]
---
This reads "second largest" as the second-largest *different* value, so
`[5, 5, 3]` gives 3. Reading it the other way gives 5. Both readings are possible, and
they give different answers, so the docstring has to say which.
```

```solution
title: a shorter way you'll meet later
def second_largest(numbers):
    """The second-largest different value, or None if there is none."""
    different = sorted(set(numbers), reverse=True)
    if len(different) < 2:
        return None
    return different[1]
---
`set()` keeps one of each value, with no order, which is why it is sorted
after.
```

## 4. FizzBuzz

For an integer `n`, could we write `fizzbuzz(n)` that returns `"Fizz"` for a multiple of 3,
`"Buzz"` for a multiple of 5, `"FizzBuzz"` for a multiple of both, and the
number as a string otherwise?

```python exec
id: fizzbuzz-1
def fizzbuzz(n):
    return str(n)
```

```inputs
guess: yes
fizzbuzz(3)
fizzbuzz(5)
fizzbuzz(15)
fizzbuzz(7)
```

```solution
def fizzbuzz(n):
    if n % 15 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    return str(n)
---
The order of the conditions matters in this implementation. Checking
for a multiple of 3 before a multiple of both would produce `Fizz` for
15. Could we instead construct the answer by adding `Fizz` and `Buzz`
independently? What result should either approach give for zero?
```

## 5. Threes and fives

Among the integers from 1 through 999, how many are divisible by 3 or
5? In the next cell, `count` should hold the number of qualifying
integers and `total` their sum. How can we ensure that 15 contributes
only once? Could we compare the program's answer with an arithmetic
calculation that doesn't visit every integer?

```python exec
id: threes-and-fives-1
count = 0
total = 0

print(count, total)
```

```inputs
count
total
```

```solution
count = 0
total = 0
for number in range(1, 1000):
    if number % 3 == 0 or number % 5 == 0:
        count = count + 1
        total = total + number
print(count, total)
---
466 numbers, adding up to 233,168. There is a way with no loop: the
multiples of 3 add up to 3 × (1 + 2 + … + 333), the multiples of 5 to
5 × (1 + … + 199), and the multiples of 15 have been counted twice, so
they come off once. Add both, take away the overlap: the same idea as the
union of two sets.
```

## 6. Two discounts

A shop takes 10% off orders over €50, then a further €5 off with a
loyalty card, with a minimum final price of €0. Could we write
`to_pay(total, loyalty)` for a non-negative order total, rounding the
result to cents? The calls below test both discounts and their
boundaries. Which other input would distinguish applying the fixed
discount before or after the percentage discount?

```python exec
id: two-discounts-1
def to_pay(total, loyalty):
    return total
```

```inputs
guess: yes
to_pay(60, False)
to_pay(60, True)
to_pay(50, True)
to_pay(3, True)
```

```solution
def to_pay(total, loyalty):
    """The price after 10% off over €50, then €5 off with a loyalty card.

    Exactly €50 is not over €50. The price never goes below 0.
    """
    if total > 50:
        total = total * 0.9
    if loyalty:
        total = max(0, total - 5)
    return round(total, 2)
---
The docstring records the strict threshold, the order of the discounts
and the minimum price. These decisions affect the calculation. The
float-based implementation is useful for this exercise; software that
handles money may need decimal arithmetic or integer cents and an
explicit rounding policy.
```

## 7. The longest word, however it is written

Could we write `longest_word(sentence)` to select the longest of the
whitespace-separated tokens after converting to uppercase and retaining
only uppercase letters? Ties go to the first token, and no letters
produces an empty string. This is one possible definition of a word.
What would it do with a hyphenated word or two words separated only
by punctuation?

```python exec
id: the-longest-word-however-it-is-written-1
def longest_word(sentence):
    return ""
```

```inputs
guess: yes
longest_word("Meet me, at the bridge!")
longest_word("a bb cc")
longest_word("... !!")
```

```hint
`.upper()` puts the sentence in capitals, and `.split()` cuts it into
words. In a word in capitals, `character.isupper()` is `True` for the
letters, and `False` for punctuation.
```

```solution
def longest_word(sentence):
    """The longest word, in capitals, without punctuation. Ties go to the first."""
    best = ""
    for word in sentence.upper().split():
        letters = ""
        for character in word:
            if character.isupper():
                letters = letters + character
        if len(letters) > len(best):
            best = letters
    return best
---
The first case gives `"BRIDGE"`. The function combines nested iteration,
filtering characters and tracking the best result so far. A token of
only punctuation contributes no letters. The approach joins letters on
either side of punctuation within a token; splitting on punctuation
instead would be a different definition of a word.
```

## 8. The three commonest words

Can you set `top` to the three most common words in `sentence`, most
common first? When words tie, the one that comes first in the sentence
goes first.

```python exec
id: the-three-commonest-words-1
sentence = "the cat sat on the mat and the dog sat on the cat"
top = []

print(top)
```

```inputs
top
```

```hint
Count the words into a dictionary. Then sort its keys with a `key=`
function that gives each word's count, largest first, and take a slice.
```

```solution
sentence = "the cat sat on the mat and the dog sat on the cat"
counts = {}
for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1

def how_often(word):
    return counts[word]

top = sorted(counts, key=how_often, reverse=True)[:3]
print(top)
---
`['the', 'cat', 'sat']`. The words "cat", "sat" and "on" are all used
twice. The sort is stable, so they stay in the order they were first
counted, and "on" is left out. A different tie rule would give a
different third word.
```

## 9. Anagrams

Two words are *anagrams* if their letters have the same multiplicities,
as LISTEN and SILENT do. Could we write `same_letters(a, b)` for uppercase
words? The input `LOOP` and `PLOP` is a useful test: the distinct letters
are the same, but their counts differ. How could we extend the contract
to ignore differences in case or spaces?

```python exec
id: anagrams-1
def same_letters(a, b):
    return False
```

```inputs
guess: yes
same_letters("LISTEN", "SILENT")
same_letters("LOOP", "POLO")
same_letters("LOOP", "PLOP")
```

```solution
title: with what you've met so far
def count_letters(word):
    counts = {}
    for letter in word:
        counts[letter] = counts.get(letter, 0) + 1
    return counts

def same_letters(a, b):
    return count_letters(a) == count_letters(b)
---
Two dictionaries are equal when they have the same keys with the same
values, whatever order the pairs were added in.
```

```solution
title: another way
def same_letters(a, b):
    return sorted(a) == sorted(b)
---
Sorting both puts the same letters in the same order, if they are the same
letters.
```

## 10. Ten thousand lookups

Imagine a sorted list of one million numbers and 10,000 lookup requests.
How could we use the order of the list to reduce the work? Can we
estimate the number of element inspections for each search method?
Which assumptions do we need about the targets?

<details class="dl-answer"><summary>answer</summary>

Binary search needs at most 20 inspections per lookup, or 200,000
in total. Linear search would average about 500,000 inspections per
lookup if every target were present and equally likely to occur at
any position: about five billion altogether. An absent target takes
a million inspections. These are counts, not measured running times.
If the data were unsorted, we would also consider the cost of sorting
once before performing the repeated searches.

</details>

## 11. A pair that adds up

Could we write `pair_summing_to(numbers, target)` to return two values
from distinct positions whose sum is the target, or `None` if no such
pair exists? Any matching pair is acceptable. What should happen for
`[4]` and target 8, compared with `[4, 4]` and the same target?

```python exec
id: a-pair-that-adds-up-1
def pair_summing_to(numbers, target):
    return None
```

```inputs
guess: yes
pair_summing_to([2, 7, 11, 15], 9)
pair_summing_to([3, 5, 8], 100)
pair_summing_to([], 5)
```

```solution
title: with what you've met so far
def pair_summing_to(numbers, target):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                return [numbers[i], numbers[j]]
    return None
---
The nested loops examine each pair of distinct positions at most once:
there are $n(n-1)/2$ possible pairs. Returning on the first match can
avoid some of that work.
```

```solution
title: a faster way
def pair_summing_to(numbers, target):
    seen = {}
    for number in numbers:
        if target - number in seen:
            return [target - number, number]
        seen[number] = True
    return None
---
One pass, with a dictionary of previously visited values. Before storing
a number, we look for the value that would complete the pair. For typical
dictionary lookups this gives expected linear time at the cost of extra
memory. Why is the order of the lookup and assignment important when
the target is twice the current number?
```

## 12. By surname

Imagine a contact list with names stored as strings. Could we set
`by_surname` to the names sorted by their final whitespace-separated
word? This is a rule we can implement, but does it necessarily sort
by each person's actual family name?

```python exec
id: by-surname-1
names = ["Ada Lovelace", "Alan Turing", "Grace Hopper", "Karen Sparck Jones"]
by_surname = []

print(by_surname)
```

```inputs
by_surname
```

```solution
names = ["Ada Lovelace", "Alan Turing", "Grace Hopper", "Karen Sparck Jones"]

def surname(name):
    return name.split()[-1]

by_surname = sorted(names, key=surname)
print(by_surname)
---
Hopper, Jones, Lovelace, Turing. Taking the last word is a guess about
names: it does not suit Sparck Jones, whose surname is two words, for names
written family name first, and for anybody with one name. It works for
most of this list. "Surname" is not something every name in the world has.
```

## 13. Merging two sorted lists

Given two ascending lists, could we write `merge(a, b)` to return one
ascending list containing every element of both, including duplicates,
without calling a sorting function? What information does the existing
order give us about the next value to select?

```python exec
id: merging-two-sorted-lists-1
def merge(a, b):
    return []
```

```inputs
guess: yes
merge([1, 4, 9], [2, 3, 10])
merge([], [5])
merge([2, 2], [2])
```

```hint
Keep an index into each list. On each pass of the loop, take the smaller
of the two front elements, and add 1 to that list's index. When one list
has no elements left, add the rest of the other list at the end.
```

```solution
def merge(a, b):
    result = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            result.append(a[i])
            i = i + 1
        else:
            result.append(b[j])
            j = j + 1
    return result + a[i:] + b[j:]
---
This is the heart of *merge sort*: split a list until every piece has one
element, then merge the pieces back up, which takes about n log n steps
instead of n². `<=`, not `<`, keeps it stable: equal elements keep the
order they came in.
```

## 14. Where the None came from

The program below raises an exception. Could we predict the value
returned by `average(values)`, then use the traceback to distinguish
the operation that fails from the earlier decision that causes it?

```python exec
id: where-the-none-came-from-1
def average(values):
    print(sum(values) / len(values))


def report(name, values):
    return name + ": " + str(round(average(values), 1))


print(report("row 1", [30, 90, 250]))
```

<details class="dl-answer"><summary>answer</summary>

It prints 123.33… and then stops with a `TypeError`, in `report`: `round`
cannot round `None`. The line responsible is the `print` inside
`average`, which should be a `return`. `average` shows its answer and then
returns `None`, so the number never reaches `report`.

</details>

## 15. A list that will not empty

```python exec
id: a-list-that-will-not-empty-1
def start_again(items):
    items = []

row = [1, 2, 3]
start_again(row)
print(row)
```

```predict
What will it print?

- []
  - The function emptied the list.
- [1, 2, 3]
  - `items = []` gave the name `items` a new list, inside the function.
```

<details class="dl-answer"><summary>why</summary>

`[1, 2, 3]`. `items = []` gives the local name a new, empty list, and
leaves the caller's list alone. If you change a list in place, as
`append()` does, the caller sees it. If you give a name a new value, the
caller retains its original reference in this example. These two lines use ideas from two pages: scope,
and two names for one list.

</details>

## 16. Any base

Could we generalise our binary conversion to `to_base(n, base)`? The
input `n` is a non-negative integer and `base` an integer from 2 to 16;
the result is a string using `0123456789ABCDEF`. How could we test a
round trip using `int(result, base)`?

```python exec
id: any-base-1
def to_base(n, base):
    digits = "0123456789ABCDEF"
    return ""
```

```inputs
guess: yes
to_base(42, 2)
to_base(255, 16)
to_base(42, 8)
to_base(0, 2)
```

```hint
It is the `to_binary` function from *How programming languages came to
be*, with `base` in place of 2. `n % base` is the last digit,
and `digits[n % base]` writes it.
```

```solution
def to_base(n, base):
    digits = "0123456789ABCDEF"
    if n == 0:
        return "0"
    text = ""
    while n > 0:
        text = digits[n % base] + text
        n = n // base
    return text
---
`101010`, `FF` and `52`. One function covers binary, hex and every base
between: the base is a parameter, not a new program.
```

## 17. A week of steps

Could we turn a non-empty list of daily step counts into a report?
`report(steps)` should return a dictionary with four entries:

- `"most"`: the first day with the highest count, numbering from day 1.
- `"fewest"`: the first day with the lowest count.
- `"above average"`: the number of days strictly above the mean.
- `"longest run"`: the longest sequence of consecutive days above the mean.

Although the example variable is called `week`, it contains eight days.
How could we test the longest-run calculation when the final day is
part of the longest run?

```python exec
id: a-week-of-steps-1
def report(steps):
    return {}

week = [4200, 8100, 9000, 3000, 7600, 8800, 9100, 2000]
print(report(week))
```

```inputs
guess: yes
report(week)
report([5000])
```

```hint
The run needs two numbers as the loop goes: the current run, and the best
so far. When a day is above the average, the current run grows. When it is
not, it goes back to 0. Compare it with the best every time round.
```

```solution
def report(steps):
    average = sum(steps) / len(steps)
    run = 0
    longest = 0
    above = 0
    for day in steps:
        if day > average:
            run = run + 1
            above = above + 1
        else:
            run = 0
        longest = max(longest, run)
    return {
        "most": steps.index(max(steps)) + 1,
        "fewest": steps.index(min(steps)) + 1,
        "above average": above,
        "longest run": longest,
    }

week = [4200, 8100, 9000, 3000, 7600, 8800, 9100, 2000]
print(report(week))
---
Day 7 has the most and day 8 the fewest; five days are above the average
of 6,475; the longest run is three. The current run and the best so far is
the pattern worth taking away: the same lines find the longest run of
anything.
```

## 18. Sorted, and the same things

A sort has to satisfy two properties. Could we express them as
functions? `is_sorted(items)` should return whether the list is in
non-decreasing order; `same_items(a, b)` should check whether the two
lists contain the same elements with the same multiplicities,
regardless of order. Which buggy sorting functions would pass one
check but fail the other?

```python exec
id: sorted-and-the-same-things-1
def is_sorted(items):
    return False

def same_items(a, b):
    return False
```

```inputs
guess: yes
is_sorted([1, 2, 2, 5])
is_sorted([3, 1])
is_sorted([])
same_items([3, 1, 2], [1, 2, 3])
same_items([1, 1], [1])
```

```solution
title: with what you've met so far
def is_sorted(items):
    for i in range(len(items) - 1):
        if items[i] > items[i + 1]:
            return False
    return True

def same_items(a, b):
    return sorted(a) == sorted(b)
---
These two together are how to test a sort. Its answer must be sorted *and*
hold what went in. `is_sorted` alone accepts a sort that gives back `[]`
every time, and `same_items` alone accepts one that does nothing.
```

```solution
title: a shorter way you'll meet later
def is_sorted(items):
    return all(items[i] <= items[i + 1] for i in range(len(items) - 1))

def same_items(a, b):
    return sorted(a) == sorted(b)
---
`all()` is `True` when every value it is given is true.
```

## 19. The missing number

A list contains each integer from 1 to `n` exactly once, except for one
missing integer. Its elements may be in any order. Could we implement
`missing(numbers, n)` efficiently using that information? What would
happen if the input contained a duplicate, violating our assumption?

```python exec
id: the-missing-number-1
def missing(numbers, n):
    return 0
```

```inputs
guess: yes
missing([1, 2, 4, 5], 5)
missing([2, 3], 3)
missing([], 1)
```

```hint
You know what the list *should* add up to: 1 + 2 + … + n is n(n + 1)/2,
from [Repeating steps with loops](tutorial:repeating-yourself). What is
the difference between that and what it does add up to?
```

```solution
def missing(numbers, n):
    return n * (n + 1) // 2 - sum(numbers)
---
One pass, no sorting. Sorting and looking for the gap works too, and so
does checking each number from 1 to n. The sum uses something you *know*
about the data, not only what you can see in it, and that is usually where
the good answer is.
```

## 20. Somebody else's function

A classmate offers a function that works on the examples they have
tried. What would help us decide whether to reuse it? Could we describe
its contract, design a test and examine whether it has any side effects?

<details class="dl-answer"><summary>answer</summary>

We might begin by examining the intended inputs and outputs, then choose
ordinary examples and meaningful boundaries. Does the function modify
its input, or depend on information outside its arguments? Is its result
expected to be deterministic? How does it communicate an unsupported
input? The answers help us decide whether it is suitable for the role
we want it to play.

</details>
