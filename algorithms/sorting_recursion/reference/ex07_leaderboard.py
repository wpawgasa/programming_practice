"""Reference solution — Exercise 7, Leaderboard by hand.  SPOILER.

Pattern: **insertion sort and loop invariants** (course lesson 7).

Approach
    A: an adjacent swap of an out-of-order pair removes exactly one inversion, and
    sorting must remove all of them, so the minimum is the inversion count. Insertion
    sort shifts each element past exactly the larger elements before it: count shifts.
    B: insertion sort on a copy, comparing scores; shift only past *strictly* lower
    scores, so equal scores never pass each other (stability).
    C: insertion sort again. Each element moves at most k places: O(n*k).

Complexity
    A: O(n + inversions) <= O(n^2). B: O(n^2) worst case, O(n) if already ordered.
    C: O(n*k). (A heap of size k+1 gives O(n log k), see exercise 10.)

Edge cases that commonly break submissions
    - A: counting swaps of a different algorithm (selection sort's swaps aren't adjacent).
    - B: using <= in the shift condition: still ordered, but not stable.
    - B: sorting the caller's list in place when the spec says return a new list.

What interviewers look for (junior)
    States the invariant ("a[:i] is sorted at the top of the loop") and connects the
    cost of insertion sort to the number of inversions, not just to n.

Follow-ups
    - Count inversions for n = 10^6: merge sort, O(n log n) (exercise 8).
    - Why do Timsort and introsort switch to insertion sort for small runs?
"""


def count_swaps(scores: list[int]) -> int:
    a, shifts = list(scores), 0
    for i in range(1, len(a)):
        x, j = a[i], i - 1
        while j >= 0 and a[j] > x:
            a[j + 1] = a[j]
            j -= 1
            shifts += 1
        a[j + 1] = x
    return shifts


def by_score(records: list[tuple[str, int]]) -> list[tuple[str, int]]:
    a = list(records)
    for i in range(1, len(a)):
        x, j = a[i], i - 1
        while j >= 0 and a[j][1] < x[1]:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x
    return a


def sort_nearly_sorted(values: list[int], k: int) -> list[int]:
    a = list(values)
    for i in range(1, len(a)):
        x, j = a[i], i - 1
        while j >= 0 and a[j] > x:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x
    return a
