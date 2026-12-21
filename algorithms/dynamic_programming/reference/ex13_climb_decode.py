"""Reference solution — Exercise 13, Climbing and decoding.  SPOILER.

Pattern: **1-D DP: "the last move was one of a few options"** (course lesson 13).

Five parts
    A  state: best[i] = cheapest cost to stand on step i (toll paid); the top is step n
       with toll 0. transition: tolls[i] + min(best[i-1], best[i-2]); base: the ground
       (steps -1 and -2) costs 0; order: i increasing; answer: best[n].
    B  state: count[i] = decodings of digits[:i]. transition: + count[i-1] if the last
       digit is 1-9; + count[i-2] if the last two digits form 10-26. base: count[0] = 1.
    C  state needs the last move: end1[i], end2[i] = ways to reach i ending in a 1- or
       2-step. end1[i] = end1[i-1] + end2[i-1]; end2[i] = end1[i-2], plus 1 at i = 2
       (the climb that is a single 2-step). answer: end1[n] + end2[n] (1 when n = 0).

Complexity
    O(n) time; O(1) space with rolling variables (A, C), O(n) for B as written.

Edge cases that commonly break submissions
    - A: making the top cost tolls[-1], or forgetting you can skip step 0.
    - B: "0" alone, "06", "100", and the empty string (1 way, by convention).
    - B: int(digits[i-2:i]) for "05" is 5, which is in 1..26 but is not a valid piece.
    - C: keeping only the step number: two climbs at the same step can have different
      futures, so the state must remember the last move.

What interviewers look for (junior)
    Writes the recurrence from "what was the last move?", states base cases before the
    loop, and shrinks memory to two variables when only two previous states are needed.

Follow-ups
    - B with '*' wildcards meaning any digit 1-9: more cases in the same transition.
    - Steps of size 1..k: O(n*k), or O(n) with a sliding window sum.
    - Answers modulo 10^9 + 7 for languages with fixed-width integers.
"""


def cheapest_climb(tolls: list[int]) -> int:
    two_back = one_back = 0  # the ground, before step 0
    for t in tolls + [0]:  # the top is a free final step
        two_back, one_back = one_back, t + min(two_back, one_back)
    return one_back


def decodings(digits: str) -> int:
    n = len(digits)
    count = [1] + [0] * n
    for i in range(1, n + 1):
        if digits[i - 1] != "0":
            count[i] += count[i - 1]
        if i >= 2 and digits[i - 2] != "0" and int(digits[i - 2 : i]) <= 26:
            count[i] += count[i - 2]
    return count[n]


def climbs_without_double_twos(n: int) -> int:
    if n == 0:
        return 1
    end1 = [0] * (n + 1)
    end2 = [0] * (n + 1)
    for i in range(1, n + 1):
        end1[i] = end1[i - 1] + end2[i - 1] + (1 if i == 1 else 0)
        if i == 2:
            end2[i] = 1
        elif i > 2:
            end2[i] = end1[i - 2]
    return end1[n] + end2[n]
