# Exercise 21 — Build plans

`junior → senior · budget: 30 min (+15 min stretch) · edit: solution.py`

Tasks with prerequisites: in what order, how fast, and is it even possible?

## Part A — `build_order(n, deps) -> list[int] | None`

Modules are `0 … n−1`. Each `(u, v)` in `deps` means `u` must be built before `v`. Return
any order that respects every dependency, or `None` if the dependencies are circular.

`build_order(4, [(0, 1), (0, 2), (1, 3), (2, 3)])` → e.g. `[0, 1, 2, 3]`

## Part B — `min_semesters(n, prereqs) -> int`

Each semester you may take any number of courses whose prerequisites are **all done in
earlier semesters**. Return the minimum number of semesters to finish all `n` courses
(`n ≥ 1`), or `-1` if impossible.

`min_semesters(4, [(0, 1), (0, 2), (1, 3), (2, 3)])` → `3`

## Part C (stretch) — `project_length(durations, deps) -> int | None`

Task `v` takes `durations[v]` days; any number of tasks can run in parallel once their
prerequisites are finished. Return the earliest day the whole project can finish (the
**critical path** length), or `None` if the dependencies are circular.

`project_length([3, 2, 4, 1], [(0, 2), (1, 2), (2, 3)])` → `8`

**Constraints.** Up to 10⁵ tasks and 2·10⁵ dependencies.

## Before you code, write down

Which vertices can go first? What happens to the others when one is done? How does a
cycle show up?

## Run the tests

```bash
pytest algorithms/graphs/ex21_build_plans
```

---

<details><summary>Hint 1</summary>

Count each vertex's unfinished prerequisites (its in-degree). Vertices with count 0 are
ready.
</details>

<details><summary>Hint 2</summary>

A (Kahn's algorithm): repeatedly output a ready vertex and decrement its successors'
counts; any that hit 0 become ready. If fewer than n vertices come out, there's a cycle.
B: process ready vertices **one whole batch per semester**.
</details>

<details><summary>Hint 3</summary>

C: DP in topological order: `finish[v] = durations[v] + max(finish[u] for each
prerequisite u)` (0 if none). The answer is the largest finish time.
</details>

Reference solution and discussion: `algorithms/graphs/reference/ex21_build_plans.py`.
