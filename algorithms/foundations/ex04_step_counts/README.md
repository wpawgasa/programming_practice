# Exercise 4 — Step-count questions

`junior → senior · budget: 20 min (+15 min stretch) · edit: solution.py`

A fitness app stores one number per day and answers questions about **ranges of days**.
Many questions, long histories: recomputing each answer from scratch is too slow.

## Part A — `range_totals(steps, queries) -> list[int]`

`queries` is a list of `(l, r)` pairs, inclusive, `0 ≤ l ≤ r < len(steps)`. Return the
total for each query, in **O(n + q)** overall.

`range_totals([4, 0, 3, 7, 1], [(0, 2), (1, 4), (3, 3)])` → `[7, 11, 7]`

## Part B — `longest_balanced(events) -> int`

A server log is a list of `"up"` / `"down"` events. Return the length of the longest
contiguous stretch with **as many ups as downs**.

`longest_balanced(["up", "up", "down", "up", "down", "down", "down"])` → `6`

## Part C (stretch) — `count_divisible(amounts, m) -> int`

Count the non-empty contiguous stretches whose sum is divisible by `m` (`m ≥ 1`).
Amounts can be negative.

`count_divisible([4, 5, 0, -2, -3, 1], 5)` → `7`

**Constraints.** Up to 2·10⁵ days and queries. Target O(n) (plus O(q) for A).

## Before you code, write down

How do you get the sum of `a[l..r]` from two running totals? And for B and C: what does
"this stretch is balanced / divisible" say about two prefix values?

## Run the tests

```bash
pytest algorithms/foundations/ex04_step_counts
pytest algorithms/foundations/ex04_step_counts -k "not stretch"
```

---

<details><summary>Hint 1</summary>

Build `P` with `P[0] = 0` and `P[i + 1] = P[i] + a[i]`. Then `sum(a[l..r]) = P[r + 1] - P[l]`.
</details>

<details><summary>Hint 2</summary>

B: score "up" as +1 and "down" as −1. A balanced stretch sums to 0, so two prefix values
are equal. For the *longest*, remember the **first** index where each prefix value appeared.
</details>

<details><summary>Hint 3</summary>

C: a stretch is divisible by m exactly when its two bounding prefixes have the same
remainder mod m. Count remainders as you go (start with remainder 0 seen once), and add
the count of the current remainder before incrementing it. In Python `%` is never
negative for positive m, so negative amounts need no special care.
</details>

Reference solution and discussion: `algorithms/foundations/reference/ex04_step_counts.py`.
