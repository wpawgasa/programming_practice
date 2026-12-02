"""Reference solution — Exercise 6, Fewest metro hops.  SPOILER.

Pattern: **graph + BFS**.

Approach
    1. Build an adjacency list: station -> set of neighbouring stations. Add both
       directions for each consecutive pair on a line, and register single-station
       lines too.
    2. BFS from start with a deque. BFS visits every station at distance d before
       any at distance d + 1, so the first time a station is discovered is via a
       shortest route. Record each station's parent when it's discovered; the
       parent dict doubles as the visited set (it's what stops loops).
    3. On discovering goal, walk parents back to start and reverse.

Complexity
    O(V + E) time and space (building the graph plus one BFS).

Edge cases that commonly break submissions
    - DFS instead of BFS: finds *a* route, not the shortest.
    - Marking visited when popping instead of when pushing: still correct, but a
      station can be queued many times (wasted work on dense graphs).
    - No visited set: loops (the Circle line) run forever.
    - Adding edges in one direction only.
    - Recursive search on a 100,000-station line: RecursionError.
    - Forgetting start == goal and stations that appear on a single-station line.

What interviewers look for (junior)
    Builds the graph explicitly, says "unweighted shortest path -> BFS", rebuilds
    the path from parents, states O(V + E).

Follow-ups
    - Fewest *line changes* instead of fewest stops: search over (station, line)
      states; riding along a line costs 0 and changing costs 1 -> 0-1 BFS with a
      deque (appendleft for cost-0 moves).
    - Travel times per hop: Dijkstra with a heap.
    - Many queries on a fixed network: BFS from both ends at once (bidirectional
      BFS) roughly square-roots the explored area.
"""

from collections import defaultdict, deque


def fewest_hops(lines: dict[str, list[str]], start: str, goal: str) -> list[str] | None:
    graph: dict[str, set[str]] = defaultdict(set)
    for stations in lines.values():
        for station in stations:
            graph.setdefault(station, set())  # register one-station lines too
        for a, b in zip(stations, stations[1:], strict=False):
            graph[a].add(b)
            graph[b].add(a)

    if start not in graph or goal not in graph:
        raise ValueError("start and goal must both be stations on some line")
    if start == goal:
        return [start]

    parent: dict[str, str | None] = {start: None}
    queue = deque([start])
    while queue:
        station = queue.popleft()
        for nb in sorted(graph[station]):  # sorted only to make output deterministic
            if nb in parent:
                continue
            parent[nb] = station
            if nb == goal:
                route = [goal]
                while parent[route[-1]] is not None:
                    route.append(parent[route[-1]])
                return route[::-1]
            queue.append(nb)
    return None
