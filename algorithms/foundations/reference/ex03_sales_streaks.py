"""Reference solution — Exercise 3, Sales streaks.  SPOILER.

Pattern: **sliding window over a monotone condition** (course lesson 3).

Approach
    A ("shortest valid"): add sales[right] to a running total; while the total still
    reaches the quota, record the length and drop sales[left]. Valid only because
    sales are non-negative: growing a window never lowers its total.
    B ("longest valid"): count zeros in the window; while there are more than k, drop
    from the left. The window is then valid; record its length.
    C ("shortest valid" with counts): need[ch] tracks how many more of each character
    the window requires (negative = surplus); `missing` counts required characters not
    yet covered. Expand right; while missing == 0, record and shrink.

Complexity
    O(n) time for all three: each index enters the window once and leaves at most
    once. Space O(1) for A and B, O(alphabet) for C.

Edge cases that commonly break submissions
    - A with negative numbers: the window logic is wrong (use prefix sums + a sorted
      structure or a monotonic deque instead). The spec rules them out here.
    - B: recording the length before shrinking (counts an invalid window).
    - C: forgetting repeats ("aa" needs two a's), or not preferring the leftmost
      answer on ties (use a strict < when recording).

What interviewers look for (junior → senior)
    Names the monotone property out loud, and explains why a nested `while` inside the
    `for` is still O(n) (amortised: left only moves forward).

Follow-ups
    - Sales can be negative in A: prefix sums + monotonic deque, O(n).
    - B with a stream and limited memory: the window itself is all the state you need.
    - C over a stream of events instead of a string: identical, with a dict of counts.
"""

from collections import Counter


def shortest_quota(sales: list[int], quota: int) -> int:
    best = len(sales) + 1
    total = left = 0
    for right, x in enumerate(sales):
        total += x
        while total >= quota and left <= right:
            best = min(best, right - left + 1)
            total -= sales[left]
            left += 1
    return 0 if best > len(sales) else best


def longest_with_k_bad(days: list[int], k: int) -> int:
    left = zeros = best = 0
    for right, d in enumerate(days):
        zeros += d == 0
        while zeros > k:
            zeros -= days[left] == 0
            left += 1
        best = max(best, right - left + 1)
    return best


def smallest_cover(text: str, required: str) -> str:
    if not required:
        return ""
    need = Counter(required)
    missing = len(required)
    best_lo, best_len = 0, len(text) + 1
    left = 0
    for right, ch in enumerate(text):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1
        while missing == 0:
            if right - left + 1 < best_len:
                best_lo, best_len = left, right - left + 1
            out = text[left]
            need[out] += 1
            if need[out] > 0:
                missing += 1
            left += 1
    return "" if best_len > len(text) else text[best_lo : best_lo + best_len]
