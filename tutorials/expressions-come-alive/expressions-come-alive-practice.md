---
title: "Polynomials: representing and combining them in Python — Practice"
practice_for: expressions-come-alive
year: "2026-2027"
version: 2026.12.30.1
worlds:
  rockets: Rockets. Can two rockets reach the same height at the same time?
  electronics: Electronics. Can more current mean less power for a circuit?
---

# Polynomials: representing and combining them in Python — Practice

Why do the digits of $11^4 = 14641$ appear in an algebra
problem? In problems 14 and 19 we’ll see where those digits
come from and why the pattern seems to break at the next power.

You could start with the brackets, try the list puzzles or
take the question in your world first. Each problem has a
worked answer. The expansion problems draw on an earlier
worksheet on expanding brackets.

## Expanding

The first cell multiplies two polynomials. If you expand
$(x + 3)(x + 2)$ on paper, which number will come **first**
in the printed list? To check another product, you can
change the two lists in the last line.

```python exec
id: expanding-1
def multiply_poly(a, b):
    """Multiply two polynomials given as coefficient lists, index = power."""
    result = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        for j, cb in enumerate(b):
            result[i + j] += ca * cb
    return result


# (x + 3)(x + 2), with the constant first
print(multiply_poly([3, 1], [2, 1]))
```

**1.** The example gives `[6, 5, 1]` for $x^2 + 5x + 6$.
Expand any two of the following. Can you predict the first
two entries of the other lists before multiplying out?

- (a) $(t + 2)(t + 5)$
- (b) $(p + 6)(p + 3)$
- (c) $(m + 4)(m + 7)$
- (d) $(k + 8)(k + 2)$

<details class="dl-answer"><summary>answer</summary>

(a) $t^2 + 7t + 10$. (b) $p^2 + 9p + 18$. (c) $m^2 + 11m + 28$. (d) $k^2 + 10k + 16$.

For $(x + a)(x + b)$ the list is `[a*b, a+b, 1]`. In (a)
the constant is $2 \times 5 = 10$ and the coefficient of $t$
is $2 + 5 = 7$. The list is `[10, 7, 1]`. In the expansion we
usually write the highest power first.

Going back from an expansion to the brackets is called
*factorising*. Looking for two numbers with the right sum
and product helps us do this in
[Solving equations: linear, quadratic and simultaneous](tutorial:cracking-equations).

</details>

**2.** Expand $(n + 5)(n + 5)$ and $(w + 3)(w + 3)$. Can you see a
general rule?

<details class="dl-answer"><summary>answer</summary>

They are $n^2 + 10n + 25$ and $w^2 + 6w + 9$.

The rule is $(x + a)^2 = x^2 + 2ax + a^2$. The middle coefficient is
$2a$ because each bracket contributes one $ax$ when we multiply
its $a$ by the other bracket’s $x$.

</details>

**3.** Does either of these rules work for *every* pair of
non-negative numbers $a$ and $b$?

- $(a - b)^2 = a^2 - b^2$
- $\sqrt{a + b} = \sqrt{a} + \sqrt{b}$

Both work when $b = 0$. What other values would put the
rules to a better test?

<details class="dl-answer"><summary>answer</summary>

One counterexample is enough to rule out each claim.

$(a - b)^2 = a^2 - 2ab + b^2$. With $a = 5$ and $b = 3$, $(5 - 3)^2 = 4$,
but $5^2 - 3^2 = 16$. The expression $a^2 - b^2$ is $(a - b)(a + b)$,
which is a different product.

For the second rule, we can use two squares whose sum is also a square.
$\sqrt{9 + 16} = \sqrt{25} = 5$, but $\sqrt{9} + \sqrt{16} = 7$.

For comparison, squaring a product does work term by term.
We can rearrange $(ab)(ab)$ as $a^2 b^2$.

</details>

**4.** Which product will have no $x$ term? Expand each one to check.

- (a) $(x - 3)(x + 5)$
- (b) $(x - 4)(x - 6)$
- (c) $(x + 7)(x - 7)$
- (d) $(x - 5)^2$

