"""Reference solution — Exercise 2, Recent requests limiter.  SPOILER.

Pattern: **queue** (sliding window with a deque).

Approach
    Keep the timestamps of allowed requests in a deque, oldest on the left.
    Because timestamps never go backwards, the oldest one is always the next to
    expire. On each call, pop from the left while the oldest timestamp is
    ``<= t - window_ms``; what's left is exactly the set of requests inside the
    window. Allow if there are fewer than ``limit`` of them.

Complexity
    O(1) amortized per call: each timestamp is appended once and popped at most
    once. Space O(limit): at most ``limit`` timestamps are ever stored.
    Weaker approaches: scanning a list of all past requests is O(n) per call;
    ``list.pop(0)`` is O(limit) per expiry.

Edge cases that commonly break submissions
    - Off-by-one at the window edge (``<`` vs ``<=`` when expiring).
    - Remembering rejected requests too.
    - Never removing anything (memory grows forever, counting becomes O(n)).

What interviewers look for (junior)
    Uses a deque (not list.pop(0)), explains why each item is touched at most twice.

Follow-ups
    - Many clients: a dict of client_id -> deque. Discuss memory for idle clients
      (evict deques that become empty).
    - Fixed memory per client regardless of limit: a "sliding window counter"
      (two fixed buckets, weighted) or a token bucket. Both trade exactness for O(1)
      memory.
    - Out-of-order timestamps: the deque invariant breaks; you'd need a sorted
      structure (bisect into a sorted list, or a heap of expiries).
"""

from collections import deque


class RateLimiter:
    def __init__(self, limit: int, window_ms: int) -> None:
        if limit < 1 or window_ms < 1:
            raise ValueError("limit and window_ms must both be >= 1")
        self.limit = limit
        self.window_ms = window_ms
        self._accepted: deque[int] = deque()

    def allow(self, t: int) -> bool:
        cutoff = t - self.window_ms
        while self._accepted and self._accepted[0] <= cutoff:
            self._accepted.popleft()
        if len(self._accepted) < self.limit:
            self._accepted.append(t)
            return True
        return False
