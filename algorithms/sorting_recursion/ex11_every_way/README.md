# Exercise 11 — Every way to choose

`junior → senior · budget: 30 min (+20 min stretch) · edit: solution.py`

Generate every valid combination, arrangement or path — without duplicates, and without
exploring branches that can't work.

## Part A — `exact_orders(prices, target) -> list[list[int]]`

Menu prices are positive integers (they can repeat). Return every combination of
**distinct dishes** (each dish at most once) whose prices add up to exactly `target`.
Each combination is a list of prices in ascending order; dishes with equal prices are
interchangeable, so a combination must not appear twice. Return them in sorted order.

`exact_orders([10, 1, 2, 7, 6, 1, 5], 8)` → `[[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]`

## Part B — `seatings(guests) -> list[str]`

`guests` is a string; each letter is one guest, and equal letters are indistinguishable.
Return every **distinct** seating order, sorted.

`seatings("aab")` → `["aab", "aba", "baa"]`

## Part C (stretch) — `find_word(board, word) -> bool`

`board` is a list of equal-length strings. Can `word` be traced through letters that are
horizontally or vertically adjacent, using **each cell at most once**?

```python
board = ["ABCE", "SFCS", "ADEE"]
find_word(board, "ABCCED")  # True
find_word(board, "ABCB")  # False (would reuse the B)
```

**Constraints.** A: up to 30 prices. B: up to 10 letters. C: board up to 6×6, word up to 15.

## Before you code, write down

Draw the decision tree for a tiny input. What is one decision? When can you prune?

## Run the tests

```bash
pytest algorithms/sorting_recursion/ex11_every_way
```

---

<details><summary>Hint 1</summary>

Use one shared `path` list: choose, recurse, un-choose. Append a **copy** of the path when
it's complete.
</details>

<details><summary>Hint 2</summary>

A: sort first. At each depth try indices from `start` on; `break` when a price exceeds
what's left; skip a price equal to the previous one *at the same depth*.
B: work from letter counts and try each **distinct** letter at each position.
</details>

<details><summary>Hint 3</summary>

C: DFS from every cell that matches `word[0]`. Mark the cell used before recursing
(e.g. a `set` of positions) and unmark it afterwards. Stop as soon as one path succeeds.
</details>

Reference solution and discussion: `algorithms/sorting_recursion/reference/ex11_every_way.py`.
