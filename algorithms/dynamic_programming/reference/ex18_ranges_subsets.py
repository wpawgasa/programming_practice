"""Reference solution — Exercise 18, Ranges and subsets.  SPOILER.

Pattern: **interval DP and bitmask DP** (course lesson 18).

Five parts
    A  L[i][j] = longest palindromic subsequence of text[i..j]. equal ends:
       L[i+1][j-1] + 2 (2 if they're adjacent); else max(L[i+1][j], L[i][j-1]).
       base L[i][i] = 1. order: by interval length (or i descending, j ascending).
    B  dp[mask] = cheapest assignment of the tasks in mask to people 0..popcount-1.
       dp[mask | 1<<t] = min(..., dp[mask] + cost[p][t]) for free t, p = popcount(mask).
       base dp[0] = 0. order: increasing mask. answer dp[all].
    C  points = [0] + sorted(cuts) + [length]. dp[i][j] = cheapest way to make all cuts
       strictly between points i and j. dp[i][j] = (points[j] - points[i]) +
       min over i < k < j of dp[i][k] + dp[k][j]; 0 when j == i + 1. order: by length.

Complexity
    A: O(n^2). B: O(2^n * n) time, O(2^n) space. C: O(m^3) for m cuts.

Edge cases that commonly break submissions
    - Filling interval tables row by row from the top: reads cells not yet computed.
    - A: length-2 intervals with equal ends (L[i+1][j-1] is an "empty" interval: 0).
    - B: storing the person index in the state too (n times more states for nothing).
    - C: forgetting to add the endpoints 0 and length; unsorted cuts.

What interviewers look for (senior)
    Recognises "split a range at a point" (interval DP) and "which items are used"
    (bitmask DP), and checks feasibility from n: 2^15 * 15 is fine, 2^30 is not.

Follow-ups
    - A: the minimum insertions to make text a palindrome = len(text) - L[0][n-1].
    - B for n = 100: the Hungarian algorithm, O(n^3).
    - C: Knuth's optimisation brings this family down to O(m^2).
"""


def longest_pal_subseq(text: str) -> int:
    n = len(text)
    if n == 0:
        return 0
    L = [[0] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        L[i][i] = 1
        for j in range(i + 1, n):
            if text[i] == text[j]:
                L[i][j] = L[i + 1][j - 1] + 2
            else:
                L[i][j] = max(L[i + 1][j], L[i][j - 1])
    return L[0][n - 1]


def assign(cost: list[list[int]]) -> int:
    n = len(cost)
    INF = float("inf")
    dp = [INF] * (1 << n)
    dp[0] = 0
    for mask in range(1 << n):
        if dp[mask] == INF:
            continue
        p = mask.bit_count()
        if p == n:
            continue
        for t in range(n):
            if not mask >> t & 1:
                nxt = mask | 1 << t
                cand = dp[mask] + cost[p][t]
                if cand < dp[nxt]:
                    dp[nxt] = cand
    return dp[(1 << n) - 1]


def min_cut_cost(length: int, cuts: list[int]) -> int:
    pts = [0] + sorted(cuts) + [length]
    m = len(pts)
    dp = [[0] * m for _ in range(m)]
    for span in range(2, m):
        for i in range(m - span):
            j = i + span
            dp[i][j] = pts[j] - pts[i] + min(dp[i][k] + dp[k][j] for k in range(i + 1, j))
    return dp[0][m - 1]
