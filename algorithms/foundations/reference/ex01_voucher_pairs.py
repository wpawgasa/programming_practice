"""Reference solution — Exercise 1, Voucher pairs.  SPOILER.

Pattern: **hash map instead of a nested search** (course lesson 1).

Approach
    A: walk once with a dict value -> index of everything seen so far. For amount x
    the only possible partner is target - x; if it's already in the dict, done.
    Insert x *after* the lookup so an order can't pair with itself.
    B: count values with a Counter. For k > 0 every copy of x pairs with every copy
    of x + k (looking only "upward" counts each pair once). For k == 0, c copies of
    one value make c*(c-1)/2 pairs.

Complexity
    A: O(n) time on average, O(n) space. B: O(n) time, O(u) space (u distinct values).
    Brute force for both is O(n^2): 2*10^10 pair checks at n = 2*10^5.

Edge cases that commonly break submissions
    - Inserting before looking up: [3] with target 6 "finds" (0, 0).
    - Returning values instead of positions.
    - Part B with k == 0 using the k > 0 formula: counts each value with itself.
    - Part B counting both (x, x+k) and (x+k, x): every pair twice.

What interviewers look for (junior)
    States the O(n^2) brute force first, then "trade memory for time with a hash
    map", and says "O(1) expected" rather than O(1).

Follow-ups
    - The list is sorted and memory is tight: two pointers, O(1) extra (exercise 2).
    - Return all pairs: the output itself can be O(n^2) ([x]*n with target 2x).
    - Three orders adding to the target: sort, fix one, two-pointer the rest, O(n^2).
"""

from collections import Counter


def pair_with_total(amounts: list[int], target: int) -> tuple[int, int] | None:
    seen: dict[int, int] = {}
    for i, x in enumerate(amounts):
        j = seen.get(target - x)
        if j is not None:
            return (j, i)
        seen[x] = i
    return None


def count_pairs_with_gap(values: list[int], k: int) -> int:
    counts = Counter(values)
    if k == 0:
        return sum(c * (c - 1) // 2 for c in counts.values())
    return sum(c * counts.get(x + k, 0) for x, c in counts.items())
