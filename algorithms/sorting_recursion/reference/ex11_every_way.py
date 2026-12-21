"""Reference solution — Exercise 11, Every way to choose.  SPOILER.

Pattern: **backtracking: choose, explore, un-choose** (course lesson 11).

Approach
    A: sort; recurse with (start index, amount left). Try each later index once per
    depth, skipping a price equal to the previous one at the same depth (duplicate
    branch) and breaking when a price exceeds what's left (sorted, so all later ones do).
    B: recurse over positions with a Counter of remaining letters; at each position try
    each distinct letter with count > 0. Equal letters can't produce the same string twice.
    C: DFS from each matching start cell; mark the cell visited, try 4 neighbours for
    the next letter, unmark on return.

Complexity
    A: exponential in the worst case, but pruning makes [1]*30 a single path.
    B: O(n * number of distinct results).
    C: O(R * C * 3^L) worst case for a word of length L (3 = directions except back).

Edge cases that commonly break submissions
    - Appending `path` instead of `path[:]`: every result ends up empty.
    - A: deduplicating at the end with a set: correct but explores 2^30 branches on [1]*30.
    - B: generating all n! permutations then deduplicating: 10! work for "aaaaaaaaab".
    - C: forgetting to unmark the cell after exploring, so later starts see it as used.
    - C: no early pruning: an impossible word on a uniform board explodes.

What interviewers look for (junior → senior)
    Can draw the decision tree, name the pruning rule, and estimate the tree size.

Follow-ups
    - Many words on one board (C): put the words in a trie and walk it during the DFS.
    - Count solutions only (A): DP over (index, amount) instead of listing them.
    - Very large search with constraints: hand it to a SAT / CP solver.
"""

from collections import Counter


def exact_orders(prices: list[int], target: int) -> list[list[int]]:
    prices = sorted(prices)
    out: list[list[int]] = []
    path: list[int] = []

    def go(start: int, left: int) -> None:
        if left == 0:
            out.append(path[:])
            return
        for i in range(start, len(prices)):
            if i > start and prices[i] == prices[i - 1]:
                continue
            if prices[i] > left:
                break
            path.append(prices[i])
            go(i + 1, left - prices[i])
            path.pop()

    go(0, target)
    return out


def seatings(guests: str) -> list[str]:
    left = Counter(guests)
    path: list[str] = []
    out: list[str] = []

    def go() -> None:
        if len(path) == len(guests):
            out.append("".join(path))
            return
        for ch in sorted(left):
            if left[ch]:
                left[ch] -= 1
                path.append(ch)
                go()
                path.pop()
                left[ch] += 1

    go()
    return out


def find_word(board: list[str], word: str) -> bool:
    if not word:
        return True
    rows, cols = len(board), len(board[0]) if board else 0
    used: set[tuple[int, int]] = set()

    def go(r: int, c: int, k: int) -> bool:
        if board[r][c] != word[k] or (r, c) in used:
            return False
        if k == len(word) - 1:
            return True
        used.add((r, c))
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and go(nr, nc, k + 1):
                used.discard((r, c))
                return True
        used.discard((r, c))
        return False

    if Counter(word) - Counter("".join(board)):
        return False  # some letter is missing entirely: prune the whole search
    return any(go(r, c, 0) for r in range(rows) for c in range(cols))
