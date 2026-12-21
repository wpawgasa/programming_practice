"""Reference solution — Exercise 2, Sorted sensor readings.  SPOILER.

Pattern: **two pointers on sorted data** (course lesson 2).

Approach
    A: the largest square is always at one of the two ends (largest |value|), so fill
    the output from the right, each time taking the bigger end and moving that pointer.
    B: if a[lo] + a[hi] <= budget, a[lo] also fits with every index in (lo, hi]
    because those are <= a[hi]: count hi - lo pairs at once, then advance lo.
    Otherwise a[hi] is too expensive with anything left: move hi.
    C: fix a[i], then run B-style pointers on the suffix to find -a[i]. Skip repeated
    values for i, and after each match move lo and hi past their duplicates.

Complexity
    A and B: O(n) time, O(1) extra (plus the output for A). C: O(n^2) time.

Edge cases that commonly break submissions
    - A: comparing values instead of absolute values.
    - B: counting one pair per step (O(n^2) behaviour when everything fits).
    - C: duplicate triples (skip equal a[i]; skip equal a[lo]/a[hi] after a match),
      or skipping too eagerly so (-1, -1, 2) is lost.

What interviewers look for (junior → senior)
    Explains *why* a pointer move can't skip an answer ("a[hi] is the largest value
    left, and even it isn't enough"). For C, states O(n^2) and argues it's optimal
    enough (the 3SUM problem has no known substantially faster algorithm).

Follow-ups
    - Unsorted input for B: sort first, O(n log n).
    - "At most budget" -> "exactly budget": count runs of equal values carefully.
    - k numbers summing to target: recursion down to the two-pointer base case, O(n^(k-1)).
"""


def sorted_squares(readings: list[int]) -> list[int]:
    out = [0] * len(readings)
    lo, hi = 0, len(readings) - 1
    for pos in range(len(readings) - 1, -1, -1):
        if abs(readings[lo]) > abs(readings[hi]):
            out[pos] = readings[lo] * readings[lo]
            lo += 1
        else:
            out[pos] = readings[hi] * readings[hi]
            hi -= 1
    return out


def count_pairs_within(prices: list[int], budget: int) -> int:
    lo, hi, count = 0, len(prices) - 1, 0
    while lo < hi:
        if prices[lo] + prices[hi] <= budget:
            count += hi - lo
            lo += 1
        else:
            hi -= 1
    return count


def zero_sum_triples(values: list[int]) -> list[tuple[int, int, int]]:
    a, out = values, []
    for i in range(len(a) - 2):
        if i and a[i] == a[i - 1]:
            continue
        lo, hi = i + 1, len(a) - 1
        while lo < hi:
            s = a[i] + a[lo] + a[hi]
            if s < 0:
                lo += 1
            elif s > 0:
                hi -= 1
            else:
                out.append((a[i], a[lo], a[hi]))
                lo += 1
                hi -= 1
                while lo < hi and a[lo] == a[lo - 1]:
                    lo += 1
                while lo < hi and a[hi] == a[hi + 1]:
                    hi -= 1
    return out
