"""Reference solution — Exercise 16, Comparing texts.  SPOILER.

Pattern: **two-sequence DP over prefixes** (course lesson 16).

Five parts
    A  L[i][j] = LCS length of a[:i], b[:j]. match: L[i-1][j-1] + 1; else
       max(L[i-1][j], L[i][j-1]). Answer: len(a) + len(b) - L[m][n] (every LCS
       character is written once instead of twice; nothing else can be shared).
    B  S[i][j] = longest common substring ending exactly at a[i-1], b[j-1].
       match: S[i-1][j-1] + 1; else 0. Answer: max over all cells.
    C  D[i][j] = edit distance of a[:i], b[:j]. match: D[i-1][j-1]; else
       1 + min(substitute D[i-1][j-1], delete D[i-1][j], insert D[i][j-1]).

Complexity
    O(m * n) time, O(min(m, n)) space with two rolling rows. C: O(words * L^2).

Edge cases that commonly break submissions
    - Index shift: table index i means "first i characters", so the character is a[i-1].
    - B: taking max(...) on a mismatch (that's LCS, not substring).
    - C: wrong tie order (distance first, then alphabetical), or forgetting that the
      empty string is a valid dictionary word.

What interviewers look for (senior)
    Defines the state precisely before coding, recognises A as LCS in disguise, and
    can shrink memory to two rows when only the value is needed.

Follow-ups
    - Recover the actual merged string or edits: keep the full table and walk back.
    - Very long, similar strings (diff tools): Myers' O((m + n) * D) algorithm.
    - Spell-check over a huge dictionary: a BK-tree or a trie walk with the DP row.
"""


def _lcs(a: str, b: str) -> int:
    prev = [0] * (len(b) + 1)
    for i in range(1, len(a) + 1):
        cur = [0] * (len(b) + 1)
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                cur[j] = prev[j - 1] + 1
            else:
                cur[j] = max(prev[j], cur[j - 1])
        prev = cur
    return prev[-1]


def shortest_merge(a: str, b: str) -> int:
    return len(a) + len(b) - _lcs(a, b)


def longest_shared(a: str, b: str) -> int:
    best = 0
    prev = [0] * (len(b) + 1)
    for i in range(1, len(a) + 1):
        cur = [0] * (len(b) + 1)
        ai = a[i - 1]
        for j in range(1, len(b) + 1):
            if ai == b[j - 1]:
                cur[j] = prev[j - 1] + 1
                if cur[j] > best:
                    best = cur[j]
        prev = cur
    return best


def _edit(a: str, b: str) -> int:
    prev = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        cur = [i] + [0] * len(b)
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                cur[j] = prev[j - 1]
            else:
                cur[j] = 1 + min(prev[j - 1], prev[j], cur[j - 1])
        prev = cur
    return prev[-1]


def suggest(word: str, dictionary: list[str], max_edits: int) -> list[str]:
    scored = []
    for w in dictionary:
        if abs(len(w) - len(word)) > max_edits:
            continue  # length difference alone needs that many edits
        d = _edit(word, w)
        if d <= max_edits:
            scored.append((d, w))
    return [w for _, w in sorted(scored)]
