# Data structures: practice set

Six short problems, one per structure family, easiest first. Each one is a realistic
task where picking the right structure is most of the work. The problem titles don't
name the structure on purpose: spotting it is part of the practice.

Study notes for this set: [Python Data Structures, in Plain Words](https://claude.ai/artifact/MZ1SyuyZXaCYHRD6B7zExM)

| # | Exercise | Budget | Folder |
|---|---|---|---|
| 1 | Config file checker | 15 min | [`ex01_config_checker`](ex01_config_checker/) |
| 2 | Recent requests limiter | 15 min | [`ex02_rate_limiter`](ex02_rate_limiter/) |
| 3 | Repeated order IDs | 10 min + 10 bonus | [`ex03_repeated_orders`](ex03_repeated_orders/) |
| 4 | Undo-able playlist | 25 min + 15 stretch | [`ex04_playlist`](ex04_playlist/) |
| 5 | Merge delivery logs | 25 min | [`ex05_merge_logs`](ex05_merge_logs/) |
| 6 | Fewest metro hops | 25 min | [`ex06_metro_hops`](ex06_metro_hops/) |

## How to work an exercise

1. Read the folder's `README.md`. Before coding, write your approach and its Big-O as
   a comment at the top of `solution.py`.
2. Start a timer and implement `solution.py`. Standard library only.
3. Run the tests:

   ```bash
   pytest data_structures/ex01_config_checker     # one exercise
   pytest data_structures                         # everything
   ```

4. Stuck? Open the hints in the README **one at a time**.
5. When the tests pass (or the budget runs out), compare with the reference solution
   in [`reference/`](reference/). Each file's docstring explains the approach, the
   complexity, the edge cases that usually break, and follow-up questions.
6. Fill in the progress log below.

Every test file imports your `solution.py`. To check the tests against the reference
solutions instead:

```bash
PRACTICE_REFERENCE=1 pytest data_structures
```

## Progress log

| # | Exercise | Date | Time taken | Hints used | Tests | Notes |
|---|---|---|---|---|---|---|
| 1 | Config file checker | | | | | |
| 2 | Recent requests limiter | | | | | |
| 3 | Repeated order IDs | | | | | |
| 4 | Undo-able playlist | | | | | |
| 5 | Merge delivery logs | | | | | |
| 6 | Fewest metro hops | | | | | |

Going more than 50% over budget, or needing hint 3, means that pattern needs another drill.
