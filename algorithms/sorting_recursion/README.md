# Algorithms 2: Sorting and recursion

Seven exercises on recursion, sorting, heaps, backtracking and greedy choices.
Exercise numbers match the lessons of the course.

Study notes: [Algorithms step by step](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX),
lessons 6–12.

| # | Exercise | Course lesson | Budget | Folder |
|---|---|---|---|---|
| 6 | Nested folders | [6 · Recursion](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#recursion) | 20 + 15 min | [`ex06_nested_folders`](ex06_nested_folders/) |
| 7 | Leaderboard by hand | [7 · Insertion sort](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#insertion-sort) | 20 + 10 min | [`ex07_leaderboard`](ex07_leaderboard/) |
| 8 | Rankings and calendars | [8 · Merge sort](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#merge-sort) | 30 + 20 min | [`ex08_rankings_calendars`](ex08_rankings_calendars/) |
| 9 | Split around a value | [9 · Quicksort](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#quicksort) | 25 + 15 min | [`ex09_split_around`](ex09_split_around/) |
| 10 | Always the next one | [10 · Heaps](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#heaps) | 30 + 15 min | [`ex10_next_one`](ex10_next_one/) |
| 11 | Every way to choose | [11 · Backtracking](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#backtracking) | 30 + 20 min | [`ex11_every_way`](ex11_every_way/) |
| 12 | Best choice now | [12 · Greedy](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#greedy) | 25 + 15 min | [`ex12_best_choice`](ex12_best_choice/) |

Budgets are "core parts + stretch". In exercises 7–9, write the algorithm yourself:
calling `sorted`, `list.sort` or `heapq.nsmallest` skips the point (the tests can't stop
you, but the reference discussion assumes you didn't).

## How to work an exercise

1. Read the folder's `README.md`. Before coding, write your approach and its Big-O as a
   comment at the top of `solution.py`.
2. Start a timer and implement `solution.py`. Standard library only.
3. Run the tests: `pytest algorithms/sorting_recursion/ex06_nested_folders`, or
   `-k "not stretch"` to skip the stretch part.
4. Stuck? Open the hints in the README **one at a time**.
5. Compare with the reference solution in [`reference/`](reference/).
6. Fill in the progress log.

`PRACTICE_REFERENCE=1 pytest algorithms/sorting_recursion` runs the tests against the
reference solutions.

## Progress log

| # | Exercise | Date | Time taken | Hints used | Tests | Notes |
|---|---|---|---|---|---|---|
| 6 | Nested folders | | | | | |
| 7 | Leaderboard by hand | | | | | |
| 8 | Rankings and calendars | | | | | |
| 9 | Split around a value | | | | | |
| 10 | Always the next one | | | | | |
| 11 | Every way to choose | | | | | |
| 12 | Best choice now | | | | | |

Going more than 50% over budget, or needing hint 3, means that pattern needs another drill.
