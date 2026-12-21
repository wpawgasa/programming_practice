"""Reference solution — Exercise 19, Fewest moves.  SPOILER.

Pattern: **BFS, multi-source BFS, implicit graphs** (course lesson 19).

Approach
    A: multi-source BFS. Every exit enters the queue at distance 0; the rings grow from
    all exits at once, so each cell is reached first from its nearest exit.
    B: vertices are words, edges join words one letter apart. Generate neighbours by
    changing each position to each letter and checking a set: O(L * 26) per word,
    instead of comparing against every word (O(N * L)).
    C: vertices are the 10^4 codes, 8 neighbours each. Deadends are pre-marked visited.

Complexity
    A: O(R * C). B: O(N * L * 26) set lookups (each costs O(L) to hash).
    C: O(10^4 * 8) at most.

Edge cases that commonly break submissions
    - A: one BFS per exit or per cell: O((R*C)^2) on the perf test.
    - A: marking visited on dequeue: cells enter the queue many times.
    - B: `end` not in the word list -> -1; start == end -> 0.
    - C: "0000" is a deadend; the target is "0000"; wrap-around 9 <-> 0.

What interviewers look for (junior → senior)
    Names the graph without being told, picks BFS for "fewest steps, equal costs", and
    avoids building edges that can be generated on the fly.

Follow-ups
    - Bidirectional BFS for B and C: search from both ends; explores ~2 * b^(d/2)
      states instead of b^d.
    - Weighted moves (some wheels are stiff): Dijkstra.
    - Return the actual ladder: keep parent pointers.
"""

from collections import deque
from string import ascii_lowercase


def nearest_exit(grid: list[str]) -> list[list[int]]:
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    dist = [[-1] * cols for _ in range(rows)]
    q = deque()
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "E":
                dist[r][c] = 0
                q.append((r, c))
    while q:
        r, c = q.popleft()
        d = dist[r][c] + 1
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and dist[nr][nc] == -1 and grid[nr][nc] != "#":
                dist[nr][nc] = d
                q.append((nr, nc))
    return dist


def ladder(start: str, end: str, words: list[str]) -> int:
    if start == end:
        return 0
    word_set = set(words)
    if end not in word_set:
        return -1
    dist = {start: 0}
    q = deque([start])
    while q:
        w = q.popleft()
        for i in range(len(w)):
            for ch in ascii_lowercase:
                nxt = w[:i] + ch + w[i + 1 :]
                if nxt in word_set and nxt not in dist:
                    dist[nxt] = dist[w] + 1
                    if nxt == end:
                        return dist[nxt]
                    q.append(nxt)
    return -1


def open_lock(deadends: list[str], target: str) -> int:
    dead = set(deadends)
    if "0000" in dead:
        return -1
    if target == "0000":
        return 0
    dist = {"0000": 0}
    q = deque(["0000"])
    while q:
        code = q.popleft()
        for i in range(4):
            digit = int(code[i])
            for step in (1, -1):
                nxt = code[:i] + str((digit + step) % 10) + code[i + 1 :]
                if nxt in dead or nxt in dist:
                    continue
                dist[nxt] = dist[code] + 1
                if nxt == target:
                    return dist[nxt]
                q.append(nxt)
    return -1
