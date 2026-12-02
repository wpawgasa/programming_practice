"""Reference solution — Exercise 5, Merge delivery logs.  SPOILER.

Pattern: **heap** (k-way merge).

Approach
    The next output line is always the smallest of the k logs' current first
    lines. Keep exactly one entry per non-empty log in a min-heap, keyed by
    (timestamp, log_index). Pop the smallest, yield it, and push the next entry
    from that same log. Because each log has at most one entry in the heap, the
    pair (timestamp, log_index) is unique, so ties resolve by log order and the
    message is never compared. Pushing a log's next entry only after its current
    one is popped keeps each log's own order.
    Writing it as a generator makes it lazy: it reads one entry ahead per log.

Complexity
    O(N log k) time, O(k) extra memory.
    Concatenate-and-sort is O(N log N) time and O(N) memory, and can't stream.
    Scanning all k heads for the minimum each time is O(N * k).

Edge cases that commonly break submissions
    - Pushing (timestamp, message): equal timestamps then compare messages, which
      breaks the tie rule (and raises TypeError for non-comparable messages).
    - Reading whole logs with list(log) (not lazy, O(N) memory).
    - Empty logs: calling next() without a default raises StopIteration.
    - Building the heap with k separate pushes is fine (O(k log k)); heapify is O(k).

What interviewers look for (junior)
    Recognises "smallest of k, repeatedly" as a heap, explains the tie-breaker,
    states O(N log k).

Follow-ups
    - In production: heapq.merge(*logs, key=lambda e: e[0]) does exactly this.
    - Logs on k machines: same idea, with network buffers per log.
    - Only the latest m entries are needed: a bounded deque on the output, or a
      heap of size m.
"""

import heapq
from collections.abc import Iterable, Iterator


def merge_logs(logs: list[Iterable[tuple[int, str]]]) -> Iterator[tuple[int, str]]:
    iterators = [iter(log) for log in logs]
    heap: list[tuple[int, int, str]] = []
    for idx, it in enumerate(iterators):
        first = next(it, None)
        if first is not None:
            heap.append((first[0], idx, first[1]))
    heapq.heapify(heap)

    while heap:
        ts, idx, msg = heapq.heappop(heap)
        yield ts, msg
        nxt = next(iterators[idx], None)
        if nxt is not None:
            heapq.heappush(heap, (nxt[0], idx, nxt[1]))
