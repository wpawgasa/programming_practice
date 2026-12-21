# Exercise 5 — Smallest setting that works

`junior → senior · budget: 25 min (+20 min stretch) · edit: solution.py`

Each part asks for the smallest (or largest) **value** that satisfies a yes/no test.
There's no sorted array in sight — look for the monotone question.

## Part A — `isqrt(n) -> int`

Return the largest integer `r` with `r * r <= n`, for `0 ≤ n ≤ 10¹⁸`. No floating point,
no `math.isqrt`.

| `n` | Result |
|---|---|
| `26` | `5` |
| `25` | `5` |
| `0` | `0` |

## Part B — `min_speed(jobs, hours) -> int`

A printer at speed `s` pages per hour finishes a job of `p` pages in ⌈p / s⌉ hours and
works on one job at a time. Return the **minimum integer speed** that prints every job
within `hours` hours. `hours ≥ len(jobs) ≥ 1`.

`min_speed([30, 11, 23, 4, 20], 6)` → `23` and `min_speed([30, 11, 23, 4, 20], 5)` → `30`.

## Part C (stretch) — `widest_spacing(positions, k) -> int`

Wi-Fi routers may be mounted only at the given distinct positions along a corridor
(unsorted). Place `k ≥ 2` routers (at most one per position, `k ≤ len(positions)`) so
that the **smallest distance between any two routers is as large as possible**. Return
that distance.

`widest_spacing([1, 2, 8, 4, 9], 3)` → `3` (routers at 1, 4, 8 or 1, 4, 9).

**Constraints.** A: n up to 10¹⁸. B: up to 10⁵ jobs, pages up to 10⁹. C: up to 10⁵
positions, values up to 10⁹. Target O(log n) for A, O(n log M) for B and C.

## Before you code, write down

For each part: the yes/no question, why it is monotone, and the lowest and highest values
worth searching.

## Run the tests

```bash
pytest algorithms/foundations/ex05_smallest_setting
pytest algorithms/foundations/ex05_smallest_setting -k "not stretch"
```

---

<details><summary>Hint 1</summary>

A: "is `r * r > n`?" is false, false, …, true, true as r grows. B: "does speed s finish
in time?" never turns false again once true. C: "can k routers be placed at least d apart?"
never turns true again once false.
</details>

<details><summary>Hint 2</summary>

Use one template: `lo, hi` bracket the answer, `while lo < hi`, `mid = (lo + hi) // 2`,
then `hi = mid` or `lo = mid + 1`. For a **largest** value that works (C), either round
mid up (`(lo + hi + 1) // 2` with `lo = mid` / `hi = mid - 1`) or search for the first
value that *fails* and subtract one.
</details>

<details><summary>Hint 3</summary>

C's test is greedy: sort positions, put the first router at the first position, and put
each next router at the first position at least `d` past the previous one. Count routers.
Search d in `[1, (max - min) // (k - 1)]`.
</details>

Reference solution and discussion: `algorithms/foundations/reference/ex05_smallest_setting.py`.
