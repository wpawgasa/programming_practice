# Exercise 23 — Loops that pay

`senior · budget: 30 min (+25 min stretch) · edit: solution.py`

Negative edge weights and all-pairs distances.

## Part A — `has_arbitrage(rates) -> bool`

`rates[i][j]` is how many units of currency `j` one unit of currency `i` buys (`0` means
no market). Return `True` if some cycle of trades multiplies money by more than
`1 + 1e-9`.

`has_arbitrage([[1, 0.9, 0], [0, 1, 1.2], [0.95, 0, 1]])` → `True` (0.9 × 1.2 × 0.95 = 1.026)

## Part B — `most_central(n, roads) -> int`

An undirected, connected road network: `roads` are `(u, v, km)` with `km ≥ 0`. Return the
site whose **farthest** other site is as close as possible (smallest index on ties).

`most_central(4, [(0, 1, 1), (1, 2, 1), (2, 3, 1)])` → `1`

## Part C (stretch) — `distances_with_debts(n, edges, src) -> list[float]`

Directed edges `(u, v, w)` may have **negative** weights. Return the shortest distance
from `src` to every vertex: `inf` if unreachable, `-inf` if a negative cycle can be
reached on the way (the distance can be made arbitrarily small), otherwise the number.

```python
edges = [(0, 1, 1), (1, 2, -1), (2, 1, -1), (2, 3, 1), (0, 4, 2)]
distances_with_debts(6, edges, 0)  # [0, -inf, -inf, -inf, 2, inf]
```

**Constraints.** A: up to 50 currencies. B: up to 300 sites. C: up to 500 vertices,
5 000 edges.

## Before you code, write down

How does a product of rates become a sum of weights? Why do V − 1 rounds of relaxation
suffice without negative cycles, and what does an improvement in round V mean?

## Run the tests

```bash
pytest algorithms/graphs/ex23_loops_that_pay
```

---

<details><summary>Hint 1</summary>

A: take `−log(rate)` as an edge weight. A profitable loop (product > 1) is a cycle with
**negative** total weight.
</details>

<details><summary>Hint 2</summary>

A: Bellman–Ford from a virtual source with a 0-weight edge to every currency, so a
negative cycle anywhere is found. B: Floyd–Warshall, then the row with the smallest
maximum.
</details>

<details><summary>Hint 3</summary>

C: run V − 1 rounds of Bellman–Ford. Then every vertex that can still be relaxed in
round V is on or after a negative cycle: mark it `-inf`, and spread `-inf` to everything
reachable from it (BFS).
</details>

Reference solution and discussion: `algorithms/graphs/reference/ex23_loops_that_pay.py`.