<details class="dl-answer"><summary>answer</summary>

(a) $x^2 + 2x - 15$. (b) $x^2 - 10x + 24$. (c) $x^2 - 49$. (d) $x^2 - 10x + 25$.

(c) is called the *difference of two squares*: $(x + a)(x - a) = x^2 - a^2$.
The two middle terms, $-7x$ and $+7x$, cancel. In the list
`[-49, 0, 1]` the zero marks the cancellation.

</details>

**5.** Expand each product. In (b), which two numbers need
to be added to find the coefficient of $x$?

- (a) $(2x + 3)(x + 4)$
- (b) $(3x - 1)(2x + 5)$
- (c) $(5x + 2)^2$

<details class="dl-answer"><summary>answer</summary>

(a) $2x^2 + 11x + 12$. (b) $6x^2 + 13x - 5$. (c) $25x^2 + 20x + 4$.

In (b), $3x$ times 5 gives $15x$, while $-1$ times $2x$
gives $-2x$. Together they give $13x$.

</details>

**6.** Expand $(x + 2)(x^2 + 3x + 1)$.

<details class="dl-answer"><summary>answer</summary>

Multiplying by $x$ gives $x^3 + 3x^2 + x$.
Multiplying by 2 gives $2x^2 + 6x + 2$.
Adding the two rows gives $x^3 + 5x^2 + 7x + 2$.

A *binomial* has two terms. FOIL names the four products
from two binomials. Here we have two terms in one bracket
and three in the other, so there are six products to gather
into four places.

</details>

## Polynomials as lists

**7.** Write each one as a coefficient list, with the constant first.

- (a) $3x^2 + 5x - 2$
- (b) $2x^3 - 3x^2 + 1$
- (c) $7$
- (d) $x^5$

<details class="dl-answer"><summary>answer</summary>

(a) `[-2, 5, 3]`. (b) `[1, 0, -3, 2]`. (c) `[7]`. (d) `[0, 0, 0, 0, 0, 1]`.

Index $i$ holds the coefficient of $x^i$. So a missing power has a
coefficient of zero, and in (b) and (d) its place must stay in the list.
Those zeros say "no term with this power".

</details>

**8.** At $x = 1$ we can add the coefficients. At $x = -1$
some terms change sign. Which positions in `[1, 2, 3, 4]`
will contribute negative numbers?

```python exec
id: evaluate-at-minus-one
def evaluate_poly(coeffs, x):
    """The value at x of the polynomial whose coefficients are in coeffs."""
    total = 0
    for i, c in enumerate(coeffs):
        total = total + c * x ** i
    return total


print(evaluate_poly([1, 2, 3, 4], -1))
```

```predict
type: number

What number will the cell print?
```

<details class="dl-answer"><summary>answer</summary>

It prints $-2$.

The polynomial is $4x^3 + 3x^2 + 2x + 1$. At $x = -1$, an odd power is
$-1$ and an even power is $+1$. So the value is $-4 + 3 - 2 + 1 = -2$.
In list order, indices 1 and 3 supply the negative terms.
Starting with the constant gives $1 - 2 + 3 - 4$, the same total.

</details>

**9.** Suppose we pass 11 coefficients, from the constant to
the $x^{10}$ term, to the function above. How many times does
the loop use `*`, and how many times does the loop use `**`?
Could we get the same answer without using `**`?

<details class="dl-answer"><summary>answer</summary>

The loop visits 11 entries. Each time round, `x ** i` raises
`x` to a power and `c *` multiplies the result by the
coefficient. That gives 11 uses of each operator. Counting
the operators doesn’t tell us how Python computes each power.

**Horner’s method** starts at the other end of the list.
We can rewrite $3x^2 + 5x - 2$ as $(3x + 5)x - 2$.

```python
def evaluate_poly(coeffs, x):
    total = 0
    for c in reversed(coeffs):
        total = total * x + c
    return total
```

At $x = 4$ the running total goes from 0 to 3, then to
17, then to 66. Each step multiplies the previous total
by 4 and adds the next coefficient.

