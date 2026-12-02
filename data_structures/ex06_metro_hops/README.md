# Exercise 6 — Fewest metro hops

`junior · budget: 25 min · edit: solution.py`

A journey planner for a city metro needs the route with the **fewest stops**. Line
changes are free.

## Task

Implement `fewest_hops(lines, start, goal) -> list[str] | None`.

- `lines` maps a line name to its stations, in order. Neighbouring stations on a line
  are connected **both ways**, one hop apart. A station on several lines is an
  interchange.
- Return a route as a list of stations from `start` to `goal` (both included) with the
  fewest hops. If several routes tie, return any one of them.
- `start == goal` returns `[start]`. If `goal` can't be reached, return `None`.
- If `start` or `goal` isn't on any line, raise `ValueError`.

**Constraints.** Up to 10⁵ stations and 2·10⁵ connections. A single line can be very
long. Target O(V + E).

## Example

```python
lines = {
    "Red": ["Harbor", "Market", "Central", "Museum", "Airport"],
    "Blue": ["University", "Central", "Stadium", "Park"],
    "Green": ["Harbor", "Old Town", "Park"],
    "Yellow": ["Depot", "Yard"],
}
fewest_hops(lines, "Harbor", "Park")  # ['Harbor', 'Old Town', 'Park']
fewest_hops(lines, "Museum", "University")  # ['Museum', 'Central', 'University']
fewest_hops(lines, "Depot", "Harbor")  # None (Yellow line is separate)
```

`Airport → Old Town` has two equally short routes (5 hops, via Market or via Stadium);
either is correct.

## Before you code, write down

Your approach in 2–3 sentences, and its time and space complexity.

## Run the tests

```bash
pytest data_structures/ex06_metro_hops
```

---

<details><summary>Hint 1</summary>

First turn `lines` into something that answers "which stations are one hop from X?"
quickly. Then think about exploring outward from `start`.
</details>

<details><summary>Hint 2</summary>

If you visit every station 1 hop away before any station 2 hops away, the first time
you reach `goal` is via a shortest route. Which structure gives "oldest first"?
</details>

<details><summary>Hint 3</summary>

BFS with a `deque`. When you first discover a station, record **which station you came
from** (a `parent` dict, which also serves as your visited set). Once you reach `goal`,
follow parents back to `start` and reverse.
</details>

Reference solution and discussion: `data_structures/reference/ex06_metro_hops.py`.
