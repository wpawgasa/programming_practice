# Exercise 16 — Comparing texts

`senior · budget: 30 min (+20 min stretch) · edit: solution.py`

Grids of prefixes: `dp[i][j]` describes the first `i` characters of one string and the
first `j` of the other.

## Part A — `shortest_merge(a, b) -> int`

Two task lists must both appear, each in its own order, inside one combined list. Return
the length of the **shortest** combined list (a task shared by both can appear once if
the order allows).

`shortest_merge("abac", "cab")` → `5` (e.g. `"cabac"`)

## Part B — `longest_shared(a, b) -> int`

Return the length of the longest **contiguous** run of characters that appears in both.

`longest_shared("xabcdz", "yzabcdq")` → `4` (`"abcd"`)

## Part C (stretch) — `suggest(word, dictionary, max_edits) -> list[str]`

A spell-checker. Return the dictionary words whose **edit distance** to `word` (insert,
delete or substitute one character, each costing 1) is at most `max_edits`, sorted by
distance, then alphabetically.

`suggest("speling", ["spelling", "spieling", "spell", "sapling", "smiling"], 1)` →
`["spelling", "spieling"]`

**Constraints.** Strings up to 2 000 characters for A and B. C: up to 2 000 words of
length ≤ 20.

## Before you code, write down

For each part: what `dp[i][j]` means, and what happens when `a[i-1] == b[j-1]` versus
when they differ.

## Run the tests

```bash
pytest algorithms/dynamic_programming/ex16_comparing_texts
```

---

<details><summary>Hint 1</summary>

A: the tasks that can be shared are exactly a common **subsequence**. Share as many as
possible.
</details>

<details><summary>Hint 2</summary>

A: answer = `len(a) + len(b) − LCS(a, b)`. B: `S[i][j]` = longest common substring ending
exactly at `a[i-1]` and `b[j-1]`: `S[i-1][j-1] + 1` on a match, `0` otherwise; the answer
is the maximum cell.
</details>

<details><summary>Hint 3</summary>

C: `D[i][j] = D[i-1][j-1]` on a match, else `1 + min(D[i-1][j-1], D[i-1][j], D[i][j-1])`,
with `D[i][0] = i` and `D[0][j] = j`. Two rolling rows are enough. Optional speed-up:
skip words whose length differs from `word` by more than `max_edits`.
</details>

Reference solution and discussion: `algorithms/dynamic_programming/reference/ex16_comparing_texts.py`.
