---
title: "Dividing: a closer look at //, / and 0.1"
year: "2026-2027"
version: 2026.11.30.1
---

# Dividing: a closer look at //, / and 0.1

In [Algorithms, pseudocode and your first Python](tutorial:first-steps#a-few-more-things-python-can-do),
we used `17 // 5` to find the number of complete groups of five
that could be made from 17 objects. The result was 3, but there are
two ways we might arrive at that number, and we have not yet
established which of them describes Python's behaviour.

**Idea A.** The operator `//` divides the two numbers and removes
the fractional part of the result, so the quotient 3.5 from
`7 / 2` becomes 3.

**Idea B.** The operator `//` divides the numbers and rounds down
to the greatest integer less than or equal to the quotient. Since
3 is the greatest integer below 3.5, this idea also predicts 3.

How could we design an experiment that distinguishes the two ideas?

## An experiment

When the quotient is negative, removing the fractional part and
rounding down no longer necessarily give the same answer. The
expression `-7 / 2` gives -3.5, which would become -3 according
to idea A or -4 according to idea B. What do you expect Python to
display on the second line?

```python exec
id: an-experiment-1
print(-7 / 2)
print(-7 // 2)
```

```predict
type: number

What will the last line print?
```

The result is -4. On a number line, rounding down means moving
towards smaller values, which lie to the left. If we begin at -3.5,
that means moving further away from zero rather than towards zero.

We can use the same cell to explore other divisions, looking for
examples where the two ideas give us the same result and examples
where they differ. What determines whether they agree?

<details class="dl-answer"><summary>how floor division rounds</summary>

For positive quotients, rounding down and removing the fractional
part give the same integer. The distinction emerges when we look
at negative quotients that are not already whole numbers:
`-7 // 2` gives -4, whereas truncating -3.5 towards zero would
give -3. If the quotient is an integer to begin with, neither
operation changes its value, as we can see with `-8 // 2`.

</details>

## What each idea does

Both ideas describe a relationship between the quotient and a
nearby integer, but each chooses that integer according to a
different principle. Truncation (idea A) moves towards zero,
regardless of which side of zero the number lies on, whereas
floor division (idea B) chooses an integer no greater than the
quotient.

The two directions coincide for positive numbers. For negative,
non-integer quotients, however, they lead to neighbouring integers
on opposite sides of the quotient. This gives us a prediction
that we can investigate with the slider below, which varies the
numerator while keeping the denominator at 4. We can compare the
result of ordinary division, the result after truncation with
`int()`, and the result of floor division.

```python exec
id: what-each-idea-does-1
top = slider("top", -20, 20, step=1, value=-7, id="top").value
bottom = 4

answer = top / bottom
cut_off = int(answer)
rounded_down = top // bottom

print("top / bottom       =", answer)
print("idea A (cut off)   =", cut_off)
print("idea B (round down) =", rounded_down)
print("top // bottom      =", top // bottom)
```

As we move through the negative values of `top`, which numerators
produce different results for the two ideas? Are there any
negative numerators for which the results agree?

Our interpretation of floor division also helps explain the
behaviour of the remainder operator, `%`. For example,
`-7 // 2` is -4 and `-7 % 2` is 1. We can reconstruct the
original number by multiplying the quotient by the divisor and
adding the remainder: $-4 \times 2 + 1 = -7$.

Truncation would give us a different pair, -3 and -1, with the
same reconstruction property. Python's choice of floor division
means that when the divisor is positive, the remainder is
always zero or positive. This will become particularly useful
when we want to describe values that cycle through a range,
such as positions in an alphabet.

## Where else it happens

So far, our experiments have concerned the interpretation of
operators. There is another source of unexpected results in
arithmetic programs: the way a computer represents numbers.
From what we know of decimal arithmetic, what would we expect
to see when we run these two lines?

```python exec
id: where-else-it-happens-1
print(0.1 * 3)
print(0.3)
```

```predict
type: choice

Will the two lines be the same?

- Yes
  - Three tenths are 0.3.
- No
```

The first line displays 0.30000000000000004, whereas the second
displays 0.3. To understand why, consider the problem of writing
one third in decimal notation. However many digits we write,
there will always be another 3, so any finite decimal
representation can only approximate the fraction.

A similar problem arises in binary, the notation used by
Python's usual floating-point format, when we try to represent
one tenth. Python stores a nearby representable value and rounds
the result of the multiplication to another representable value;
together, those approximations account for the difference between
the two displayed numbers.

Even calculations that are mathematically equivalent can therefore
produce slightly different floating-point results. On later pages,
we will consider how to compare *floats*{.term} within a chosen
tolerance when exact equality is not what our problem requires.

## Where to read more

The Python tutorial explores the representation of one tenth and
the consequences of using floating-point arithmetic in
[Floating-point arithmetic: issues and limitations](https://docs.python.org/3/tutorial/floatingpoint.html).