For 11 entries this loop still uses 11 multiplications, but
no `**`. The first multiplication gives zero. Starting with
the leading coefficient and looping over the other ten
would save one more multiplication.

</details>

**10.** Changing the order of two polynomials shouldn’t
change their sum. Predict what the second call will print,
then swap the lists in that call and run the cell again.
How could you make both orders give the same correct list?

```python exec
id: add-with-a-short-loop
def add_poly(a, b):
    """The sum of two polynomials, as a new coefficient list."""
    result = []
    for i in range(len(a)):
        result.append(a[i] + b[i])
    return result


print(add_poly([-2, 5, 3], [7, -3, 1]))
print(add_poly([3, 2], [-2, 5, 3]))
```

<details class="dl-answer"><summary>answer</summary>

In the original order the second call prints `[1, 7]`. It should be `[1, 7, 3]`, which is
$3x^2 + 7x + 1$. The loop only goes as far as the end of `a`, so the
$3x^2$ is lost without any error. The other way round, `b` is the
shorter list, and `b[2]` raises an `IndexError`.

```python
def add_poly(a, b):
    """The sum of two polynomials, as a new coefficient list."""
    length = max(len(a), len(b))
    a = a + [0] * (length - len(a))
    b = b + [0] * (length - len(b))
    result = []
    for i in range(length):
        result.append(a[i] + b[i])
    return result
```

Adding zeros at the end of the shorter list preserves the
powers. Now either order gives `[1, 7, 3]`. Testing both
orders exposed a mistake the first run didn’t report.

</details>

**11.** How many entries will the product have? Predict the list,
then use the brackets to account for any zeros in the output.

```python exec
id: product-length
def multiply_poly(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            result[i + j] = result[i + j] + a[i] * b[j]
    return result


print(multiply_poly([1, 0, 0, 1], [1, 1]))
```

<details class="dl-answer"><summary>answer</summary>

It prints `[1, 1, 0, 1, 1]`, a list of 5.

The polynomials are $x^3 + 1$ and $x + 1$, of degree 3 and 1. The
product has degree $3 + 1 = 4$, so it has 5 coefficients:
$(x^3 + 1)(x + 1) = x^4 + x^3 + x + 1$. There is no $x^2$ term, so a 0
keeps its place.

</details>

**12.** Sort the equations into three groups. Which hold for
every real $x$ (identities), which hold for some but not all
values, and which never hold?

The cell tests (d) at four inputs. What would explain the gap
between the last two columns, even for inputs we haven’t tried?

- (a) $(x + 1)^2 = x^2 + 2x + 1$
- (b) $2x + 3 = 11$
- (c) $x(x + 2) = x^2 + 2x$
- (d) $(x - 1)(x + 1) = x^2 + 1$

```python exec
id: identity-or-equation
for x in [-2, 0, 1, 4]:
    print(x, (x - 1) * (x + 1), x ** 2 + 1)
```

<details class="dl-answer"><summary>answer</summary>

- **Always.** Expanding the brackets in (a) and (c) gives
  the expression on the right in each case.
- **Sometimes.** In (b), subtracting 3 leaves $2x = 8$, so
  only $x = 4$ works.
- **Never.** In (d), the left side expands to
  $x^2 - 1$. The right side is $x^2 + 1$, always 2 more.
  The four rows illustrate the gap. The expansion explains
  why the gap stays the same.

</details>

## Verification

**13.** Could you check the product in problem 11 without
expanding the brackets by hand? What could one disagreement
tell you? What would you need to know before agreement could
settle the question?

<details class="dl-answer"><summary>answer</summary>

We can multiply the two values at a chosen $x$, then compare
with the value of the proposed product at the same $x$.

To try the check, run the cells in 8 and 11. Below the function
in 11, set `a = [1, 0, 0, 1]`, `b = [1, 1]` and
`product = multiply_poly(a, b)` on separate lines. The loop
below uses `assert` to stop if the gap reaches `1e-9`, one
billionth. If all the checks pass, the loop prints nothing.

