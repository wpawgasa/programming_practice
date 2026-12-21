# Exercise 3 — Sales streaks

`junior → senior · budget: 25 min (+20 min stretch) · edit: solution.py`

The analytics team keeps asking questions about **consecutive** days. Every question here
is about a contiguous stretch.

## Part A — `shortest_quota(sales, quota) -> int`

Daily sales are **non-negative**. Return the length of the shortest run of consecutive
days whose total is at least `quota` (`quota ≥ 1`), or `0` if none reaches it.

| `sales` | `quota` | Result |
|---|---|---|
| `[2, 3, 1, 2, 4, 3]` | `7` | `2` — `[4, 3]` |
| `[1, 1, 1]` | `5` | `0` |

## Part B — `longest_with_k_bad(days, k) -> int`

Days are marked `1` (target met) or `0` (missed). Return the length of the longest run
that contains **at most `k`** missed days.

| `days` | `k` | Result |
|---|---|---|
| `[1, 1, 0, 0, 1, 1, 1, 0, 1]` | `1` | `5` — positions 4–8 |
| `[0, 0]` | `0` | `0` |

## Part C (stretch) — `smallest_cover(text, required) -> str`

Return the shortest substring of `text` that contains every character of `required`,
**counting repeats** (`"aab"` needs two a's and one b). If several are shortest, return
the leftmost. Return `""` if none exists or `required` is empty.

| `text` | `required` | Result |
|---|---|---|
| `"ADOBECODEBANC"` | `"ABC"` | `"BANC"` |
| `"aa"` | `"aa"` | `"aa"` |
| `"a"` | `"aa"` | `""` |

**Constraints.** Up to 10⁵ days / characters. Target O(n) for every part.

## Before you code, write down

What makes a window valid? If a window is invalid, is every **larger** window containing
it invalid too? (That property is what makes a sliding window correct.)

## Run the tests

```bash
pytest algorithms/foundations/ex03_sales_streaks
pytest algorithms/foundations/ex03_sales_streaks -k "not stretch"
```

---

<details><summary>Hint 1</summary>

Grow the right end one step at a time and keep a running summary of the window (a sum,
a count of zeros, counts of needed characters). Only ever move the left end forward.
</details>

<details><summary>Hint 2</summary>

"Shortest valid" (A, C): after adding `right`, shrink from the left **while the window is
still valid**, recording the length each time. "Longest valid" (B): shrink **while the
window is invalid**, then record.
</details>

<details><summary>Hint 3</summary>

C: keep `need = Counter(required)` and `missing = len(required)`. Adding a character with
`need[ch] > 0` lowers `missing`; always `need[ch] -= 1`. The window is valid when
`missing == 0`. Removing `text[left]` does `need[ch] += 1`, and if that makes it positive,
`missing += 1`.
</details>

Reference solution and discussion: `algorithms/foundations/reference/ex03_sales_streaks.py`.
