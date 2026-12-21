# Exercise 12 — Best choice now

`junior → senior · budget: 25 min (+15 min stretch) · edit: solution.py`

Each part has a simple rule that makes the locally best choice and never looks back. Your
job is to find the rule **and** convince yourself it's optimal (an exchange argument).

## Part A — `min_inspections(windows) -> int`

Each pipe section must be inspected at some moment inside its window `[start, end]`
(inclusive). One inspection at time `t` covers every section whose window contains `t`.
Return the minimum number of inspections.

`min_inspections([(1, 6), (2, 8), (7, 12), (10, 16)])` → `2` (e.g. at 6 and 12)

## Part B — `feed_team(needs, snacks) -> int`

Person `i` is happy with any snack of size ≥ `needs[i]`. Each person gets at most one
snack, each snack goes to at most one person. Return the maximum number of happy people.

`feed_team([1, 2, 3], [1, 1])` → `1`; `feed_team([1, 2], [1, 2, 3])` → `2`.

## Part C (stretch) — `fewest_hops(reach) -> int`

You start on stone 0. From stone `i` you may jump to any stone up to `reach[i]` ahead.
Return the fewest jumps to reach the last stone, or `-1` if impossible. O(n).

`fewest_hops([2, 3, 1, 1, 4])` → `2` (0 → 1 → 4); `fewest_hops([3, 2, 1, 0, 4])` → `-1`.

## Before you code, write down

The greedy rule for each part, and a one-paragraph exchange argument for it. Then try to
break it with a three-item counterexample.

## Run the tests

```bash
pytest algorithms/sorting_recursion/ex12_best_choice
```

---

<details><summary>Hint 1</summary>

A: look at the window that **ends first**. Some inspection must fall inside it — where is
the best place for it?
</details>

<details><summary>Hint 2</summary>

A: at its end, as late as allowed. Sort by end; inspect at the end of each window not yet
covered. B: sort both lists; give each snack (small to large) to the least demanding
unfed person if it satisfies them.
</details>

<details><summary>Hint 3</summary>

C: think in BFS layers without a queue. Track the end of the current jump's range and
the farthest stone reachable with one more jump. When `i` passes the current range's end,
you must jump: count it and extend the range to the farthest.
</details>

Reference solution and discussion: `algorithms/sorting_recursion/reference/ex12_best_choice.py`.
