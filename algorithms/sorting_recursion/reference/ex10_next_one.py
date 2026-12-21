"""Reference solution — Exercise 10, Always the next one.  SPOILER.

Pattern: **heaps / priority queues** (course lesson 10).

Approach
    A: min-heap of the k largest so far. A new reading replaces the root only if it
    beats it (heapreplace = pop + push in one O(log k) step). Sort the k at the end.
    B: two heaps. `low` is a max-heap (negated) holding the smaller half, `high` a
    min-heap holding the larger half; rebalance so len(low) is len(high) or one more.
    C: sort by start; a min-heap holds the end times of occupied rooms. If the
    earliest-ending room is free by the new start, reuse it, else open one.

Complexity
    A: O(n log k) time, O(k) memory. B: O(log n) per number.
    C: O(n log n) time, O(rooms) heap.

Edge cases that commonly break submissions
    - A: a max-heap of everything (O(n) memory) or sorting the whole stream.
    - B: integer division for the even-count median; forgetting to rebalance both ways.
    - C: treating touching meetings (end == start) as overlapping.

What interviewers look for (junior → senior)
    Explains why "top k largest" uses a *min*-heap, keeps tuples comparable on ties,
    and states the O(n log k) vs O(n log n) difference.

Follow-ups
    - Sliding-window median: two heaps with lazy deletion, or a sorted container.
    - C as a sweep line: +1 at each start, -1 at each end, sort events, track the max.
    - Approximate top-k in a distributed stream: Count-Min sketch + heap.
"""

import heapq
from collections.abc import Iterable


def k_loudest(stream: Iterable[int], k: int) -> list[int]:
    if k <= 0:
        return []
    heap: list[int] = []
    for x in stream:
        if len(heap) < k:
            heapq.heappush(heap, x)
        elif x > heap[0]:
            heapq.heapreplace(heap, x)
    return sorted(heap, reverse=True)


def running_median(stream: Iterable[int]) -> list[float]:
    low: list[int] = []  # max-heap via negatives
    high: list[int] = []
    out: list[float] = []
    for x in stream:
        if not low or x <= -low[0]:
            heapq.heappush(low, -x)
        else:
            heapq.heappush(high, x)
        if len(low) > len(high) + 1:
            heapq.heappush(high, -heapq.heappop(low))
        elif len(high) > len(low):
            heapq.heappush(low, -heapq.heappop(high))
        if len(low) > len(high):
            out.append(-low[0])
        else:
            out.append((-low[0] + high[0]) / 2)
    return out


def min_rooms(meetings: list[tuple[int, int]]) -> int:
    ends: list[int] = []
    for start, end in sorted(meetings):
        if ends and ends[0] <= start:
            heapq.heapreplace(ends, end)
        else:
            heapq.heappush(ends, end)
    return len(ends)
