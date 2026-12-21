"""Reference solution — Exercise 23, Loops that pay.  SPOILER.

Pattern: **Bellman–Ford, negative cycles, Floyd–Warshall** (course lesson 23).

Approach
    A: weight(i -> j) = -log(rate). Product > 1 <=> sum of weights < 0. Bellman–Ford
    from a virtual source with 0-weight edges to all currencies; an improvement in
    round V (beyond a small tolerance) means a negative cycle exists.
    B: Floyd–Warshall (k outermost), then argmin over rows of the row maximum.
    C: V - 1 Bellman–Ford rounds; then any vertex still relaxable is affected by a
    negative cycle; mark it and everything reachable from it as -inf with a BFS.

Complexity
    A: O(n^3) (n currencies, ~n^2 edges, n rounds). B: O(V^3). C: O(V * E).

Edge cases that commonly break submissions
    - A: floating point: 0.5 * 2.0 must not count as profit; use a tolerance.
    - A: running from only one source misses cycles not reachable from it.
    - B: k not the outermost loop in Floyd–Warshall.
    - C: marking only the vertices *on* the cycle, not those downstream of it.
    - C: reporting -inf for a negative cycle that src can't reach.

What interviewers look for (senior)
    Turns products into sums with logarithms, knows why V - 1 rounds suffice, and
    distinguishes "a negative cycle exists" from "it affects this vertex".

Follow-ups
    - Return the arbitrage loop: keep parents, walk back V steps from a relaxed vertex.
    - B on a sparse graph with 10^5 sites: Dijkstra from each site, or just from the
      candidates (tree centre: two BFS passes on a tree).
    - Johnson's algorithm for all pairs with negative edges on sparse graphs.
"""

import math
from collections import deque


def has_arbitrage(rates: list[list[float]]) -> bool:
    n = len(rates)
    edges = [
        (i, j, -math.log(rates[i][j]))
        for i in range(n)
        for j in range(n)
        if i != j and rates[i][j] > 0
    ]
    dist = [0.0] * n  # virtual source: every currency starts at 0
    eps = 1e-9
    for _ in range(n):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v] - eps:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            return False
    return any(dist[u] + w < dist[v] - eps for u, v, w in edges)


def most_central(n: int, roads: list[tuple[int, int, int]]) -> int:
    inf = math.inf
    d = [[0 if i == j else inf for j in range(n)] for i in range(n)]
    for u, v, w in roads:
        if w < d[u][v]:
            d[u][v] = d[v][u] = w
    for k in range(n):
        dk = d[k]
        for i in range(n):
            dik = d[i][k]
            if dik == inf:
                continue
            di = d[i]
            for j in range(n):
                if dik + dk[j] < di[j]:
                    di[j] = dik + dk[j]
    return min(range(n), key=lambda i: (max(d[i]), i))


def distances_with_debts(n: int, edges: list[tuple[int, int, int]], src: int) -> list[float]:
    dist = [math.inf] * n
    dist[src] = 0
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v, _ in edges:
        adj[u].append(v)
    q = deque(v for u, v, w in edges if dist[u] != math.inf and dist[u] + w < dist[v])
    for v in q:
        dist[v] = -math.inf
    while q:
        v = q.popleft()
        for u in adj[v]:
            if dist[u] != -math.inf:
                dist[u] = -math.inf
                q.append(u)
    return dist
