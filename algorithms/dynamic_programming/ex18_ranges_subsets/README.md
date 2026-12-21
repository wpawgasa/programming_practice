# Exercise 18 — Ranges and subsets

`senior · budget: 35 min (+20 min stretch) · edit: solution.py`

Two state shapes beyond the line: an **interval** `[i, j]`, and a **set** stored as a
bitmask.

## Part A — `longest_pal_subseq(text) -> int`

Return the length of the longest subsequence of `text` that reads the same backwards.

`longest_pal_subseq("character")` → `5` (`"carac"`); `longest_pal_subseq("")` → `0`.

## Part B — `assign(cost) -> int`

`n ≤ 15` people and `n` tasks; `cost[p][t]` is what person `p` charges for task `t`. Each
person does exactly one task and each task is done once. Return the minimum total cost.

`assign([[9, 2, 7], [6, 4, 3], [5, 8, 1]])` → `9` (person 0 → task 1, 1 → 0, 2 → 2)

## Part C (stretch) — `min_cut_cost(length, cuts) -> int`

A rod of `length` must be cut at every position in `cuts` (distinct, strictly between 0
and `length`). Cutting a piece costs the piece's current length. Choose the order of cuts
to minimise the total cost.

`min_cut_cost(7, [1, 3, 4, 5])` → `16`

**Constraints.** A: up to 1 000 characters. B: n ≤ 15. C: up to 100 cuts.

## Before you code, write down

A and C: what does `dp[i][j]` mean, and why must the table be filled by **interval
length**? B: what does the mask encode, and why don't you need to store whose turn it is?

## Run the tests

```bash
pytest algorithms/dynamic_programming/ex18_ranges_subsets
```

---

<details><summary>Hint 1</summary>

A: look at the two **end** characters of `text[i..j]`. C: the **first** cut made inside a
piece splits it into two independent pieces.
</details>

<details><summary>Hint 2</summary>

A: equal ends → `L[i+1][j-1] + 2`; otherwise `max(L[i+1][j], L[i][j-1])`.
B: `dp[mask]` = cheapest way to assign the tasks in `mask` to the first
`popcount(mask)` people. The next person is `popcount(mask)`.
</details>

<details><summary>Hint 3</summary>

C: add the endpoints: `points = [0] + sorted(cuts) + [length]`. `dp[i][j]` = cheapest way
to make every cut strictly between `points[i]` and `points[j]`:
`min over k in (i, j) of dp[i][k] + dp[k][j]`, plus `points[j] − points[i]`, and `0` when
`j = i + 1`.
</details>

Reference solution and discussion: `algorithms/dynamic_programming/reference/ex18_ranges_subsets.py`.
