# Algorithms 3: Dynamic programming

Six exercises, from one-row tables to intervals and bitmasks. Exercise numbers match the
lessons of the course.

Study notes: [Algorithms step by step](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX),
lessons 13–18.

| # | Exercise | Course lesson | Budget | Folder |
|---|---|---|---|---|
| 13 | Climbing and decoding | [13 · Recursion to DP](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#dp-intro) | 25 + 15 min | [`ex13_climb_decode`](ex13_climb_decode/) |
| 14 | Choices along a line | [14 · 1-D DP](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#dp-1d) | 25 + 15 min | [`ex14_along_a_line`](ex14_along_a_line/) |
| 15 | Fixed budget | [15 · Knapsack](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#knapsack) | 25 + 20 min | [`ex15_fixed_budget`](ex15_fixed_budget/) |
| 16 | Comparing texts | [16 · LCS and edit distance](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#two-sequences) | 30 + 20 min | [`ex16_comparing_texts`](ex16_comparing_texts/) |
| 17 | Rising trends | [17 · LIS](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#lis) | 30 + 20 min | [`ex17_rising_trends`](ex17_rising_trends/) |
| 18 | Ranges and subsets | [18 · Interval and bitmask DP](https://claude.ai/artifact/PimUEfzG8HjQzWdwFzN7NX#interval-bitmask) | 35 + 20 min | [`ex18_ranges_subsets`](ex18_ranges_subsets/) |

Budgets are "core parts + stretch".

## How to work a DP exercise

1. Read the folder's `README.md`. Before coding, write the **five parts** as a comment at
   the top of `solution.py`:

   ```
   # State:       dp[i] = ...
   # Transition:  dp[i] = ...
   # Base cases:  ...
   # Order:       ...
   # Answer:      ...
   ```

2. Start a timer and implement `solution.py`. Standard library only. Memoised recursion
   (`functools.cache`) is fine to start with; the `perf` tests are sized so a correct
   table or memo passes and exponential recursion doesn't.
3. Run the tests: `pytest algorithms/dynamic_programming/ex13_climb_decode`, or
   `-k "not stretch"`.
4. Stuck? Open the hints **one at a time**. Hint 2 usually gives the state.
5. Compare with the reference solution in [`reference/`](reference/).
6. Fill in the progress log.

`PRACTICE_REFERENCE=1 pytest algorithms/dynamic_programming` runs the tests against the
reference solutions.

## Progress log

| # | Exercise | Date | Time taken | Hints used | Tests | Notes |
|---|---|---|---|---|---|---|
| 13 | Climbing and decoding | | | | | |
| 14 | Choices along a line | | | | | |
| 15 | Fixed budget | | | | | |
| 16 | Comparing texts | | | | | |
| 17 | Rising trends | | | | | |
| 18 | Ranges and subsets | | | | | |

If you needed hint 2 (the state), redo the exercise from scratch two days later.
