# Programming Practice

Interview-style programming exercises in Python, each with tests, hints and a
reference solution.

## Topics

| Topic | Exercises |
|---|---|
| [Data structures](data_structures/) | Stack, queue, hash table, linked list, heap, graph (6 exercises) |
| [Algorithms 1: Foundations](algorithms/foundations/) | Hashing, two pointers, sliding window, prefix sums, binary search (exercises 1–5) |
| [Algorithms 2: Sorting and recursion](algorithms/sorting_recursion/) | Recursion, insertion / merge / quick sort, heaps, backtracking, greedy (6–12) |
| [Algorithms 3: Dynamic programming](algorithms/dynamic_programming/) | 1-D DP, knapsack, LCS / edit distance, LIS, interval and bitmask DP (13–18) |
| [Algorithms 4: Graphs](algorithms/graphs/) | BFS, DFS, topological sort, Dijkstra, Bellman–Ford / Floyd–Warshall, union-find / MST (19–24) |

The algorithms exercises follow the lessons of the course
[Algorithms step by step](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX): read a lesson,
then do the exercise with the same number.

## Setup

Open the folder in the dev container (VS Code: **Reopen in Container**), or locally:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
```

## Run

```bash
pytest                                   # all exercises (fail until you solve them)
pytest data_structures/ex01_config_checker
pytest algorithms/foundations            # one algorithms group
pytest algorithms -k "not stretch"       # skip the stretch parts
PRACTICE_REFERENCE=1 pytest              # run the tests against the reference solutions
ruff check .                             # lint
```

## Layout

```
data_structures/
  exNN_<name>/
    README.md        problem statement, examples, hints
    solution.py      your code goes here
    test_<name>.py   pytest suite
  reference/         reference solutions with discussion (spoilers)
algorithms/
  <group>/           foundations, sorting_recursion, dynamic_programming, graphs
    exNN_<name>/     same layout as above; NN matches the course lesson
    reference/
```
