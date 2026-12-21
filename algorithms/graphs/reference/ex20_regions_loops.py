"""Reference solution — Exercise 20, Regions and loops.  SPOILER.

Pattern: **DFS: components, flood fill, cycle detection** (course lesson 20).

Approach
    A: flood fill each unvisited land cell with an explicit stack, counting cells.
    B: iterative DFS remembering the cable used to arrive; reaching a seen vertex by a
    different cable proves a second route. Comparing cable ids (not parent vertices)
    makes two parallel cables count as a cycle.
    C: three-colour DFS with an explicit stack of (vertex, neighbour iterator) and a
    `path` list mirroring the grey vertices. An edge to a grey vertex u closes the
    cycle path[path_index[u]:].

Complexity
    A: O(R * C). B, C: O(V + E) time and space, no recursion.

Edge cases that commonly break submissions
    - Recursion on a 10^5-long path or a 600x600 snake: RecursionError.
    - B: skipping the parent *vertex* misses parallel cables.
    - C: treating any visited vertex as a cycle (a diamond A->B->D, A->C->D is not).
    - C: vertices that only appear as values (no key in `waits`).

What interviewers look for (junior → senior)
    Explains grey vs black, writes an iterative DFS confidently, and says why BFS
    would also do for A but not (easily) for C.

Follow-ups
    - All strongly connected components: Tarjan or Kosaraju, O(V + E).
    - B online, as cables are added: union-find (exercise 24).
    - Remove the fewest waits to break every deadlock: feedback arc set, NP-hard.
"""


def largest_island(grid: list[str]) -> int:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    seen = [[False] * cols for _ in range(rows)]
    best = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "#" or seen[r][c]:
                continue
            seen[r][c] = True
            stack, size = [(r, c)], 0
            while stack:
                y, x = stack.pop()
                size += 1
                for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if (
                        0 <= ny < rows
                        and 0 <= nx < cols
                        and grid[ny][nx] == "#"
                        and not seen[ny][nx]
                    ):
                        seen[ny][nx] = True
                        stack.append((ny, nx))
            best = max(best, size)
    return best


def has_redundant_cable(n: int, cables: list[tuple[int, int]]) -> bool:
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for k, (u, v) in enumerate(cables):
        adj[u].append((v, k))
        adj[v].append((u, k))
    seen = [False] * n
    for s in range(n):
        if seen[s]:
            continue
        seen[s] = True
        stack = [(s, -1)]
        while stack:
            v, via = stack.pop()
            for u, k in adj[v]:
                if k == via:
                    continue
                if seen[u]:
                    return True
                seen[u] = True
                stack.append((u, k))
    return False


def find_deadlock(waits: dict[str, list[str]]) -> list[str] | None:
    nodes = set(waits)
    for targets in waits.values():
        nodes.update(targets)
    WHITE, GREY, BLACK = 0, 1, 2
    color = dict.fromkeys(nodes, WHITE)
    for s in sorted(nodes):
        if color[s] != WHITE:
            continue
        color[s] = GREY
        path, where = [s], {s: 0}
        stack = [iter(waits.get(s, []))]
        while stack:
            for u in stack[-1]:
                if color[u] == GREY:
                    return path[where[u] :]
                if color[u] == WHITE:
                    color[u] = GREY
                    where[u] = len(path)
                    path.append(u)
                    stack.append(iter(waits.get(u, [])))
                    break
            else:
                stack.pop()
                done = path.pop()
                del where[done]
                color[done] = BLACK
    return None
