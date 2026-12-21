"""Reference solution — Exercise 21, Build plans.  SPOILER.

Pattern: **topological sort (Kahn) and DP on a DAG** (course lesson 21).

Approach
    A: in-degree counts; a deque of ready vertices; output, decrement successors,
    enqueue those reaching 0. Fewer than n outputs means a cycle.
    B: Kahn in batches: everything ready at the start of a round is one semester.
    The number of rounds is the longest chain of prerequisites (in vertices).
    C: process vertices in topological order; finish[v] = durations[v] + the latest
    finish among its prerequisites.

Complexity
    O(V + E) time and space for all three.

Edge cases that commonly break submissions
    - Self-loops (u, u) and two-cycles: must report impossible.
    - B: counting a course in the same semester as its prerequisite (batch boundaries).
    - C: using the *sum* of all durations, or the longest path counted in edges.
    - Recursive DFS topological sort on a 10^5 chain: RecursionError.

What interviewers look for (junior → senior)
    Models "before" as a directed edge, knows a topological order exists iff the graph
    is acyclic, and detects the cycle case instead of looping forever.

Follow-ups
    - Lexicographically smallest order: a heap instead of a deque.
    - At most k courses per semester: NP-hard in general (bitmask DP for small n).
    - Which tasks have slack? Compute latest start times with a backward pass.
"""

from collections import deque


def _graph(n: int, deps: list[tuple[int, int]]) -> tuple[list[list[int]], list[int]]:
    adj: list[list[int]] = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in deps:
        adj[u].append(v)
        indeg[v] += 1
    return adj, indeg


def build_order(n: int, deps: list[tuple[int, int]]) -> list[int] | None:
    adj, indeg = _graph(n, deps)
    ready = deque(v for v in range(n) if indeg[v] == 0)
    order = []
    while ready:
        v = ready.popleft()
        order.append(v)
        for u in adj[v]:
            indeg[u] -= 1
            if indeg[u] == 0:
                ready.append(u)
    return order if len(order) == n else None


def min_semesters(n: int, prereqs: list[tuple[int, int]]) -> int:
    adj, indeg = _graph(n, prereqs)
    ready = [v for v in range(n) if indeg[v] == 0]
    semesters = taken = 0
    while ready:
        semesters += 1
        nxt = []
        for v in ready:
            taken += 1
            for u in adj[v]:
                indeg[u] -= 1
                if indeg[u] == 0:
                    nxt.append(u)
        ready = nxt
    return semesters if taken == n else -1


def project_length(durations: list[int], deps: list[tuple[int, int]]) -> int | None:
    n = len(durations)
    order = build_order(n, deps)
    if order is None:
        return None
    preds: list[list[int]] = [[] for _ in range(n)]
    for u, v in deps:
        preds[v].append(u)
    finish = [0] * n
    for v in order:
        finish[v] = durations[v] + max((finish[u] for u in preds[v]), default=0)
    return max(finish, default=0)
