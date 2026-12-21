# Exercise 1 — Voucher pairs

`junior · budget: 15 min (+10 min Part B) · edit: solution.py`

A shop runs a promotion: a customer gets a voucher if **two different orders** in their
history add up to exactly the voucher value. Order amounts are whole numbers, not sorted,
and can repeat.

## Part A — `pair_with_total(amounts, target) -> tuple[int, int] | None`

Return positions `(i, j)` with `i < j` and `amounts[i] + amounts[j] == target`, or `None`.
If several pairs work, return any one.

| `amounts` | `target` | Result |
|---|---|---|
| `[5, 8, 1, 6, 3, 9]` | `9` | `(1, 2)` for 8 + 1; `(3, 4)` for 6 + 3 is also correct |
| `[3, 3]` | `6` | `(0, 1)` |
| `[3]` | `6` | `None` (one order can't pair with itself) |
| `[]` | `0` | `None` |

## Part B — `count_pairs_with_gap(values, k) -> int`

Fraud analysts look for pairs of orders whose amounts differ by exactly `k`. Count the
index pairs `i < j` with `abs(values[i] - values[j]) == k`. `k ≥ 0`.

| `values` | `k` | Result | Why |
|---|---|---|---|
| `[1, 5, 3, 4, 2]` | `2` | `3` | 1 & 3, 5 & 3, 4 & 2 |
| `[7, 7, 7]` | `0` | `3` | every pair of positions |
| `[1, 2]` | `5` | `0` | |

**Constraints.** Up to 2·10⁵ amounts, values up to 10⁹ in absolute value. Target O(n).

## Before you code, write down

The brute force and its Big-O. Then your approach in 2–3 sentences, and its time and
space complexity.

## Run the tests

```bash
pytest algorithms/foundations/ex01_voucher_pairs
pytest algorithms/foundations/ex01_voucher_pairs -k pair_with_total   # Part A only
```

---

<details><summary>Hint 1</summary>

The brute force checks every pair: O(n²). For each amount `x`, which single value would
complete a pair? Is there a structure that answers "have I seen value v?" in O(1)?
</details>

<details><summary>Hint 2</summary>

Part A: walk once, keeping a dict `value -> index` of everything to the **left**. Look
up the partner before inserting the current amount, so an order can't pair with itself.
</details>

<details><summary>Hint 3</summary>

Part B: count each value once with `collections.Counter`. For `k > 0`, every copy of `x`
pairs with every copy of `x + k`. For `k == 0`, a value with `c` copies gives
`c·(c−1)/2` pairs.
</details>

Reference solution and discussion: `algorithms/foundations/reference/ex01_voucher_pairs.py`.
