"""Reference solution — Exercise 14, Choices along a line.  SPOILER.

Pattern: **1-D DP: "which piece came last" and "ends exactly here"** (course lesson 14).

Five parts
    A  state: ok[i] = text[:i] can be split. transition: ok[i] = any(ok[i - L] and
       text[i-L:i] in words) over the distinct word lengths L. base: ok[0] = True.
    B  state: end = best sum of a stretch ending exactly at i (Kadane).
       transition: end = max(x, end + x). answer: max over i.
    C  the circle forbids taking both house 0 and house n-1, so the answer is the best of
       the line problem on values[1:] and on values[:-1] (n == 1: just values[0]).

Complexity
    A: O(n * L) slices of length up to 20, i.e. O(n * L * 20) character work.
    B, C: O(n) time, O(1) space.

Edge cases that commonly break submissions
    - A: backtracking without memo: exponential on "aaaa...ab" (the perf test).
    - B: initialising best to 0 returns 0 for all-negative input (non-empty stretch!).
    - C: running the line problem on values[1:-1] (drops a valid option); n == 1.

What interviewers look for (junior → senior)
    Picks a state that makes the transition look back only one step, and explains why
    "ends exactly here" works for B where "best up to here" doesn't.

Follow-ups
    - A: return one actual split, or all splits (backtracking guided by ok[]).
    - B: also return the start and end days; the 2-D version (max sum rectangle) runs
      Kadane on every pair of rows: O(rows^2 * cols).
    - C on a tree instead of a circle: tree DP with take/skip per node.
"""


def can_split(text: str, words: set[str]) -> bool:
    lengths = {len(w) for w in words}
    ok = [True] + [False] * len(text)
    for i in range(1, len(text) + 1):
        ok[i] = any(L <= i and ok[i - L] and text[i - L : i] in words for L in lengths)
    return ok[len(text)]


def best_stretch(profits: list[int]) -> int:
    end = best = profits[0]
    for x in profits[1:]:
        end = max(x, end + x)
        best = max(best, end)
    return best


def _line(values: list[int]) -> int:
    two_back = one_back = 0
    for v in values:
        two_back, one_back = one_back, max(one_back, two_back + v)
    return one_back


def best_haul_circle(values: list[int]) -> int:
    if len(values) <= 1:
        return values[0] if values else 0
    return max(_line(values[1:]), _line(values[:-1]))