```python
for x in [-3, -1, 0, 0.5, 2, 7]:
    assert abs(evaluate_poly(product, x)
               - evaluate_poly(a, x) * evaluate_poly(b, x)) < 1e-9
```

One exact disagreement rules out an identity. A tiny gap in
a calculation with floats could also come from rounding. This
loop accepts small differences, so passing the test alone
doesn’t establish an identity.

For a proof here, both polynomials have degree at most 4.
Five distinct inputs with **exact** agreement suffice.
We could use the five integer inputs in the loop and compare
the integer results with `==`. This would establish the
product for these lists. Other inputs to `multiply_poly`
could still uncover a bug.

</details>

**14.** The product of `[1, 2, 1]` and `[1, 1]` should be
`[1, 3, 3, 1]`. Evaluate both sides at $x = 10$. Why do the
digits of the result look like the coefficients?

The pattern works for $11^4 = 14641$. Where have the two 10s
in the next row of Pascal’s triangle gone in $11^5 = 161051$?

<details class="dl-answer"><summary>answer</summary>

At 10, the two lists give $1 + 20 + 100 = 121$ and
$1 + 10 = 11$. Their product is 1331. The proposed list
gives $1 + 30 + 300 + 1000 = 1331$ too.

Each power of 10 gives a decimal place. As long as each
coefficient is a digit from 0 to 9, we can read the list
from right to left in the number.

For $(x + 1)^5$ the list is `[1, 5, 10, 10, 5, 1]`.
Ten hundreds give us 1,000. Together with the ten thousands
already there, we have 11,000. So the total is
$100000 + 50000 + 11000 + 50 + 1 = 161051$.

Could we give each coefficient two places instead? Try
$101^5$, which uses $x = 100$. Grouping the digits in pairs from
the right gives $1\,05\,10\,10\,05\,01$.

</details>

## Your world

**15.** What can we learn by taking the difference?

<div class="dl-world" data-world="rockets">

Two rockets start coasting at the same instant, both moving
straight up. One begins 2 m above the ground at 15 m/s.
The other starts a metre lower at 20 m/s. We’ll ignore air
resistance and follow them while both are in flight.

- First height in metres after $t$ seconds: $2 + 15t - 4.9t^2$.
- Second height: $1 + 20t - 4.9t^2$.

When will the rockets be level? You could subtract the first
height from the second on paper, or use the lists below to
calculate the gap. What shape would the graph of the gap have?

```python exec
id: your-world--rockets
first = [2, 15, -4.9]
second = [1, 20, -4.9]
```

<details class="dl-answer"><summary>answer</summary>

Subtracting the first height from the second gives $-1 + 5t$ metres.

```python
gap = []
for i in range(3):
    gap.append(second[i] - first[i])
print(gap)
```

The cell with the loop added prints `[-1, 5, 0.0]`. Gravity
gives both rockets the same acceleration in this model, so
the $-4.9t^2$ terms cancel. The second rocket starts 1 m
lower and gains 5 m each second. After just $1/5$ of a
second the rockets are level. The gap follows a straight
line even though both height graphs curve.

</details>

</div>

<div class="dl-world" data-world="electronics">

In our model a 12 V supply provides $12I$ watts when the
current is $I$ amps. Its internal resistance turns $2I^2$
watts into heat. The rest reaches the external circuit.

At 1 A and 5 A the circuit receives the same power.
How much more heat does the supply produce each second at
5 A? You could subtract the power lost as heat from the
total using the lists below, or work with the formulae.

```python exec
id: your-world--electronics
made = [0, 12]
heat = [0, 0, 2]
```

<details class="dl-answer"><summary>answer</summary>

The power reaching the circuit is $12I - 2I^2$. The constant
term is zero, so the list begins with a zero.

```python
made = made + [0]      # 12I becomes [0, 12, 0], the same length as heat
left = []
for i in range(3):
    left.append(made[i] - heat[i])
print(left)
```

- At 1 A, 2 W of the 12 W become heat, leaving 10 W.
- At 5 A, 50 W of the 60 W become heat, again leaving 10 W.

