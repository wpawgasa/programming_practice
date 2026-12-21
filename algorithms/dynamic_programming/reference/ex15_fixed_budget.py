"""Reference solution — Exercise 15, Fixed budget.  SPOILER.

Pattern: **0/1 knapsack** (course lesson 15).

Five parts (one-row versions)
    A  ok[c] = some subset of the items so far sums to c. ok[c] |= ok[c - w].
       base ok[0] = True. order: items outer, c from high to low. answer ok[total / 2].
    B  ways[c] = number of subsets so far summing to c. ways[c] += ways[c - w].
       base ways[0] = 1 (the empty basket). same order. answer ways[budget].
    C  best[i][c] = best value from the first i items with capacity c.
       best[i][c] = max(best[i-1][c], v + best[i-1][c-w] if w <= c). Keep the 2-D table
       so the choices can be recovered by walking back from best[n][W].

Complexity
    O(n * W) time. A, B: O(W) space. C: O(n * W) space for reconstruction.

Edge cases that commonly break submissions
    - Iterating capacity upward in a one-row table: an item gets reused (that's the
      *unbounded* knapsack).
    - B: ways[0] = 0 (then nothing is ever counted).
    - A: forgetting the odd-total shortcut is fine for correctness but wasteful.
    - C: reconstructing from a one-row table (the history is overwritten).

What interviewers look for (junior → senior)
    States the two-number state and *why* one number isn't enough, explains the
    downward loop, and mentions that O(n*W) is pseudo-polynomial (knapsack is NP-hard).

Follow-ups
    - Unlimited copies of each item: same loop, capacity upward.
    - Huge capacity, few items: meet in the middle, O(2^(n/2) * n).
    - Huge weights, small values: DP over value -> minimum weight instead.
"""


def even_split(amounts: list[int]) -> bool:
    total = sum(amounts)
    if total % 2:
        return False
    half = total // 2
    ok = [True] + [False] * half
    for w in amounts:
        for c in range(half, w - 1, -1):
            if ok[c - w]:
                ok[c] = True
    return ok[half]


def count_baskets(prices: list[int], budget: int) -> int:
    ways = [1] + [0] * budget
    for w in prices:
        for c in range(budget, w - 1, -1):
            ways[c] += ways[c - w]
    return ways[budget]


def best_pack(items: list[tuple[int, int]], capacity: int) -> tuple[int, list[int]]:
    n = len(items)
    best = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = items[i - 1]
        row, prev = best[i], best[i - 1]
        for c in range(capacity + 1):
            row[c] = prev[c]
            if w <= c and prev[c - w] + v > row[c]:
                row[c] = prev[c - w] + v
    chosen, c = [], capacity
    for i in range(n, 0, -1):
        if best[i][c] != best[i - 1][c]:
            chosen.append(i - 1)
            c -= items[i - 1][0]
    return best[n][capacity], sorted(chosen)
