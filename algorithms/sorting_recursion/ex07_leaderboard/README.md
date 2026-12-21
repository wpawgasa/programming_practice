# Exercise 7 — Leaderboard by hand

`junior · budget: 20 min (+10 min stretch) · edit: solution.py`

A tiny embedded scoreboard has no sort function. You'll write the sorting yourself, and
measure how out of order a board is.

## Part A — `count_swaps(scores) -> int`

The board can only swap two **neighbouring** entries. Return the minimum number of such
swaps needed to sort `scores` ascending. (n ≤ 3 000, so O(n²) is fine.)

| `scores` | Result |
|---|---|
| `[3, 1, 2]` | `2` |
| `[1, 2, 3]` | `0` |
| `[2, 2, 1]` | `2` |

## Part B — `by_score(records) -> list[tuple[str, int]]`

`records` is a list of `(name, score)`. Return a new list ordered by score, **highest
first**, keeping records with equal scores in their original order (a **stable** sort).
Use insertion sort; don't modify the input.

`by_score([("ana", 3), ("bo", 5), ("cy", 3), ("di", 5)])` →
`[("bo", 5), ("di", 5), ("ana", 3), ("cy", 3)]`

## Part C (stretch) — `sort_nearly_sorted(values, k) -> list[int]`

Every value is at most `k` positions away from where it belongs in sorted order. Return
the sorted list in **O(n·k)** time, without `sorted`/`list.sort`. The tests use n = 10⁵
and k ≤ 4.

## Before you code, write down

What does each shift in insertion sort fix? How many shifts does a nearly sorted input
need?

## Run the tests

```bash
pytest algorithms/sorting_recursion/ex07_leaderboard
```

---

<details><summary>Hint 1</summary>

A: a neighbouring swap of an out-of-order pair fixes exactly one **inversion** (a pair
i < j with a[i] > a[j]) and changes no other pair's order.
</details>

<details><summary>Hint 2</summary>

A: so the answer is the number of inversions. Insertion sort's shift count is exactly that.
B: shift a record right only while its left neighbour has a **strictly lower** score.
</details>

<details><summary>Hint 3</summary>

C: plain insertion sort. Each element shifts at most k places, so the total is O(n·k).
</details>

Reference solution and discussion: `algorithms/sorting_recursion/reference/ex07_leaderboard.py`.
