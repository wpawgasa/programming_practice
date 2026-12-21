# Exercise 15 — Fixed budget

`junior → senior · budget: 25 min (+20 min stretch) · edit: solution.py`

Choose a subset of items under a budget. One template, three questions.

## Part A — `even_split(amounts) -> bool`

Can a list of positive amounts be split into two groups with equal totals?

`even_split([1, 5, 11, 5])` → `True` (`{1, 5, 5}` and `{11}`); `even_split([1, 2, 3, 5])` → `False`.

## Part B — `count_baskets(prices, budget) -> int`

Count the subsets of items (each item at most once; equal prices are different items)
whose prices total **exactly** `budget`.

`count_baskets([2, 3, 5, 6, 8, 10], 10)` → `3` (`{2, 8}`, `{10}`, `{2, 3, 5}`)

## Part C (stretch) — `best_pack(items, capacity) -> tuple[int, list[int]]`

`items` are `(weight, value)` pairs; each can be packed at most once. Return
`(best total value, sorted indices of the items packed)`. If several packings reach the
best value, return any one of them.

`best_pack([(1, 1), (3, 4), (4, 5), (5, 7)], 7)` → `(9, [1, 2])`

**Constraints.** Up to 200 items; totals and capacity up to 10⁴. Target O(n · W).

## Before you code, write down

The five parts — the state needs **two** numbers. Then: for a one-row table, which way
must the capacity loop run, and why?

## Run the tests

```bash
pytest algorithms/dynamic_programming/ex15_fixed_budget
```

---

<details><summary>Hint 1</summary>

A: if the total is odd, no. Otherwise: is there a subset summing to exactly total / 2?
</details>

<details><summary>Hint 2</summary>

A: `ok[c] = ok[c] or ok[c - w]`, `ok[0] = True`. B: `ways[c] += ways[c - w]`,
`ways[0] = 1`. In both, loop `c` from high to low so each item is used at most once.
</details>

<details><summary>Hint 3</summary>

C: keep the full 2-D table `best[i][c]` (first i items, capacity c). Walk back from
`best[n][W]`: if `best[i][c] != best[i-1][c]`, item i−1 was packed; subtract its weight.
</details>

Reference solution and discussion: `algorithms/dynamic_programming/reference/ex15_fixed_budget.py`.
