"""Reference solution — Exercise 22, Cheapest routes.  SPOILER.

Pattern: **Dijkstra, and when a constraint breaks it** (course lesson 22).

Approach
    A: Dijkstra with heapq and lazy deletion; the answer is the largest distance, or
    -1 if some server was never reached.
    B: Dijkstra on the grid where extending a route costs max(effort, |dh|). Works
    because a route's cost never decreases as it grows, which is all the proof needs.
    C: a route's state must include the number of flights used. Bellman–Ford limited to
    max_stops + 1 rounds: each round relaxes every flight once from a *frozen copy* of
    the previous prices, so after round r the prices are the cheapest with <= r flights.

Complexity
    A: O((V + E) log V). B: O(RC log RC). C: O((k + 1) * E).

Edge cases that commonly break submissions
    - A: stopping when the heap empties without checking that everyone was reached.
    - A: forgetting the stale-entry check (still correct, but slow on dense graphs).
    - B: summing differences instead of taking the max.
    - C: plain Dijkstra keeps only the cheapest price per airport and loses cheaper-
      but-shorter alternatives (see test_stretch_dijkstra_trap); relaxing in place
      inside a round lets one round chain several flights.

What interviewers look for (senior)
    States the non-negative-weight requirement, uses lazy deletion knowingly, and
    explains why C needs a bigger state (airport, flights used) or a round-limited
    Bellman–Ford.

Follow-ups
    - Return the route as well: store parents when relaxing.
    - A single target with coordinates: A* with an admissible heuristic.
    - B as binary search on the answer + BFS, or union-find adding edges by weight.
"""

import heapq


def signal_time(n: int, links: list[tuple[int, int, int]], src: int) -> int:
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for u, v, w in links:
        adj[u].append((v, w))
    dist = {src: 0}
    heap = [(0, src)]
    while heap:
        d, v = heapq.heappop(heap)
        if d > dist[v]:
            continue
        for u, w in adj[v]:
            nd = d + w
            if nd < dist.get(u, float("inf")):
                dist[u] = nd
                heapq.heappush(heap, (nd, u))
    return max(dist.values()) if len(dist) == n else -1


def min_effort(heights: list[list[int]]) -> int:
    rows, cols = len(heights), len(heights[0])
    best = {(0, 0): 0}
    heap = [(0, 0, 0)]
    while heap:
        e, r, c = heapq.heappop(heap)
        if (r, c) == (rows - 1, cols - 1):
            return e
        if e > best[(r, c)]:
            continue
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols:
                ne = max(e, abs(heights[nr][nc] - heights[r][c]))
                if ne < best.get((nr, nc), float("inf")):
                    best[(nr, nc)] = ne
                    heapq.heappush(heap, (ne, nr, nc))
    return 0


def cheapest_with_stops(
    n: int, flights: list[tuple[int, int, int]], src: int, dst: int, max_stops: int
) -> int:
    inf = float("inf")
    price = [inf] * n
    price[src] = 0
    for _ in range(max_stops + 1):
        prev = price[:]  # this round may only extend routes from the previous round
        for u, v, w in flights:
            if prev[u] + w < price[v]:
                price[v] = prev[u] + w
    return -1 if price[dst] == inf else int(price[dst])
