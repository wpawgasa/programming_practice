# Exercise 20 — Regions and loops

`junior → senior · budget: 30 min (+20 min stretch) · edit: solution.py`

What belongs together, and is there a loop?

## Part A — `largest_island(grid) -> int`

A satellite image is a list of equal-length strings of `#` (land) and `.` (water). Land
cells touching up, down, left or right form one island. Return the size (cell count) of
the largest island, or 0.

`largest_island(["##..#", "#...#", "..#.."])` → `3`

## Part B — `has_redundant_cable(n, cables) -> bool`

Machines `0 … n−1` are joined by undirected cables `(u, v)`. Return `True` if the network
contains a cycle — some cable could be removed without disconnecting anything. Two cables
between the same pair count as a cycle.

## Part C (stretch) — `find_deadlock(waits) -> list[str] | None`

`waits` maps a process name to the processes it is waiting for (a directed graph).
Return one deadlock — a cycle — as a list of processes `[p0, p1, …, pk]` where each waits
for the next and `pk` waits for `p0`; or `None` if there's no cycle. Processes may appear
only as values.

```python
find_deadlock({"A": ["B"], "B": ["C"], "C": ["A"], "D": ["A"]})  # ['A', 'B', 'C'] (any rotation)
find_deadlock({"A": ["B", "C"], "B": ["D"], "C": ["D"]})  # None (a diamond, not a loop)
```

**Constraints.** A: up to 1 000 × 1 000. B, C: up to 10⁵ vertices and edges; a single
path can be 10⁵ long.

## Before you code, write down

For B and C: what exactly counts as evidence of a cycle in an undirected graph, and in a
directed one? Why isn't "I reached a visited vertex" enough for C?

## Run the tests

```bash
pytest algorithms/graphs/ex20_regions_loops
```

---

<details><summary>Hint 1</summary>

A: flood fill from every unvisited land cell, counting cells. Use an explicit stack — a
1 000 × 1 000 island would blow the recursion limit.
</details>

<details><summary>Hint 2</summary>

B: during DFS, reaching an already-seen vertex by a cable **other than the one you arrived
by** means a second route: a cycle. Track the cable id, not the parent vertex, so
parallel cables count. (Union-find works too.)
</details>

<details><summary>Hint 3</summary>

C: three colours. White = unvisited, grey = on the current DFS path, black = finished. An
edge to a **grey** vertex closes a cycle; the cycle is the part of the current path from
that vertex to the top. Keep the path in a list alongside the stack.
</details>

Reference solution and discussion: `algorithms/graphs/reference/ex20_regions_loops.py`.
