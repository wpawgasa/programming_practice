# Exercise 17 — Rising trends

`senior · budget: 30 min (+20 min stretch) · edit: solution.py`

Subsequences that keep going up. Know when the O(n log n) trick applies — and when it
doesn't.

## Part A — `max_nesting(boxes) -> int`

Boxes are `(width, height)`. A box fits inside another only if **both** dimensions are
strictly smaller. Return the largest number of boxes you can nest one inside another.
O(n log n).

`max_nesting([(5, 4), (6, 4), (6, 7), (2, 3)])` → `3` (`(2,3) ⊂ (5,4) ⊂ (6,7)`)

## Part B — `best_rising_sum(values) -> int`

Return the largest **sum** of a strictly increasing subsequence (values are positive;
n ≤ 2 000).

`best_rising_sum([1, 101, 2, 3, 100, 4, 5])` → `106` (1, 2, 3, 100)

## Part C (stretch) — `longest_rise(values) -> list[int]`

Return **one** longest strictly increasing subsequence (the values, in order) in
O(n log n). Any longest one is accepted.

`longest_rise([3, 10, 2, 1, 20, 4, 6, 7, 5])` → e.g. `[3, 4, 6, 7]`

**Constraints.** A, C: up to 10⁵ items.

## Before you code, write down

For B: the state ("ends exactly at i") and transition. For A and C: what does `tails[k]`
mean, and why is `tails` always sorted?

## Run the tests

```bash
pytest algorithms/dynamic_programming/ex17_rising_trends
```

---

<details><summary>Hint 1</summary>

A: sort by width; then a nesting chain is an increasing subsequence of heights. What goes
wrong with equal widths?
</details>

<details><summary>Hint 2</summary>

A: sort equal widths by **decreasing** height, so two boxes of the same width can never
both be picked. Then LIS on heights with `tails` + `bisect_left`.
B: the `tails` trick doesn't handle sums — use the O(n²) DP
`best[i] = values[i] + max(best[j] for j < i if values[j] < values[i])`.
</details>

<details><summary>Hint 3</summary>

C: `tails` itself is not a subsequence. Also store `tail_idx[k]` (the index holding each
tail) and, for every element, `prev[i] = tail_idx[k-1]` at the moment it's placed. Walk
`prev` back from the last tail.
</details>

Reference solution and discussion: `algorithms/dynamic_programming/reference/ex17_rising_trends.py`.
