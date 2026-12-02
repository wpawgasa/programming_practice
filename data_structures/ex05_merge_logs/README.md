# Exercise 5 — Merge delivery logs

`junior · budget: 25 min · edit: solution.py`

Each of `k` delivery hubs writes its own log, already sorted by timestamp. Operations
wants one combined timeline. The logs are huge (read line by line from disk), so you
**can't load them all into memory** and sort.

## Task

Implement `merge_logs(logs) -> Iterator[tuple[int, str]]`.

- `logs` is a list of `k` iterables. Each yields `(timestamp, message)` tuples in
  non-decreasing timestamp order. An iterable may be a generator, and may be empty.
- Yield every entry from every log, in non-decreasing timestamp order.
- **Ties:** entries with the same timestamp come out in log order (log 0 before log 1),
  and entries from the same log keep their original order.
- Be **lazy**: produce output while reading, and never read far ahead in any log.
- Don't use `sorted()`, `list.sort()` or `heapq.merge` on the data. Using
  `heapq.heappush` / `heappop` / `heapify` is fine (that's the point).

**Constraints.** `0 ≤ k ≤ 10⁴` logs, up to 10⁷ entries in total. Target O(N log k)
time and O(k) extra memory, where N is the total number of entries.

## Example

```python
logs = [
    [(1, "BKK: van 3 out"), (5, "BKK: van 3 back")],
    [(2, "CNX: parcel scan"), (5, "CNX: van 1 back"), (9, "CNX: close")],
    [],
    [(1, "HKT: open")],
]
list(merge_logs(logs))
# [(1, 'BKK: van 3 out'), (1, 'HKT: open'), (2, 'CNX: parcel scan'),
#  (5, 'BKK: van 3 back'), (5, 'CNX: van 1 back'), (9, 'CNX: close')]
```

At timestamp 1, log 0 (BKK) comes before log 3 (HKT). At timestamp 5, log 0 comes
before log 1.

## Before you code, write down

Your approach in 2–3 sentences, and its time and space complexity.

## Run the tests

```bash
pytest data_structures/ex05_merge_logs
```

---

<details><summary>Hint 1</summary>

At any moment, the next line of the merged output must be the first unread line of
*one* of the k logs. Which one?
</details>

<details><summary>Hint 2</summary>

You need the smallest of k "current heads" again and again, while heads keep being
replaced. Which structure gives you the minimum in O(log k) per change?
</details>

<details><summary>Hint 3</summary>

Keep one entry per log in a heap: `(timestamp, log_index, message)`. Pop the smallest,
yield it, then push the **next** entry from the same log. `log_index` breaks ties and
also stops Python from ever comparing the messages.
</details>

Reference solution and discussion: `data_structures/reference/ex05_merge_logs.py`.
