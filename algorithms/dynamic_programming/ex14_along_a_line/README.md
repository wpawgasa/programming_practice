# Exercise 14 — Choices along a line

`junior → senior · budget: 25 min (+15 min stretch) · edit: solution.py`

## Part A — `can_split(text, words) -> bool`

Can `text` be split into a sequence of words from the set `words` (each word reusable)?

| `text` | `words` | Result |
|---|---|---|
| `"applepenapple"` | `{"apple", "pen"}` | `True` |
| `"catsandog"` | `{"cats", "dog", "sand", "and", "cat"}` | `False` |
| `""` | `{"a"}` | `True` |

## Part B — `best_stretch(profits) -> int`

Daily profit/loss values (can be negative, at least one day). Return the largest total of
any **non-empty contiguous** stretch. O(n), O(1) extra.

`best_stretch([-2, 1, -3, 4, -1, 2, 1, -5, 4])` → `6`; `best_stretch([-3, -1, -2])` → `-1`.

## Part C (stretch) — `best_haul_circle(values) -> int`

Houses stand in a **circle**; taking from two neighbouring houses trips the alarm, and the
first and last houses are neighbours. Return the most you can take.

`best_haul_circle([2, 3, 2])` → `3`; `best_haul_circle([1, 2, 3, 1])` → `4`.

**Constraints.** A: text up to 10⁴ characters, words up to 20 long. B, C: up to 10⁵ values.

## Before you code, write down

The five parts. For B in particular: why does the state have to be "best stretch that
**ends exactly at** day i"?

## Run the tests

```bash
pytest algorithms/dynamic_programming/ex14_along_a_line
```

---

<details><summary>Hint 1</summary>

A: "which piece came last?" B: a stretch ending at day i either extends the best stretch
ending at i − 1 or starts fresh at i.
</details>

<details><summary>Hint 2</summary>

A: `ok[i]` = can `text[:i]` be split; `ok[0] = True`; `ok[i]` is true if some word `w`
ends at i with `ok[i - len(w)]`. Only try word lengths that exist.
B: `end = max(x, end + x)`; the answer is the max over all i.
</details>

<details><summary>Hint 3</summary>

C: in a circle, the first and last houses can't both be taken. So solve the straight-line
problem twice — once without the first house, once without the last — and take the
better. (Watch the single-house case.)
</details>

Reference solution and discussion: `algorithms/dynamic_programming/reference/ex14_along_a_line.py`.
