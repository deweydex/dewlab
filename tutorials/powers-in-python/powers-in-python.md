---
title: "Powers: a closer look at ** and ^"
year: "2026-2027"
version: 2026.11.30.1
---

# Powers: a closer look at ** and ^

In [Algorithms, pseudocode and your first Python](tutorial:first-steps#a-few-more-things-python-can-do),
`2 ** 3` gave 8: two to the power of three. On some calculators and in spreadsheets, the same calculation is written
as `2^3`. Does that notation carry over to Python? There are two possibilities.

**Idea A.** The symbol `^` represents a power on many calculators and in
spreadsheets. Perhaps Python uses the same convention: `2 ^ 3` would
then be another way to write `2 ** 3`.

**Idea B.** In Python, only `**` means a power. `^` does some other job.

## An experiment

The two ideas give us different predictions for the cell below. If idea A
is right, both lines will display 8. Under idea B, we would expect a different
result or an error from the second line.

```python exec
id: an-experiment-1
print(2 ** 3)
print(2 ^ 3)
```

```predict
type: choice

What will the second line print?

- 8
  - This is what idea A predicts.
- 1
- An error
```

The second line displays 1, supporting idea B. Python recognises `^` as an
operator for a logical operation on binary digits. This is an important
kind of mistake to recognise: a program can run successfully and still
produce a result that differs from what we intended.

Can we find a pair of numbers for which both operators give the same
result? The *cell*{.term} above is a place to experiment with different
pairs.

<details class="dl-answer"><summary>one pair of values</summary>

Very few pairs agree. `2 ^ 2` is 0 and `2 ** 2` is 4. `5 ^ 2` is 7 and
`5 ** 2` is 25. Even `0 ^ 1` gives 1 and `0 ** 1` gives 0. With whole
numbers from 0 to 20, only `1 ^ 0` and `1 ** 0` agree: both give 1. So a
test with ordinary numbers almost always shows the mistake, if somebody
checks the answer.

</details>

## What each idea counts

Under idea A, the exponent tells us how many copies of the base to multiply
together. On a calculator that uses `^` for powers, `2 ^ 3` gives
$2 \times 2 \times 2 = 8$. A calculator key marked `^` and the spreadsheet
formula `=2^3` do this.

Under idea B, Python works with the binary representation of each integer.
Binary uses only the digits 0 and 1. Comparing the digits in each position
produces a 1 where they differ and a 0 where they agree. This operation is called *exclusive or*{.term}. For `2 ^ 3`:

| | left place | right place |
|---|---|---|
| 2 in binary | 1 | 0 |
| 3 in binary | 1 | 1 |
| result | 0 (same) | 1 (differ) |

The result is `01` in binary, which is 1. That is what the experiment
printed.

These conventions have a history: C uses `^` for exclusive or, while
Fortran uses `**` for exponentiation.

We can compare the two operations using the cell below. The slider varies
the left operand (the number on the left of the operator), while the right
operand remains 3. Alongside the decimal results, the cell displays the
binary representations using five digits.

```python exec
id: what-each-idea-counts-1
left = slider("left", 0, 20, step=1, value=2, id="left").value
right = 3

print(f"{left} in binary:  {left:05b}")
print(f"{right} in binary:  {right:05b}")
print(f"{left} ^ {right} = {left ^ right}   in binary: {left ^ right:05b}")
print(f"{left} ** {right} = {left ** right}")
```

As the slider moves from 0 to 20, how does each result change? The binary
rows give us another way to investigate the pattern. Which positions
change in the `^` result?

## Where else it happens

A second question concerns the order of operations. Does Python interpret
`-3 ** 2` as the square of negative three, or as the negative of three squared?

```python exec
id: where-else-it-happens-1
print(-3 ** 2)
```

```predict
type: number

What number do you expect this cell to display?
```

The result is -9. Exponentiation takes precedence over the minus sign here:
Python squares 3 to get 9, then negates the result. The same convention
applies to the mathematical expression $-3^2$.

How might we change the expression in the cell above so that the base of
the power is $-3$ and the result is 9? Brackets offer a way to group the
negative number.

<details class="dl-answer"><summary>one possible change</summary>

`print((-3) ** 2)`. The brackets group the negative number, making $-3$ the base of the power.

</details>

## Where to read more

Python's documentation lists the operators in order of precedence:
[operator precedence](https://docs.python.org/3/reference/expressions.html#operator-precedence).
