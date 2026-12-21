# Exercise 19 — Fewest moves

`junior → senior · budget: 30 min (+20 min stretch) · edit: solution.py`

Every part asks for the **fewest** steps where every step costs the same.

## Part A — `nearest_exit(grid) -> list[list[int]]`

A floor plan is a list of equal-length strings: `#` wall, `.` floor, `E` exit. Return a
grid of the same shape holding, for every non-wall cell, the fewest moves (up, down,
left, right) to the **nearest** exit, and `-1` for walls and cells that can't reach any
exit. Exits themselves are 0. O(rows × cols), however many exits there are.

```python
nearest_exit(["E..#", ".#..", "...E"])
# [[0, 1, 2, -1],
#  [1, -1, 2, 1],
#  [2, 2, 1, 0]]
```

## Part B — `ladder(start, end, words) -> int`

Change `start` into `end` one letter at a time; every intermediate word (and `end`) must
be in `words`. Return the number of changes, or `-1`. All words have the same length and
are lowercase.

`ladder("cold", "warm", ["cord", "card", "ward", "warm", "word", "worm"])` → `4`

## Part C (stretch) — `open_lock(deadends, target) -> int`

A lock has 4 wheels, each showing a digit 0–9; it starts at `"0000"`. One move turns one
wheel one step up or down (9 wraps to 0 and back). The lock jams if it ever shows a code
in `deadends`. Return the fewest moves to show `target`, or `-1`.

`open_lock(["0201", "0101", "0102", "1212", "2002"], "0202")` → `6`

**Constraints.** A: up to 1 000 × 1 000. B: up to 5 000 words of length ≤ 10.

## Before you code, write down

What are the vertices and edges in each part? Which ones are never stored explicitly?

## Run the tests

```bash
pytest algorithms/graphs/ex19_fewest_moves
```

---

<details><summary>Hint 1</summary>

A: one BFS per cell (or per exit) is far too slow. Put **every exit** in the queue at
distance 0 and run one BFS.
</details>

<details><summary>Hint 2</summary>

B and C: implicit graphs. Generate neighbours on demand: B — change each position to each
of 26 letters and check a `set`; C — 8 neighbours per code (4 wheels × up/down).
</details>

<details><summary>Hint 3</summary>

C: treat deadends as already visited. Handle two special cases first: if `"0000"` is a
deadend the lock is jammed from the start (`-1`); if the target is `"0000"` the answer is `0`.
</details>

Reference solution and discussion: `algorithms/graphs/reference/ex19_fewest_moves.py`.
