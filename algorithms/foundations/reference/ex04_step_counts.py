"""Reference solution — Exercise 4, Step-count questions.  SPOILER.

Pattern: **prefix sums, alone and with a hash map** (course lesson 4).

Approach
    A: build P once (P[0] = 0, P[i+1] = P[i] + a[i]); each query is P[r+1] - P[l].
    B: +1 / -1 scoring turns "balanced" into "sums to 0", i.e. P[r+1] == P[l]. Keep
    the first index of each prefix value; the longest balanced stretch ending at i
    starts right after first[prefix].
    C: sum(a[l..r]) % m == 0  <=>  P[r+1] % m == P[l] % m. Count remainders seen so
    far (remainder 0 once, for the empty prefix); each earlier equal remainder bounds
    one divisible stretch ending here.

Complexity
    A: O(n + q). B and C: O(n) time, O(n) / O(m) space.

Edge cases that commonly break submissions
    - Off-by-one: P[r] - P[l] misses a[r]. The leading 0 in P is what makes l = 0 work.
    - B: overwriting first[prefix] (gives the *shortest* stretch, not the longest), or
      forgetting first[0] = 0 (misses stretches starting at day 0).
    - C: in languages where % can be negative (C++, Java), normalise with ((x % m) + m) % m.

What interviewers look for (junior → senior)
    Rewrites the range condition in terms of two prefixes, then recognises the
    "have I seen this prefix before?" hash-map question from two-sum.

Follow-ups
    - Values change between queries: Fenwick tree or segment tree, O(log n) each.
    - 2-D grid of counts, rectangle queries: 2-D prefix sums.
    - Many range *updates* then one read: difference array.
"""


def range_totals(steps: list[int], queries: list[tuple[int, int]]) -> list[int]:
    prefix = [0]
    for s in steps:
        prefix.append(prefix[-1] + s)
    return [prefix[r + 1] - prefix[lo] for lo, r in queries]


def longest_balanced(events: list[str]) -> int:
    first = {0: 0}
    prefix = best = 0
    for i, e in enumerate(events, 1):
        prefix += 1 if e == "up" else -1
        if prefix in first:
            best = max(best, i - first[prefix])
        else:
            first[prefix] = i
    return best


def count_divisible(amounts: list[int], m: int) -> int:
    seen = [0] * m
    seen[0] = 1
    prefix = count = 0
    for x in amounts:
        prefix = (prefix + x) % m
        count += seen[prefix]
        seen[prefix] += 1
    return count
