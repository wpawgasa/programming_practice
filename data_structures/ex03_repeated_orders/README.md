# Exercise 3 — Repeated order IDs

`junior · budget: 10 min (+10 min bonus) · edit: solution.py`

The payments service sometimes sends the same order twice. Order IDs arrive as a
**stream**: you can loop over it once, but you can't index into it or ask for its
length (think: a generator reading a huge log file).

## Part A — `first_repeat(order_ids) -> str | None`

Return the first ID that is seen **for the second time**, i.e. the repeat that happens
earliest in the stream. Return `None` if no ID repeats.

| `order_ids` | Result | Why |
|---|---|---|
| `["A7", "B2", "C9", "B2", "A7"]` | `"B2"` | B2 repeats at position 3, before A7 repeats at position 4 |
| `["A7", "B2", "C9"]` | `None` | no repeats |
| `["a7", "A7"]` | `None` | IDs are case-sensitive |

## Part B (bonus) — `first_unique(order_ids) -> str | None`

Return the first ID (by first appearance) that occurs **exactly once** in the whole
stream, or `None`.

| `order_ids` | Result |
|---|---|
| `["A", "B", "A", "C", "B"]` | `"C"` |
| `["A", "B", "A", "B"]` | `None` |

**Constraints.** Up to 10⁶ IDs. Each function must make a single pass over the input
(it may be a generator) and run in O(n) time.

## Before you code, write down

Your approach in 2–3 sentences, and its time and space complexity.

## Run the tests

```bash
pytest data_structures/ex03_repeated_orders
pytest data_structures/ex03_repeated_orders -k "not unique"   # Part A only
```

---

<details><summary>Hint 1</summary>

For each ID, the only question in Part A is "have I met this one before?". How fast
can you answer that?
</details>

<details><summary>Hint 2</summary>

Part A needs to remember *which* IDs you've seen. Part B needs to remember *how many
times* and in what order you first saw them.
</details>

<details><summary>Hint 3</summary>

Part A: a `set`. Part B: a `dict` of counts. Since Python 3.7 a dict keeps insertion
order, so after one pass you can walk the dict to find the first count of 1.
</details>

Reference solution and discussion: `data_structures/reference/ex03_repeated_orders.py`.
