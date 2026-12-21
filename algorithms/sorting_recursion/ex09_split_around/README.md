# Exercise 9 — Split around a value

`junior → senior · budget: 25 min (+15 min stretch) · edit: solution.py`

Partitioning — putting everything smaller on one side and bigger on the other, in one
pass — is the engine of quicksort and quickselect.

## Part A — `sort_lights(lights) -> list[str]`

A list contains only `"red"`, `"amber"` and `"green"`. Rearrange it **in place**, in one
pass with O(1) extra memory, so all reds come first, then ambers, then greens. Return the
same list object.

## Part B — `kth_largest(values, k) -> int`

Return the k-th largest value (k = 1 is the maximum) in **expected O(n)** time, without
sorting. Duplicates count separately: `kth_largest([7, 2, 9, 4, 9, 1], 2)` → `9`, with
`k = 3` → `7`. Don't modify the input.

## Part C (stretch) — `closest_stores(stores, k) -> list[tuple[int, int]]`

`stores` are `(x, y)` points. Return the `k` stores closest to the origin (squared
Euclidean distance), in **any order**, in expected O(n). Ties at the boundary may be
broken any way.

**Constraints.** Up to 10⁶ values in B, 10⁵ stores in C.

## Before you code, write down

What are the regions of the array during a three-way partition, and which pointer moves
in each case?

## Run the tests

```bash
pytest algorithms/sorting_recursion/ex09_split_around
```

---

<details><summary>Hint 1</summary>

A: keep `lt`, `i`, `gt`: `a[:lt]` red, `a[lt:i]` amber, `a[i:gt+1]` unscanned,
`a[gt+1:]` green. When you swap a green to `gt`, don't advance `i`.
</details>

<details><summary>Hint 2</summary>

B: partition around a **random** pivot. You then know which band the k-th largest falls
in; continue in that band only. The k-th largest is the `(n − k)`-th smallest (0-based).
</details>

<details><summary>Hint 3</summary>

C: quickselect on distances: find the k-th smallest distance, then take every store
strictly closer plus enough stores at exactly that distance.
</details>

Reference solution and discussion: `algorithms/sorting_recursion/reference/ex09_split_around.py`.
