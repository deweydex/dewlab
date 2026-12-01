---
title: "Powers: a closer look at ** and ^"
year: "2026-2027"
version: 2026.11.30.1
---

# Powers: a closer look at ** and ^

In [Algorithms, pseudocode and your first Python](tutorial:first-steps#a-few-more-things-python-can-do),
we used `2 ** 3` to calculate two to the power of three. Many
calculators and spreadsheets express the same calculation using a
different symbol, `2^3`, which raises a question about Python:
can we use either notation? Let's consider two possibilities.

**Idea A.** The symbol `^` represents a power on many calculators and in
spreadsheets, and perhaps Python follows the same convention. Under that
interpretation, `2 ^ 3` would be another way to write `2 ** 3`.

**Idea B.** In Python, exponentiation uses `**`, and the caret symbol
`^` represents a different operation altogether.

## An experiment

We can distinguish the two ideas with just two lines of code. According
to idea A, both lines would display 8, while idea B suggests that we
might see a different number or an error from the second line.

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

The second line displays 1. Rather than treating the caret as a power,
Python performs a logical operation on the binary digits of the two
integers. For us as programmers, this is particularly worth noticing:
the absence of an error message does not establish that our code
expresses the calculation we intended.

Could the two operators ever give us the same number? We can return
to the *cell*{.term} above and look for a pair of operands for which
the results agree.

<details class="dl-answer"><summary>one pair of values</summary>

For some small examples, the operations behave quite differently:
`2 ^ 2` gives 0 rather than 4, while `5 ^ 2` gives 7 rather than 25.
Among pairs of whole numbers from 0 to 20, the only pair for which
both operations agree is 1 and 0, since `1 ^ 0` and `1 ** 0`
both give 1.

That pair illustrates another point about testing. If we had happened
to choose those numbers in our first experiment, we might have been
persuaded by idea A, even though we were comparing different operations.

</details>

## What each idea counts

For positive whole-number exponents, the exponent tells us how many
copies of the base to multiply. In a language where the caret denotes
exponentiation, `2 ^ 3` would therefore represent
$2 \times 2 \times 2 = 8$, just as the formula `=2^3` does in many
spreadsheets.

In Python, the caret instead directs us to the binary representations
of the integers. Binary notation uses two digits, 0 and 1, and we can
compare the two numbers position by position, producing a 1 where
their digits differ and a 0 where they agree. We call this operation
*exclusive or*{.term}, or XOR. For the expression `2 ^ 3`, the
calculation looks like this:

| | left place | right place |
|---|---|---|
| 2 in binary | 1 | 0 |
| 3 in binary | 1 | 1 |
| result | 0 (same) | 1 (differ) |

The result, `01` in binary, is the number 1 that we saw in the
experiment. The differing conventions have a history: C uses `^`
for exclusive or, while Fortran uses `**` for exponentiation.

Now that we have an explanation for both results, we can explore
how the operations behave as one of the numbers changes. The slider
in the following cell varies the left operand, the number on the
left of the operator, while the right operand stays at 3. Alongside
the decimal results, we can see the binary representations written
using five digits.

```python exec
id: what-each-idea-counts-1
left = slider("left", 0, 20, step=1, value=2, id="left").value
right = 3

print(f"{left} in binary:  {left:05b}")
print(f"{right} in binary:  {right:05b}")
print(f"{left} ^ {right} = {left ^ right}   in binary: {left ^ right:05b}")
print(f"{left} ** {right} = {left ** right}")
```

As the slider moves from 0 to 20, the power grows rapidly. Do the
results of XOR follow a similarly increasing pattern? Looking
at the binary rows, we might be able to predict which digits change
in the result before we examine the corresponding decimal number.

## Where else it happens

Another question about powers concerns the relationship between
exponentiation and the minus sign. When we write `-3 ** 2`, there
are two calculations we might have in mind: squaring negative three,
or squaring three and negating the result.

```python exec
id: where-else-it-happens-1
print(-3 ** 2)
```

```predict
type: number

What number do you expect this cell to display?
```

The result is -9, because exponentiation takes precedence over the
minus sign in this expression. Python therefore squares 3 before
negating the result, following the same convention we use when
writing $-3^2$ in mathematics.

If our intention were to square negative three, how could we use
parentheses to express that grouping and obtain a result of 9?

<details class="dl-answer"><summary>one possible change</summary>

`print((-3) ** 2)`. By grouping the negative number within
parentheses, we make $-3$ the base of the power.

</details>

## Where to read more

The Python documentation includes a table of
[operator precedence](https://docs.python.org/3/reference/expressions.html#operator-precedence),
which we can consult when investigating how Python groups expressions
containing more than one operator.
