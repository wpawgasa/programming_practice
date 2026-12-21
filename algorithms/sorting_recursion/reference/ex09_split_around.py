"""Reference solution — Exercise 9, Split around a value.  SPOILER.

Pattern: **three-way partition, quickselect** (course lesson 9).

Approach
    A: Dutch national flag. Regions a[:lt] red, a[lt:i] amber, a[i:gt+1] unscanned,
    a[gt+1:] green. Red: swap to lt, advance lt and i. Green: swap to gt, shrink gt,
    re-examine a[i]. Amber: advance i.
    B: quickselect for index n - k in ascending order. Three-way partition around a
    random pivot; if the target index is in the "equal" band, done; otherwise continue
    in the band that contains it. Iterative, on a copy.
    C: quickselect the k-th smallest squared distance, then collect stores strictly
    closer, topped up with stores at exactly that distance.

Complexity
    A: O(n), one pass, O(1) extra. B and C: O(n) expected (n + n/2 + n/4 + ...),
    O(n^2) worst case with astronomically small probability; O(n) extra for the copy.

Edge cases that commonly break submissions
    - A: advancing i after swapping with gt (the incoming value is unscanned).
    - B: a fixed pivot (first element) on sorted input: O(n^2), the perf test hangs.
    - B: a two-way partition on heavy duplicates: also O(n^2). Three-way fixes it.
    - B: modifying the caller's list.
    - C: returning more than k stores when several tie at the boundary distance.

What interviewers look for (junior → senior)
    Knows quickselect is expected O(n) and why (geometric series), mentions the random
    pivot and the worst case, and compares with a size-k heap: O(n log k), but works on
    streams.

Follow-ups
    - Guaranteed O(n): median-of-medians pivot (rarely worth it in practice).
    - Top k from a stream that doesn't fit in memory: size-k heap (exercise 10).
    - Many k-th queries on a static array: sort once, O(n log n) + O(1) per query.
"""

import random


def sort_lights(lights: list[str]) -> list[str]:
    a = lights
    lt, i, gt = 0, 0, len(a) - 1
    while i <= gt:
        if a[i] == "red":
            a[lt], a[i] = a[i], a[lt]
            lt += 1
            i += 1
        elif a[i] == "green":
            a[i], a[gt] = a[gt], a[i]
            gt -= 1
        else:
            i += 1
    return a


def _select(a: list, target: int, key=lambda v: v):
    """Rearranges a so a[target] holds the element of ascending rank `target`."""
    lo, hi = 0, len(a) - 1
    while True:
        pivot = key(a[random.randint(lo, hi)])
        lt, i, gt = lo, lo, hi
        while i <= gt:
            v = key(a[i])
            if v < pivot:
                a[lt], a[i] = a[i], a[lt]
                lt += 1
                i += 1
            elif v > pivot:
                a[i], a[gt] = a[gt], a[i]
                gt -= 1
            else:
                i += 1
        if target < lt:
            hi = lt - 1
        elif target > gt:
            lo = gt + 1
        else:
            return a[target]


def kth_largest(values: list[int], k: int) -> int:
    a = list(values)
    return _select(a, len(a) - k)


def closest_stores(stores: list[tuple[int, int]], k: int) -> list[tuple[int, int]]:
    a = list(stores)

    def dist(p: tuple[int, int]) -> int:
        return p[0] * p[0] + p[1] * p[1]

    _select(a, k - 1, key=dist)  # a[:k] are now the k closest
    return a[:k]
