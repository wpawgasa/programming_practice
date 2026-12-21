# Exercise 6 — Nested folders

`junior · budget: 20 min (+15 min stretch) · edit: solution.py`

A folder is a Python list. Its items are file sizes (`int`) or other folders (lists),
nested to any depth. `[4, [2, [3, 1]], 5]` is a folder holding a file of size 4, a
subfolder, and a file of size 5.

## Part A — `flatten(folder) -> list[int]`

Return all file sizes, in order, as one flat list. Nesting depth is at most 100.

| `folder` | Result |
|---|---|
| `[4, [2, [3, 1]], 5]` | `[4, 2, 3, 1, 5]` |
| `[[], [[7]]]` | `[7]` |

## Part B — `fast_pow(x, n) -> object`

Compute `x ** n` for an integer `n ≥ 0` using **O(log n) multiplications**. `x` can be any
object that supports `*` (a number, a matrix class…). `fast_pow(x, 0)` returns `1`. Don't
use `**` or `pow`.

The tests pass in an object that counts multiplications: more than `2·log₂(n) + 2` fails.

## Part C (stretch) — `deepest(folder) -> int`

Return the nesting depth: a folder with no subfolders has depth 1, and each level of
subfolder adds 1. `deepest([4, [2, [3, 1]], 5])` → `3`, `deepest([])` → `1`.

This time folders can be nested **100 000 levels deep**. Python's default recursion limit
is about 1 000.

## Before you code, write down

For A and B: the base case and the smaller subproblem. For C: what replaces the call stack?

## Run the tests

```bash
pytest algorithms/sorting_recursion/ex06_nested_folders
```

---

<details><summary>Hint 1</summary>

A: a number becomes a one-item list; a folder's flat list is its items' flat lists, in
order. Pass one output list down instead of concatenating returned lists.
</details>

<details><summary>Hint 2</summary>

B: `x^n = (x^(n//2))²`, times one more `x` if n is odd. Compute the half power **once**.
</details>

<details><summary>Hint 3</summary>

C: keep your own stack of `(folder, depth)` pairs. Pop one; push each subfolder with
`depth + 1`; track the maximum.
</details>

Reference solution and discussion: `algorithms/sorting_recursion/reference/ex06_nested_folders.py`.
