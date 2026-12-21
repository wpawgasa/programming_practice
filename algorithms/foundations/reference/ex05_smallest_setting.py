"""Reference solution — Exercise 5, Smallest setting that works.  SPOILER.

Pattern: **binary search on the answer** (course lesson 5).

Approach
    One template: the answer is the first value where a monotone yes/no test flips.
    A: first r with r*r > n, minus one. Search [0, n + 1].
    B: test(s) = sum(ceil(p / s)) <= hours. Search [1, max(jobs)]: at max(jobs) every
    job takes one hour, and hours >= len(jobs).
    C: test(d) = "a greedy left-to-right placement fits k routers with gaps >= d".
    Feasible values form a prefix (if gap d works, any smaller gap works), so find the
    first infeasible d and subtract one. Greedy is optimal for the test: putting each
    router as far left as allowed never leaves less room for the rest.

Complexity
    A: O(log n), about 60 iterations at 10^18.
    B: O(n log M), M = max pages. C: O(n log n) to sort + O(n log D), D = span.

Edge cases that commonly break submissions
    - Infinite loops from `lo = mid` with floor division.
    - B: float division for the ceiling (precision at 10^9); use (p + s - 1) // s.
    - C: forgetting to sort; searching d from 0 (d = 0 is always feasible and fine as
      a lower bound, but a test that divides by d will crash).
    - Bounds that exclude the answer (hi too small).

What interviewers look for (junior → senior)
    Spots that the *answer space* is ordered even though the input isn't, writes the
    feasibility test as its own function, and justifies the test's correctness.

Follow-ups
    - Real-valued answers: loop a fixed number of times instead of `while lo < hi`.
    - Split an array into k parts minimising the largest part sum: same shape as B.
    - Many queries with different k in C: precompute? (Hard; binary search per query.)
"""


def isqrt(n: int) -> int:
    lo, hi = 0, n + 1  # first r with r*r > n lies in [lo, hi]
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * mid <= n:
            lo = mid + 1
        else:
            hi = mid
    return lo - 1


def min_speed(jobs: list[int], hours: int) -> int:
    def needed(s: int) -> int:
        return sum((p + s - 1) // s for p in jobs)

    lo, hi = 1, max(jobs)
    while lo < hi:
        mid = (lo + hi) // 2
        if needed(mid) <= hours:
            hi = mid
        else:
            lo = mid + 1
    return lo


def widest_spacing(positions: list[int], k: int) -> int:
    pos = sorted(positions)

    def fits(d: int) -> bool:
        count, last = 1, pos[0]
        for p in pos[1:]:
            if p - last >= d:
                count, last = count + 1, p
                if count == k:
                    return True
        return count >= k

    lo, hi = 1, (pos[-1] - pos[0]) // (k - 1) + 1  # first infeasible d lies in [lo, hi]
    while lo < hi:
        mid = (lo + hi) // 2
        if fits(mid):
            lo = mid + 1
        else:
            hi = mid
    return lo - 1
