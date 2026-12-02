# Exercise 1 — Config file checker

`junior · budget: 15 min · edit: solution.py`

Your team stores service settings in hand-edited, JSON-like config files. A broken
bracket takes a deploy down, so the editor should point at the **first character where
the file stops making sense**.

## Task

Implement `first_error(text: str) -> int | None`.

- Brackets `()`, `[]` and `{}` must open and close in the right order.
- A double quote `"` starts a string and the next `"` ends it. **Inside a string,
  brackets are ordinary characters** and must be ignored. (There are no escape
  sequences in this format.)
- Every other character is ignored.

Return:

1. the index of the first **closing bracket that doesn't match** (wrong type, or nothing
   open), or
2. if the text ends while something is still open, the index where the **innermost**
   unclosed item started (a bracket, or the opening `"` of an unclosed string), or
3. `None` if the text is fine.

**Constraints.** `0 ≤ len(text) ≤ 10⁵`. Nesting can be as deep as the text is long.

## Examples

| `text` | Result | Why |
|---|---|---|
| `{"a": [1, 2]}` | `None` | everything closes |
| `{"a": [1, 2}` | `11` | the `}` at index 11 tries to close `[` |
| `{"note": "use ] freely"}` | `None` | the `]` is inside a string |
| `[1, 2` | `0` | the `[` at index 0 is never closed |
| `{"a": "oops}` | `6` | the string opened at index 6 never ends, and it's the innermost open item |

## Before you code, write down

Your approach in 2–3 sentences, and its time and space complexity.

## Run the tests

```bash
pytest data_structures/ex01_config_checker
```

---

<details><summary>Hint 1</summary>

When a closing bracket arrives, which opener must it match? The oldest one, or the newest one?
</details>

<details><summary>Hint 2</summary>

Keep the openers you've seen but not yet closed, in order, and only ever look at the
latest one. Store each opener's **index** too, so you can report it at the end.
</details>

<details><summary>Hint 3</summary>

A string is simpler than a bracket: you only need to remember *whether* you're inside
one and where it started. While inside, skip every character until the closing `"`.
</details>

Reference solution and discussion: `data_structures/reference/ex01_config_checker.py`.
Open it only after you've submitted.
