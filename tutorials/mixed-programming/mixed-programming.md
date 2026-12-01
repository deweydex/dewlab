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
version: 2026.11.30.1
---

# Mixed problems: programming

How do we recognise the kind of computation a problem needs?
The examples in this collection bring together ideas that we
have explored separately. Some have several possible solutions,
and some involve making a decision about what the result should
mean.

The example calls offer a place to record predictions and
compare them with your program's results. As you develop an
approach, you may also discover cases you want to test or
questions you want to investigate further.

## 1. Even, odd and zero

Suppose we want a report about a collection of integers. The
function `parity_counts(numbers)` should return three counts
in the following order:

- the number of even integers;
- the number of odd integers;
- the number of zeros.

Zero contributes to both the even count and the zero count.
Is there a relationship between the three counts and the
length of the original collection?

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

Which marks in a collection are strictly above its arithmetic
mean? Our function, `above_average(marks)`, should return
those marks in their original order, including any repeats.
An empty input produces an empty list.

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

Imagine awarding prizes for the two highest different scores
in a competition. When the scores are 5, 5 and 3, the
second-highest different score is 3. That is different from
asking which score comes second in a ranking of every entry.

The function `second_largest(numbers)` returns that
second-largest distinct value, or `None` if fewer than two
distinct values exist.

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

A counting game has a rule for replacing particular numbers
with words. Our `fizzbuzz(n)` function should return:

- `"FizzBuzz"` for multiples of both 3 and 5;
- `"Fizz"` for other multiples of 3;
- `"Buzz"` for other multiples of 5;
- the integer as a string otherwise.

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

A different version of the game might let its players choose
the numbers and the words. What would change in your
implementation?

## 5. Threes and fives

Among the integers from 1 through 999, how many are divisible
by 3 or 5? What do those integers add up to?

The variables `count` and `total` will hold the two results.
We might also investigate whether we can reach the same
answers using arithmetic alone, without examining each integer.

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

A shop takes 10% off orders over €50 and, after that discount,
takes a further €5 off for customers with a loyalty card.
The final price cannot be negative.

Our function `to_pay(total, loyalty)` accepts a non-negative
order total and a Boolean indicating whether the customer
has a loyalty card. Its result is the price rounded to
two decimal places.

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

How much difference would it make to reverse the order of the
two discounts? Can you find an order for which it matters
and another for which it does not?

## 7. The longest word, however it is written

A program that examines text needs to decide what counts
as a word. We will use the whitespace-separated pieces of
a string, convert each to uppercase and retain just the
characters for which `.isupper()` is true.

The function `longest_word(sentence)` returns the longest
resulting word, keeping the first in the event of a tie.
A sentence with no such letters gives an empty string.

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

Consider the word "co-operate". Would you want to count it
as one word, or two? How might that decision affect a report
on an entire book?

## 8. The three commonest words

Imagine a tool that gives us a quick description of a text.
One piece of that description could be a ranking of its
most frequently occurring words.

The list `top` should contain up to three words from
`sentence`, in descending order of frequency. If two words
occur equally often, the one that first occurs in the
sentence comes first in the result. For this example,
the words are already lowercase and separated by spaces.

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

Would a report of the most frequent words in a book tell
us much about its subject? Perhaps we could develop another
version that allows us to exclude common words such as "the".

## 9. Anagrams

LISTEN and SILENT are anagrams: each letter occurs the same
number of times in both words, although their positions differ.

We want a function, `same_letters(a, b)`, to decide whether
two uppercase words contain the same letters with the same
counts. The example involving LOOP and PLOP is worth examining:
having the same distinct letters is not sufficient.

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

We could use this function to build a game that finds
anagrams in a list of words. How could the program group
many words without having to compare every pair?

## 10. Ten thousand lookups

A program receives 10,000 requests to look up numbers in a
sorted collection containing one million values.

What search strategy would you choose? We can compare two
approaches by estimating the number of elements each needs
to inspect. The estimate may depend on whether a requested
value is present and how likely it is to occur at a given
position.

<details class="dl-answer"><summary>answer</summary>

Binary search needs at most 20 inspections per request, or
200,000 altogether. Linear search averages 500,000.5
inspections if there is exactly one match, equally likely
to be at any position: around five billion altogether.
An absent value requires a million inspections.

These are counts of inspected elements rather than measured
running times. If the collection began unsorted, our decision
would also need to account for the work of sorting it.

</details>

## 11. A pair that adds up

Suppose a puzzle asks us to choose two entries from a list of
numbers so that their sum is a particular target.

