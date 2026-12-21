# Exercise 8 — Rankings and calendars

`junior → senior · budget: 30 min (+20 min stretch) · edit: solution.py`

Two jobs that look unrelated and share one move: **merging two sorted sequences**.

## Part A — `sort_and_count(ranking) -> tuple[list[int], int]`

A user ranked items; the system ranked them too. With the system's order relabelled as
0, 1, 2, …, the user's ranking becomes a list. Disagreement = number of **inversions**
(pairs i < j with a[i] > a[j]). Return `(sorted copy, inversion count)` in
**O(n log n)**, for n up to 10⁵.

`sort_and_count([3, 1, 2])` → `([1, 2, 3], 2)`

## Part B — `common_free(a, b) -> list[tuple[int, int]]`

Two people's free slots are sorted, non-overlapping lists of half-open `(start, end)`
intervals. Return the sorted list of times when **both** are free, dropping empty
overlaps. O(n + m).

`common_free([(1, 5), (8, 12)], [(2, 3), (4, 10)])` → `[(2, 3), (4, 5), (8, 10)]`

## Part C (stretch) — `count_big_drops(values) -> int`

Count pairs `i < j` with `values[i] > 2 * values[j]`. O(n log n). Values can be negative.

`count_big_drops([1, 3, 2, 3, 1])` → `2` (3 > 2·1 twice)

## Before you code, write down

For A: every inversion is inside the left half, inside the right half, or a "cross" pair.
How do you count the cross pairs while merging?

## Run the tests

```bash
pytest algorithms/sorting_recursion/ex08_rankings_calendars
```

---

<details><summary>Hint 1</summary>

A: merge sort. When the merge takes `right[j]` because it's smaller than `left[i]`, it is
also smaller than every element still waiting in the left half.
</details>

<details><summary>Hint 2</summary>

B: one pointer per list. The overlap is `(max(starts), min(ends))` if non-empty. Then
advance whichever slot **ends first**.
</details>

<details><summary>Hint 3</summary>

C: same recursion as A, but count cross pairs in a **separate** two-pointer pass over the
two sorted halves *before* merging (the condition `> 2·x` doesn't line up with the merge
order). Then merge normally.
</details>

Reference solution and discussion: `algorithms/sorting_recursion/reference/ex08_rankings_calendars.py`.
