"""Reference solution — Exercise 3, Repeated order IDs.  SPOILER.

Pattern: **hash table** (set for membership, dict for counting).

Approach
    Part A: keep a set of IDs seen so far. The first ID already in the set is the
    earliest repeat; return immediately (no need to read the rest of the stream).
    Part B: count every ID in a dict. A dict remembers insertion order, i.e. the
    order of first appearance, so one more walk over the dict finds the first ID
    with count 1.

Complexity
    A: O(n) time on average, O(n) space. B: O(n) time, O(u) space (u = distinct IDs).
    The nested-loop approach ("compare each ID with every earlier one") is O(n^2):
    10^12 comparisons for a million IDs.

Edge cases that commonly break submissions
    - Calling len() or indexing the input (fails on generators).
    - Returning the first ID that *has* a duplicate somewhere (A7 in the example)
      instead of the earliest *second occurrence* (B2).
    - Part B: iterating a set to find the answer (sets have no reliable order).
    - Lower-casing IDs when the spec says case-sensitive.

What interviewers look for (junior)
    Reaches for a set immediately, states "O(1) average lookup, O(n) extra memory",
    and returns early in Part A.

Follow-ups
    - Memory is limited and a few false alarms are OK: a Bloom filter.
    - The stream is unbounded and duplicates only matter within 24 hours: keep a
      dict of id -> last_seen time plus a deque of (time, id) to expire old entries.
    - Input is a file you may re-read and memory is tiny: external sort, then scan
      adjacent pairs.
"""

from collections.abc import Iterable


def first_repeat(order_ids: Iterable[str]) -> str | None:
    seen: set[str] = set()
    for oid in order_ids:
        if oid in seen:
            return oid
        seen.add(oid)
    return None


def first_unique(order_ids: Iterable[str]) -> str | None:
    counts: dict[str, int] = {}
    for oid in order_ids:
        counts[oid] = counts.get(oid, 0) + 1
    for oid, count in counts.items():  # insertion order = first-appearance order
        if count == 1:
            return oid
    return None
