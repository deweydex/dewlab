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

If two scores tie for first place, what counts as second? If a shop
offers two discounts, does the order matter? Working through a small
example by hand can help us decide what our program should do.

Several cells below contain the beginning of a function. The first
version might give the same answer for every input. We can use the
examples beneath it to work out what we want the function to return,
then change the code and compare the results. Which other input would
help you decide whether your idea works?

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
We visit the marks twice. The first pass gives us the mean, so we
know which marks to keep on the second pass. With no marks, we return
`[]` before we get to the division. What would the divisor be if we
left out that check?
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

A shop offers two discounts. A customer with a loyalty card brings
a €50 order to the till. Which discounts apply?

Here are the shop’s rules, in the order it uses them.

1. An order over €50 gets 10% off.
2. A loyalty card takes €5 off **any** order, even one that didn’t
   qualify for the first discount. The price can’t fall below zero.

In `to_pay(total, loyalty)`, `total` is the original price in euros,
zero or more. We use `True` for `loyalty` if the customer has a card
and `False` otherwise. The function returns
the final price rounded to two decimal places. What does the €3 example
below let us check that the €50 example doesn’t?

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
At exactly €50, only the card discount applies, so a cardholder pays
€45. For a €3 order, `max(0, total - 5)` keeps the price at zero.
On a €60 order we first take off €6, then €5. Where would we get a
different answer if the second `if` were an `elif`?

This exercise uses Python floats. A shop could instead keep prices
in cents and decide how to round a discount worth part of a cent.
```

How much difference would it make to reverse the order of the
two discounts? Can you find an order for which it matters
and another for which it does not?

## 7. The longest word, however it is written

Is the exclamation mark part of the word `bridge!`? What about
the hyphen in `co-operate`?

For this version of `longest_word(sentence)`, we split the text at
spaces, tabs and line breaks. Within each piece we convert the text
to uppercase and keep only characters for which `.isupper()` is true.
That makes `bridge!` into `BRIDGE` and `co-operate` into `COOPERATE`.

The function returns the longest word left after those changes.
If two words tie, we keep the first. If nothing is left, we return
the empty string `""`.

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
The first case gives `"BRIDGE"`. In the second, `"BB"` and `"CC"` are
equally long. The test `len(letters) > len(best)` keeps `"BB"`.
What would change if we used `>=`?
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
Sorting keeps every copy of each letter. `LOOP` and `POLO` both give
`['L', 'O', 'O', 'P']`. Which letter would appear twice for `PLOP`?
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

Our function `pair_summing_to(numbers, target)` returns a list of two
values that add up to the target, or `None` if no pair exists.
Any pair that works will do, but the values must come from different
positions. The examples below list the values in their original order.

What should happen with a target of 10 if we have `[5]`? What if
we have `[5, 5]`?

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
The keys are Hopper, Jones, Lovelace and Turing, in that order.
The program follows our rule, but the last word alone misses part
of the surname Sparck Jones. How would the same rule handle a list
where some people write their family name first?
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
Suppose the first cards are 1 and 2. Once we take the 1, the next
comparison is between 4 and 2. Which list’s index moved? When one
hand runs out, what do we already know about the remaining cards?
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
  - That would happen with `items.clear()`. Does assigning a new list change the one that `row` refers to?
- [1, 2, 3]
  - Inside the function, `items` now refers to a new list. The name `row` still refers to the original.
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
integer and a base from 2 through 16. It returns a string representing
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
In [How programming languages came to be](tutorial:how-we-got-here#the-only-language-the-machine-understands),
`to_binary` uses the remainder after division by 2 to find the last
digit. What does `n % base` tell us instead? If the remainder is 15,
which character does `digits[15]` give us?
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
The four calls return `"101010"`, `"FF"`, `"52"` and `"0"`.
The last case never enters the loop. Without the separate check for
zero, what would be in `text` when we returned it?
```

Python's `int(text, base)` provides an independent way to
check the values that our function produces.

## 17. A week of steps

How many days were above average, and how many of those days came
one after another? The two answers might be quite different.

The list called `week` in the next cell includes an eighth day.
We’ll use all eight counts to work out one mean. For any non-empty
list of daily counts, `report(steps)` returns a dictionary with
four entries.

| Key | What the number tells us |
|---|---|
| `"most"` | The first day with the highest count |
| `"fewest"` | The first day with the lowest count |
| `"above average"` | How many days were strictly above the mean |
| `"longest run"` | The length of the longest unbroken run of days above the mean, or 0 if there were none |

We count days from 1. What would all four entries be for just one day?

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
Day 7 has the most steps and day 8 the fewest. The mean is 6,475.
Days 2 and 3 form one run, and days 5, 6 and 7 form another. That
gives us five days above the mean and a longest run of three.

Day 8 brings `run` back to zero. If we returned that value instead
of `longest`, what would we lose? With `[5000]`, the only count is
equal to the mean, so both lengths finish at zero.
```

What if we added a ninth day with 30,000 steps? Before running the
function again, which of the earlier days do you think would still
be above the new mean?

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
What would the list add up to with every number still in it?
In [One to a hundred](tutorial:repeating-yourself-practice#4-one-to-a-hundred)
we paired the first number with the last. For the numbers from 1 to
`n`, the total is `n * (n + 1) // 2`. How does that compare with
the sum of the numbers we have?
```

```solution
def missing(numbers, n):
    return n * (n + 1) // 2 - sum(numbers)
---
For the first example, the numbers from 1 to 5 add up to 15.
The four numbers we have add up to 12. The gap of 3 tells us which
number is missing because we know that exactly one was removed and
none were repeated.
```

What if two numbers went missing from 1 through 5 and the gap
between the sums was 5? How many different pairs could explain it?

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
