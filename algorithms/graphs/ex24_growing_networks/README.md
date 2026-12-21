# Exercise 24 — Growing networks

`junior → senior · budget: 30 min (+15 min stretch) · edit: solution.py`

Connections arrive one at a time; questions about groups must be answered after each.

## Part A — `groups_over_time(n, friendships) -> list[int]`

`n` people, nobody connected at first. Friendships `(a, b)` arrive in order; friends of
friends are in the same group. Return the number of groups **after each** friendship.

`groups_over_time(5, [(0, 1), (1, 2), (3, 4), (0, 2)])` → `[4, 3, 2, 2]`

## Part B — `first_redundant(n, cables) -> tuple[int, int] | None`

Cables are added in order between machines `0 … n−1`. Return the **first** cable that
joins two machines that were already connected (directly or through others), or `None`.

`first_redundant(4, [(0, 1), (1, 2), (2, 0), (2, 3)])` → `(2, 0)`

## Part C (stretch) — `cheapest_network(n, cables) -> int | None`

`cables` are possible connections `(u, v, cost)`. Return the minimum total cost of a set of
cables that connects all `n` sites, or `None` if impossible.

`cheapest_network(4, [(0, 1, 4), (0, 2, 2), (2, 1, 1), (1, 3, 5), (2, 3, 8)])` → `8`

**Constraints.** Up to 10⁵ people / machines / sites and 2·10⁵ connections. A must not
re-scan the whole network after each friendship.

## Before you code, write down

What two operations do all three parts need, and how fast must they be?

## Run the tests

```bash
pytest algorithms/graphs/ex24_growing_networks
```

---

<details><summary>Hint 1</summary>

All three need "are a and b already in the same group?" and "merge their groups".
Running BFS/DFS after every connection is O(n) each: 10¹⁰ in total.
</details>

<details><summary>Hint 2</summary>

Union-find: `parent` pointers to a root per group. `find` with path compression; `union`
by size. Keep a running count of groups.
</details>

<details><summary>Hint 3</summary>

C (Kruskal): sort cables by cost and take each one whose ends are in different groups. If
you end with fewer than `n − 1` cables, the sites can't all be connected.
</details>

Reference solution and discussion: `algorithms/graphs/reference/ex24_growing_networks.py`.
