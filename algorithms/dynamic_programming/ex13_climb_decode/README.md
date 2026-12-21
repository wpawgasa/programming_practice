# Exercise 13 — Climbing and decoding

`junior · budget: 25 min (+15 min stretch) · edit: solution.py`

Three problems with the same skeleton: "the last move was one of a few options".

## Part A — `cheapest_climb(tolls) -> int`

Step `i` charges `tolls[i]` when you land on it. You start on the ground (before step 0)
and finish when you pass the last step — landing on the top (step `n`) is free. Each move
climbs 1 or 2 steps. Return the minimum total toll.

| `tolls` | Result |
|---|---|
| `[10, 15, 20]` | `15` (ground → step 1 → top) |
| `[1, 100, 1, 1, 1, 100, 1, 1, 100, 1]` | `6` |
| `[]` | `0` |

## Part B — `decodings(digits) -> int`

Letters are encoded A = 1 … Z = 26 and written together with no separators. Count the
possible decodings. A piece can't start with `0`.

| `digits` | Result |
|---|---|
| `"226"` | `3` (2 2 6, 22 6, 2 26) |
| `"10"` | `1` |
| `"06"` | `0` |
| `""` | `1` (the empty message) |

## Part C (stretch) — `climbs_without_double_twos(n) -> int`

Count the ways to climb `n` steps with moves of 1 or 2, where **two 2-steps in a row are
not allowed**. `climbs_without_double_twos(4)` → `4` (1111, 112, 121, 211 — but not 22).

**Constraints.** A, B: up to 10⁵. C: up to 10⁴ (the answer is a big integer; that's fine
in Python).

## Before you code, write down

The five parts (state, transition, base cases, order, answer) for each. For C: why is "the
step you're on" no longer enough of a state?

## Run the tests

```bash
pytest algorithms/dynamic_programming/ex13_climb_decode
```

---

<details><summary>Hint 1</summary>

A: to stand on step i, you came from step i − 1 or i − 2 and paid tolls[i]. B: the last
piece of a decoding is the last 1 digit or the last 2 digits.
</details>

<details><summary>Hint 2</summary>

A: `best[i] = tolls[i] + min(best[i-1], best[i-2])` with the ground costing 0, and the
top as a final step with toll 0. B: `count[i]` = decodings of the first i digits;
`count[0] = 1`.
</details>

<details><summary>Hint 3</summary>

C: two numbers per step: `end1[i]` = ways to reach i whose last move was a 1-step,
`end2[i]` = ways whose last move was a 2-step. A 2-step may only follow a 1-step (or the
start): `end2[i] = end1[i-2]` (+1 when i = 2), `end1[i] = end1[i-1] + end2[i-1]`.
</details>

Reference solution and discussion: `algorithms/dynamic_programming/reference/ex13_climb_decode.py`.
