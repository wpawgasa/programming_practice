"""Reference solution — Exercise 8, Rankings and calendars.  SPOILER.

Pattern: **merge sort / divide and conquer, and the merge step** (course lesson 8).

Approach
    A: merge sort that also returns the inversion count. Inversions = left-internal +
    right-internal + cross. During the merge, taking right[j] before the remaining
    len(left) - i left elements means right[j] is smaller than all of them: add that.
    B: one pointer per list; record (max start, min end) when non-empty; advance the
    slot that ends first, since it can't overlap anything later in the other list.
    C: same recursion. Before merging, count cross pairs left[i] > 2 * right[j] with a
    separate pointer j that only moves forward as i increases (both halves sorted).

Complexity
    A and C: O(n log n) time, O(n) extra space. B: O(n + m).

Edge cases that commonly break submissions
    - A: counting 1 instead of len(left) - i per cross pair: undercounts.
    - A: using <= vs < wrongly: equal values are not inversions.
    - B: advancing both pointers after an overlap: misses later overlaps of a long slot.
    - C: trying to count inside the merge loop: the "> 2x" order doesn't match the
      merge order, so counts are wrong.

What interviewers look for (junior → senior)
    Explains the three-way split of inversions, and that the combine step stays O(n),
    which is what keeps the recurrence T(n) = 2T(n/2) + O(n) = O(n log n).

Follow-ups
    - Inversions with a Fenwick tree over value ranks, also O(n log n).
    - B for k calendars: repeatedly intersect, or sweep all endpoints with a counter.
    - External sorting: merge sorted runs from disk with a heap (data_structures ex05).
"""


def _merge(left: list[int], right: list[int]) -> tuple[list[int], int]:
    out, i, j, cross = [], 0, 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
            cross += len(left) - i
    out.extend(left[i:])
    out.extend(right[j:])
    return out, cross


def sort_and_count(ranking: list[int]) -> tuple[list[int], int]:
    if len(ranking) <= 1:
        return list(ranking), 0
    mid = len(ranking) // 2
    left, x = sort_and_count(ranking[:mid])
    right, y = sort_and_count(ranking[mid:])
    merged, cross = _merge(left, right)
    return merged, x + y + cross


def common_free(a: list[tuple[int, int]], b: list[tuple[int, int]]) -> list[tuple[int, int]]:
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        start = max(a[i][0], b[j][0])
        end = min(a[i][1], b[j][1])
        if start < end:
            out.append((start, end))
        if a[i][1] < b[j][1]:
            i += 1
        else:
            j += 1
    return out


def count_big_drops(values: list[int]) -> int:
    def solve(a: list[int]) -> tuple[list[int], int]:
        if len(a) <= 1:
            return list(a), 0
        mid = len(a) // 2
        left, x = solve(a[:mid])
        right, y = solve(a[mid:])
        cross, j = 0, 0
        for v in left:  # left ascending, so the qualifying prefix of right only grows
            while j < len(right) and v > 2 * right[j]:
                j += 1
            cross += j
        merged, _ = _merge(left, right)
        return merged, x + y + cross

    return solve(values)[1]
