# Exercise 10 — Always the next one

`junior → senior · budget: 30 min (+15 min stretch) · edit: solution.py`

Three services that always need "the smallest (or largest) thing so far" while data keeps
arriving. Use `heapq` freely — choosing *what* to keep in the heap is the exercise.

## Part A — `k_loudest(stream, k) -> list[int]`

Readings arrive as a one-shot iterable, possibly millions long. Return the `k` largest,
**largest first**, using O(k) memory. `k ≤ 0` returns `[]`.

## Part B — `running_median(stream) -> list[float]`

After each number arrives, report the median so far (for an even count, the mean of the
two middle values). O(log n) per number.

`running_median([5, 15, 1, 3])` → `[5, 10.0, 5, 4.0]`

## Part C (stretch) — `min_rooms(meetings) -> int`

Meetings are half-open `(start, end)` intervals, in no particular order. Return the
minimum number of rooms needed so no two overlapping meetings share a room.

`min_rooms([(0, 30), (5, 10), (15, 20)])` → `2`; `min_rooms([(1, 5), (5, 9)])` → `1`.

**Constraints.** A: up to 10⁶ readings. B: up to 10⁵ numbers. C: up to 10⁵ meetings.

## Before you code, write down

For each part: which heap (min or max), what goes in it, and what is its size limit?

## Run the tests

```bash
pytest algorithms/sorting_recursion/ex10_next_one
```

---

<details><summary>Hint 1</summary>

A: to keep the k largest, you only need quick access to the **weakest** of them — the one
a new reading must beat. That's a min-heap of size k.
</details>

<details><summary>Hint 2</summary>

B: split the numbers into a lower half (max-heap: push negatives) and an upper half
(min-heap), with sizes equal or the lower half one bigger. The median is at the top(s).
</details>

<details><summary>Hint 3</summary>

C: sort meetings by start. Keep a min-heap of end times of rooms in use. If the earliest
end is ≤ the new start, that room is free: replace its end time. Otherwise open a room.
The heap's final size is the answer.
</details>

Reference solution and discussion: `algorithms/sorting_recursion/reference/ex10_next_one.py`.
