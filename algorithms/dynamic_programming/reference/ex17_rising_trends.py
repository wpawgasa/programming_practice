"""Reference solution — Exercise 17, Rising trends.  SPOILER.

Pattern: **longest increasing subsequence** (course lesson 17).

Approach
    A: sort by (width ascending, height descending), then LIS on heights with the
    tails array: tails[k] = smallest height ending a chain of length k + 1; tails stays
    sorted, so each box is placed with bisect_left. The descending tie-break stops two
    equal-width boxes from both joining a chain.
    B: O(n^2) DP. best[i] = values[i] + max(best[j] : j < i, values[j] < values[i]).
    The tails trick tracks lengths, not sums, so it doesn't apply.
    C: tails plus tail_idx (index of each tail) and prev[i] (the index that element i
    extends when placed). Walk prev back from the last tail.

Complexity
    A, C: O(n log n). B: O(n^2) (O(n log n) with a Fenwick tree keyed by value rank).

Edge cases that commonly break submissions
    - A: sorting equal widths by ascending height: (1,1) and (1,2) chain illegally.
    - A, C: bisect_right instead of bisect_left gives non-decreasing, not strictly increasing.
    - C: returning `tails` (it mixes different subsequences).
    - B: initialising best[i] to 0 instead of values[i].

What interviewers look for (senior)
    Knows the O(n^2) DP cold, derives the tails invariant, and recognises the 2-D
    reduction with the tie-break trick.

Follow-ups
    - Count the number of LIS: O(n^2) DP with counts, or Fenwick tree of (length, count).
    - Minimum number of decreasing sequences covering the array = LIS length (Dilworth).
    - Longest non-decreasing: bisect_right.
"""

from bisect import bisect_left


def max_nesting(boxes: list[tuple[int, int]]) -> int:
    tails: list[int] = []
    for _, h in sorted(boxes, key=lambda b: (b[0], -b[1])):
        k = bisect_left(tails, h)
        if k == len(tails):
            tails.append(h)
        else:
            tails[k] = h
    return len(tails)


def best_rising_sum(values: list[int]) -> int:
    best = list(values)
    for i in range(len(values)):
        for j in range(i):
            if values[j] < values[i] and best[j] + values[i] > best[i]:
                best[i] = best[j] + values[i]
    return max(best, default=0)


def longest_rise(values: list[int]) -> list[int]:
    tails: list[int] = []
    tail_idx: list[int] = []
    prev = [-1] * len(values)
    for i, x in enumerate(values):
        k = bisect_left(tails, x)
        if k == len(tails):
            tails.append(x)
            tail_idx.append(i)
        else:
            tails[k] = x
            tail_idx[k] = i
        prev[i] = tail_idx[k - 1] if k else -1
    out = []
    i = tail_idx[-1] if tail_idx else -1
    while i != -1:
        out.append(values[i])
        i = prev[i]
    return out[::-1]
