# Exercise 2 — Sorted sensor readings

`junior → senior · budget: 20 min (+20 min stretch) · edit: solution.py`

Every input in this exercise is **already sorted ascending**. That is the clue.

## Part A — `sorted_squares(readings) -> list[int]`

A sensor reports signed deviations, sorted ascending. Return their squares, sorted
ascending, in **O(n) without calling a sort**.

| `readings` | Result |
|---|---|
| `[-7, -3, 0, 2, 5]` | `[0, 4, 9, 25, 49]` |
| `[-2, -1]` | `[1, 4]` |
| `[]` | `[]` |

## Part B — `count_pairs_within(prices, budget) -> int`

Gift prices are sorted ascending. Count pairs of **different** gifts (`i < j`) whose
total is **at most** `budget`. O(n) — the answer itself can be O(n²), so you must count
pairs without listing them.

| `prices` | `budget` | Result |
|---|---|---|
| `[1, 2, 3, 5, 8]` | `6` | `4` — (1,2), (1,3), (1,5), (2,3) |
| `[5, 5]` | `9` | `0` |

## Part C (stretch) — `zero_sum_triples(values) -> list[tuple[int, int, int]]`

Values are sorted ascending and may repeat. Return every **distinct** triple of values
`(a, b, c)`, taken from three different positions, with `a + b + c == 0`. Each triple is
in non-decreasing order, and the list is sorted. Target O(n²).

| `values` | Result |
|---|---|
| `[-4, -1, -1, 0, 1, 2]` | `[(-1, -1, 2), (-1, 0, 1)]` |
| `[0, 0, 0, 0]` | `[(0, 0, 0)]` |

**Constraints.** Up to 2·10⁵ values for A and B, 3 000 for C.

## Before you code, write down

For each part: where do the two pointers start, and what single comparison decides which
one moves? Why can't moving it skip an answer?

## Run the tests

```bash
pytest algorithms/foundations/ex02_sorted_readings
pytest algorithms/foundations/ex02_sorted_readings -k "not stretch"
```

---

<details><summary>Hint 1</summary>

A: where in the input is the **largest** square? B: if `prices[lo] + prices[hi]` fits
the budget, what do you know about `prices[lo]` paired with everything between them?
</details>

<details><summary>Hint 2</summary>

A: fill the output from the back, taking the larger of `|a[lo]|` and `|a[hi]|`.
B: if it fits, that's `hi - lo` pairs in one step; then `lo += 1`. Otherwise `hi -= 1`.
</details>

<details><summary>Hint 3</summary>

C: fix the first element `a[i]` and run opposite-end pointers on `a[i+1:]` looking for
`-a[i]`. Skip `a[i]` if it equals `a[i-1]`, and after a match move both pointers past
equal values, so no triple is produced twice.
</details>

Reference solution and discussion: `algorithms/foundations/reference/ex02_sorted_readings.py`.
