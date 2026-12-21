"""Reference solution — Exercise 24, Growing networks.  SPOILER.

Pattern: **union-find and Kruskal** (course lesson 24).

Approach
    One UnionFind with path compression and union by size; `union` returns whether a
    merge happened.
    A: start with n groups; each successful union lowers the count; record it each time.
    B: the first union that returns False joins two machines already connected.
    C: Kruskal: sort by cost, take every cable that merges two groups; fewer than n - 1
    taken means the sites can't all be connected.

Complexity
    A, B: O(m * alpha(n)), effectively O(m). C: O(m log m) for the sort.

Edge cases that commonly break submissions
    - A: BFS/DFS from scratch after each friendship: O(n * m) (the perf test).
    - Union without path compression or union by size: O(n) finds on a long chain.
    - B: a self-loop (0, 0) is redundant immediately.
    - C: returning a forest's cost when the graph is disconnected; n == 1 costs 0.

What interviewers look for (junior → senior)
    Recognises dynamic connectivity, implements find/union with both optimisations,
    and justifies Kruskal with the cut property.

Follow-ups
    - Deletions as well as additions: process offline in reverse, or a dynamic
      connectivity structure (hard).
    - C on a dense graph: Prim with an O(V^2) array.
    - Clustering into k groups: Kruskal, stopping when k groups remain.
"""


class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
        self.groups = n

    def find(self, x: int) -> int:
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.groups -= 1
        return True


def groups_over_time(n: int, friendships: list[tuple[int, int]]) -> list[int]:
    uf = UnionFind(n)
    out = []
    for a, b in friendships:
        uf.union(a, b)
        out.append(uf.groups)
    return out


def first_redundant(n: int, cables: list[tuple[int, int]]) -> tuple[int, int] | None:
    uf = UnionFind(n)
    for a, b in cables:
        if not uf.union(a, b):
            return (a, b)
    return None


def cheapest_network(n: int, cables: list[tuple[int, int, int]]) -> int | None:
    uf = UnionFind(n)
    total = used = 0
    for u, v, w in sorted(cables, key=lambda c: c[2]):
        if uf.union(u, v):
            total += w
            used += 1
            if used == n - 1:
                break
    return total if used == n - 1 or n <= 1 else None
