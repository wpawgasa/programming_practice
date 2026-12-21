# Algorithms 1: Foundations

Five exercises that drill the patterns behind most array and string questions:
hashing, two pointers, sliding windows, prefix sums and binary search. Each exercise
has two core parts taken from the course's practice problems, and most have a
**stretch** part that pushes the same pattern one step further.

Study notes: [Algorithms step by step](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX),
lessons 1–5. Read the lesson first, then come here and solve without looking back.

| # | Exercise | Course lesson | Budget | Folder |
|---|---|---|---|---|
| 1 | Voucher pairs | [1 · Solving and measuring cost](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#solving) | 15 + 10 min | [`ex01_voucher_pairs`](ex01_voucher_pairs/) |
| 2 | Sorted sensor readings | [2 · Two pointers](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#two-pointers) | 20 + 20 min | [`ex02_sorted_readings`](ex02_sorted_readings/) |
| 3 | Sales streaks | [3 · Sliding window](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#sliding-window) | 25 + 20 min | [`ex03_sales_streaks`](ex03_sales_streaks/) |
| 4 | Step-count questions | [4 · Prefix sums](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#prefix-sums) | 20 + 15 min | [`ex04_step_counts`](ex04_step_counts/) |
| 5 | Smallest setting that works | [5 · Binary search](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#binary-search) | 25 + 20 min | [`ex05_smallest_setting`](ex05_smallest_setting/) |

Budgets are "core parts + stretch".

## How to work an exercise

1. Read the folder's `README.md`. Before coding, write your approach and its Big-O as
   a comment at the top of `solution.py`.
2. Start a timer and implement `solution.py`. Standard library only.
3. Run the tests:

   ```bash
   pytest algorithms/foundations/ex01_voucher_pairs        # one exercise
   pytest algorithms/foundations/ex01_voucher_pairs -k "not stretch"
   pytest algorithms/foundations                           # the whole group
   ```

4. Stuck? Open the hints in the README **one at a time**.
5. When the tests pass (or the budget runs out), compare with the reference solution
   in [`reference/`](reference/). Each docstring covers the approach, the complexity,
   the edge cases that usually break, and follow-up questions.
6. Fill in the progress log below.

The `perf` tests use inputs large enough that the brute-force approach takes minutes.
If one of them seems to hang, that's the test telling you the complexity is too high.

```bash
PRACTICE_REFERENCE=1 pytest algorithms/foundations   # check the tests against the references
```

## Progress log

| # | Exercise | Date | Time taken | Hints used | Tests | Notes |
|---|---|---|---|---|---|---|
| 1 | Voucher pairs | | | | | |
| 2 | Sorted sensor readings | | | | | |
| 3 | Sales streaks | | | | | |
| 4 | Step-count questions | | | | | |
| 5 | Smallest setting that works | | | | | |

Going more than 50% over budget, or needing hint 3, means that pattern needs another drill.
