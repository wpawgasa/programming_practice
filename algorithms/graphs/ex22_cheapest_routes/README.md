# Exercise 22 — Cheapest routes

`senior · budget: 30 min (+25 min stretch) · edit: solution.py`

Weighted edges, non-negative costs. The stretch adds a constraint that breaks plain
Dijkstra.

## Part A — `signal_time(n, links, src) -> int`

Servers `0 … n−1`; `links` are directed `(u, v, ms)` with `ms ≥ 0`. A message starts at
`src` at time 0 and travels along every link. Return the time when **every** server has
received it, or `-1` if some never does.

`signal_time(4, [(1, 0, 1), (1, 2, 1), (2, 3, 1)], 1)` → `2`

## Part B — `min_effort(heights) -> int`

A rectangular grid of heights. Moving between adjacent cells costs the absolute height
difference; a route's **effort** is its single largest step. Return the minimum effort from
the top-left cell to the bottom-right cell.

`min_effort([[1, 2, 2], [3, 8, 2], [5, 3, 5]])` → `2`

## Part C (stretch) — `cheapest_with_stops(n, flights, src, dst, max_stops) -> int`

Airports `0 … n−1`; `flights` are directed `(u, v, price)`. Return the cheapest price from
`src` to `dst` using **at most `max_stops` intermediate airports**, or `-1`.

```python
flights = [(0, 1, 100), (1, 2, 100), (0, 2, 500)]
cheapest_with_stops(3, flights, 0, 2, 1)  # 200 (0 -> 1 -> 2)
cheapest_with_stops(3, flights, 0, 2, 0)  # 500 (direct only)
```

**Constraints.** A: up to 10⁵ servers and 2·10⁵ links. B: up to 300 × 300. C: n ≤ 100,
up to 10⁴ flights.

## Before you code, write down

Why does popping the smallest tentative distance make it final? For B: what replaces `+`,
and does the argument still hold? For C: why can't you keep one distance per airport?

## Run the tests

```bash
pytest algorithms/graphs/ex22_cheapest_routes
```

---

<details><summary>Hint 1</summary>

A: Dijkstra from `src`; the answer is the largest final distance. B: Dijkstra where the
cost of extending a route to a neighbour is `max(effort so far, |h1 − h2|)`.
</details>

<details><summary>Hint 2</summary>

Use `heapq` with `(distance, vertex)` entries and **lazy deletion**: skip an entry if its
distance is larger than the best recorded for that vertex.
</details>

<details><summary>Hint 3</summary>

C: a cheaper route that used more stops can't replace a dearer one with fewer stops. Run
`max_stops + 1` rounds of Bellman–Ford relaxation, each round reading a **copy** of the
previous round's prices, so each round adds at most one flight.
</details>

Reference solution and discussion: `algorithms/graphs/reference/ex22_cheapest_routes.py`.
