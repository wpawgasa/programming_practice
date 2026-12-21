"""Reference solution — Exercise 6, Nested folders.  SPOILER.

Pattern: **recursion (and replacing it with an explicit stack)** (course lesson 6).

Approach
    A: base case: a number is appended to the output. Recursive case: flatten each
    item in order into the *same* output list.
    B: x^n = half * half (* x if n is odd), with half = x^(n // 2) computed once.
    C: the recursion would be 100 000 frames deep, so keep a stack of (folder, depth)
    and track the maximum depth; each folder is pushed once.

Complexity
    A: O(total items) time, O(depth) stack.
    B: O(log n) multiplications (at most 2 per level), O(log n) stack depth.
    C: O(total items) time and stack memory, no recursion.

Edge cases that commonly break submissions
    - A: a mutable default argument (def flatten(x, out=[])) leaks results between
      calls; returning new lists and concatenating at each level is O(n * depth).
    - B: calling fast_pow(x, n // 2) twice per level: back to O(n) multiplications.
    - B: starting the result at x instead of 1 breaks n = 0.
    - C: recursion -> RecursionError; sys.setrecursionlimit can crash the interpreter.

What interviewers look for (junior)
    States the base case first, trusts the recursive call, and can say how deep the
    recursion goes and what that costs in memory.

Follow-ups
    - Fibonacci in O(log n): fast_pow on the 2x2 matrix [[1, 1], [1, 0]].
    - Modular exponentiation: reduce mod m after every multiplication (pow(x, n, m)).
    - Flatten lazily for a huge folder: a generator with an explicit stack of iterators.
"""

Folder = list


def flatten(folder: Folder, out: list[int] | None = None) -> list[int]:
    if out is None:
        out = []
    for item in folder:
        if isinstance(item, int):
            out.append(item)
        else:
            flatten(item, out)
    return out


def fast_pow(x, n: int):
    if n == 0:
        return 1
    half = fast_pow(x, n // 2)
    sq = half * half
    return sq * x if n % 2 else sq


def deepest(folder: Folder) -> int:
    best, stack = 0, [(folder, 1)]
    while stack:
        current, depth = stack.pop()
        best = max(best, depth)
        for item in current:
            if isinstance(item, list):
                stack.append((item, depth + 1))
    return best