The function `pair_summing_to(numbers, target)` returns any
two values from distinct positions whose sum equals the
target, or `None` if no pair exists. The same value may
appear twice in a result, provided that two occurrences
exist in the input.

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

Once we have an approach, we could compare its work with
another one on a much longer list. Which cases might
require the greatest number of operations?

## 12. By surname

The names in the next cell are represented as strings.
Suppose a contact list uses the last whitespace-separated
word of each name as its sorting key. The resulting list,
`by_surname`, should contain the original names in that
order.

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

The choice of representation matters here. What information
could a contact record store so that its sorting key does
not have to be inferred from the person's full name?

## 13. Merging two sorted lists

Two people have each arranged their own cards in ascending
order. We would like to combine the two hands into one
ordered collection.

The function `merge(a, b)` should return a new ascending
list containing every element of both inputs, including
duplicates. Both input lists are already sorted. Our
challenge is to exploit their order without sorting the
result.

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

A program is intended to display the mean brightness of
a row of pixels alongside its name. It begins with a
calculation that appears to work, but the complete
program raises an exception.

How can we follow the value from the calculation through
the function calls and identify the cause of the exception?

```python exec
id: where-the-none-came-from-1
def average(values):
    print(sum(values) / len(values))


def report(name, values):
    return name + ": " + str(round(average(values), 1))


print(report("row 1", [30, 90, 250]))
```

<details class="dl-answer"><summary>answer</summary>

The call to `average` displays approximately 123.33. It
then returns `None` because its body does not contain a
return statement. The call to `round()` inside `report`
therefore receives `None` and raises a `TypeError`.

Changing the `print` to a `return` lets the calculated
value become part of the report. The choice about how to
display that value belongs to the code that uses it.

</details>

## 15. A list that will not empty

The name of this function suggests that it prepares a list
for a fresh start. What effect will it have on the caller's
list?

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

The result is `[1, 2, 3]`. Within the call, the assignment
`items = []` changes the object that the local name refers
to. The caller's name `row` still refers to the original
list.

An operation that modifies the existing list, such as
`items.clear()`, would have a different effect. Which
approach would be appropriate if another part of a program
also referred to the original list?

</details>

## 16. Any base

We have written functions that convert integers to binary
and hexadecimal. What if the base were another input to
the calculation?

The function `to_base(n, base)` accepts a non-negative
integer and a base from 2 through 16. Its result represents
that integer using the digits `0123456789ABCDEF`, with no
leading zeros except for the representation of zero itself.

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

Python's `int(text, base)` provides an independent way to
check the values that our function produces.

## 17. A week of steps

A person records their daily step counts and wants to learn
something about their activity over several days. Our
function `report(steps)` accepts a non-empty list of counts
and produces a dictionary with four entries:

- `"most"`: the first day with the highest count;
- `"fewest"`: the first day with the lowest count;
- `"above average"`: the number of days strictly above the mean;
- `"longest run"`: the longest sequence of consecutive days
  strictly above the mean.

The day numbers start at 1. Although the example variable
is called `week`, there are eight daily counts in it.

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

Could a person maintain their longest run by adding just one
new count each day? Consider what happens to the mean and
the definition of a run when a new measurement arrives.

## 18. Sorted, and the same things

Imagine reviewing a classmate's sorting algorithm. We know
two properties that its result should have: the elements
are in non-decreasing order, and all original occurrences
are preserved.

Two functions could help us test those properties.
`is_sorted(items)` returns whether the list is ordered.
`same_items(a, b)` returns whether two lists contain the
same elements with the same counts, regardless of order.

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

Can you invent a deliberately faulty sorting algorithm
that passes exactly one of these checks?

## 19. The missing number

We know that a list was made by taking the integers from
1 through `n`, removing one, and shuffling the remainder.

Our function `missing(numbers, n)` should identify the
missing integer. Each other integer appears exactly once.
What can we use about the way the list was made to reduce
the work of finding the missing value?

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

If two numbers were missing instead of one, would the same
information identify them both?

## 20. Somebody else's function

A classmate has developed a function that you would like to
use in a project. They have shown you an example that works.

What would you want to know about the function? Perhaps
there is an input you could examine together or a property
you would like to test. We can consider how it communicates
its results, whether it changes its arguments and what
assumptions it makes about them.

<details class="dl-answer"><summary>one way to approach it</summary>

We might begin with the function's intended purpose and
trace a small example through it. A few tests could
investigate the result and any effects on the data supplied.
Its contract might identify a range of supported inputs
and describe what happens outside that range.

Our decision about reusing the function will depend on the
particular role it needs to play in the new program.
Understanding an existing tool is part of designing
something with it.

</details>
