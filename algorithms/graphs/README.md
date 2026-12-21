# Algorithms 4: Graphs

Six exercises on traversal, ordering, shortest paths and connectivity. Exercise numbers
match the lessons of the course. Several problems never say "graph" — spotting the
vertices and edges is part of the practice.

Study notes: [Algorithms step by step](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX),
lessons 19–24.

| # | Exercise | Course lesson | Budget | Folder |
|---|---|---|---|---|
| 19 | Fewest moves | [19 · BFS](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#bfs) | 30 + 20 min | [`ex19_fewest_moves`](ex19_fewest_moves/) |
| 20 | Regions and loops | [20 · DFS](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#dfs) | 30 + 20 min | [`ex20_regions_loops`](ex20_regions_loops/) |
| 21 | Build plans | [21 · Topological sort](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#topological-sort) | 30 + 15 min | [`ex21_build_plans`](ex21_build_plans/) |
| 22 | Cheapest routes | [22 · Dijkstra](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#dijkstra) | 30 + 25 min | [`ex22_cheapest_routes`](ex22_cheapest_routes/) |
| 23 | Loops that pay | [23 · Bellman–Ford and Floyd–Warshall](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#negative-and-all-pairs) | 30 + 25 min | [`ex23_loops_that_pay`](ex23_loops_that_pay/) |
| 24 | Growing networks | [24 · Union-find and MST](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#union-find-mst) | 30 + 15 min | [`ex24_growing_networks`](ex24_growing_networks/) |

Budgets are "core parts + stretch". `data_structures/ex06_metro_hops` is a good warm-up
for exercise 19.

## How to work an exercise

1. Read the folder's `README.md`. Before coding, write down: what are the vertices, what
   are the edges, are they weighted or directed, and which algorithm that implies.
2. Start a timer and implement `solution.py`. Standard library only. Prefer explicit
   stacks to recursion: some tests use graphs deep enough to hit Python's recursion limit.
3. Run the tests: `pytest algorithms/graphs/ex19_fewest_moves`, or `-k "not stretch"`.
4. Stuck? Open the hints **one at a time**.
5. Compare with the reference solution in [`reference/`](reference/).
6. Fill in the progress log.

`PRACTICE_REFERENCE=1 pytest algorithms/graphs` runs the tests against the reference
solutions.

## Progress log

| # | Exercise | Date | Time taken | Hints used | Tests | Notes |
|---|---|---|---|---|---|---|
| 19 | Fewest moves | | | | | |
| 20 | Regions and loops | | | | | |
| 21 | Build plans | | | | | |
| 22 | Cheapest routes | | | | | |
| 23 | Loops that pay | | | | | |
| 24 | Growing networks | | | | | |

Going more than 50% over budget, or needing hint 3, means that pattern needs another drill.