The difference is 48 W, or **48 more joules of heat every second**.
All the extra power goes into heating the supply.

</details>

</div>

## Applications

**16.** A rectangle measures $(x + 3)$ metres by $(x + 5)$
metres, with $x \ge 0$. Find the area and perimeter. Would
doubling $x$ double the perimeter?

<details class="dl-answer"><summary>answer</summary>

Multiplying the lengths gives $x^2 + 8x + 15$ square metres.
Adding all four sides gives $4x + 16$ metres.

Doubling $x$ gives a perimeter of $8x + 16$ metres. Twice the
original perimeter would be $8x + 32$ metres. The extra 3 m
and 5 m in the side lengths stay fixed when we change $x$.

</details>

**17.** A square lawn has sides of length $x$ metres. A path
2 m wide runs around the outside, with square corners. What
area does the path cover? How much does the path area grow
for each extra metre of side length?

<details class="dl-answer"><summary>answer</summary>

The path adds 2 m at both ends of each side. Subtracting the
lawn from the larger square gives $(x + 4)^2 - x^2 = 8x + 16$
square metres.

We can also count four strips of area $2x$ and four corners
of area 4. The corners stay the same size, so each extra
metre of side length adds 8 square metres of path.

</details>

**18.** Expand $(x + y)^2$, $(x - y)^2$ and $(x + y)(x - y)$. What is
each one useful for if you want to calculate $43^2$, $37^2$
and $37 \times 43$ in your head?

<details class="dl-answer"><summary>answer</summary>

They are $x^2 + 2xy + y^2$, $x^2 - 2xy + y^2$ and $x^2 - y^2$.

Using 40 and 3 gives us three mental calculations.

- $43^2 = 1600 + 240 + 9 = 1849$.
- $37^2 = 1600 - 240 + 9 = 1369$.
- $37 \times 43 = (40 - 3)(40 + 3) = 1600 - 9 = 1591$.

Only the third product loses the middle terms.

</details>

## From earlier

**19.** Expand $(x + 1)^2$, $(x + 1)^3$ and $(x + 1)^4$. What do you notice
about the coefficients?

<details class="dl-answer"><summary>answer</summary>

They are $x^2 + 2x + 1$, then $x^3 + 3x^2 + 3x + 1$, then $x^4 + 4x^3 + 6x^2 + 4x + 1$.

The lists `[1, 2, 1]`, `[1, 3, 3, 1]` and `[1, 4, 6, 4, 1]`
are rows of Pascal’s triangle. Multiplying by $x + 1$ gives
one copy of the coefficients shifted up a place and one
unchanged. Where the copies overlap, neighbouring entries add.
For example, the middle 6 comes from $3 + 3$.

Can you build the next row and compare with problem 14?
There’s another way to get the 6. In four copies of $(x + 1)$,
we need to choose two brackets to supply $x$ and take 1 from
the other two. There are six ways to choose the pair. For
more on counting choices, see
[Counting: factorials, permutations and combinations](tutorial:counting-carefully).

</details>

**20.** Suppose €1,000 grows by 5% each year, with each
year’s interest added to the balance. After three years, how
much of the increase is interest earned on earlier interest?

Let $r$ be the annual rate as a decimal. Expand $1000(1+r)^3$
as a polynomial in $r$ before substituting $0.05$. Keep the
full amount until the end and round half a cent upwards.

<details class="dl-answer"><summary>answer</summary>

The growth factor is $1 + r$. After $n$ whole years the
amount is $1000(1+r)^n$. With the number of years fixed at
three, the row from problem 19 gives

$$1000 + 3000r + 3000r^2 + 1000r^3.$$

At 5%, the four amounts in euros are $1000 + 150 + 7.50 + 0.125$.
The €150 is three years of interest on the original €1,000.
The last two terms give €7.625 in interest on interest.

Rounding half a cent upwards gives **€7.63** in extra interest
and **€1,157.63** in total. If you try `round(1157.625, 2)`
in Python, you’ll see `1157.62`. The value is exactly halfway,
and Python chooses the even final digit in a tie.

</details>

