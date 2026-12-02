# Exercise 2 — Recent requests limiter

`junior · budget: 15 min · edit: solution.py`

An API gateway lets each client make at most `limit` requests in any rolling window of
`window_ms` milliseconds. Requests arrive with timestamps that never go backwards.

## Task

Implement the class `RateLimiter`:

```python
limiter = RateLimiter(limit=3, window_ms=1000)
limiter.allow(t)  # -> bool
```

- A request at time `t` is **allowed** if fewer than `limit` *previously allowed*
  requests have a timestamp `s` with `t - window_ms < s ≤ t`.
- Allowed requests are remembered. **Rejected requests are not**: they don't count
  against later requests.
- `limit < 1` or `window_ms < 1` raises `ValueError`.

**Constraints.** Up to 10⁵ calls to `allow`. `0 ≤ t ≤ 10⁹`, non-decreasing. Several
requests can share a timestamp. Each call should cost O(1) amortized.

## Example

`RateLimiter(limit=3, window_ms=1000)`

| Call | Result | Allowed requests still in the window |
|---|---|---|
| `allow(0)` | `True` | 0 |
| `allow(100)` | `True` | 0, 100 |
| `allow(200)` | `True` | 0, 100, 200 |
| `allow(300)` | `False` | 3 already: rejected, not remembered |
| `allow(1000)` | `True` | 0 has expired (0 is not > 1000 − 1000), so 100, 200, 1000 |
| `allow(1050)` | `False` | 100, 200, 1000 are all still inside (50, 1050] |
| `allow(1100)` | `True` | 100 expired: 200, 1000, 1100 |

## Before you code, write down

Your approach in 2–3 sentences, and its time and space complexity.

## Run the tests

```bash
pytest data_structures/ex02_rate_limiter
```

---

<details><summary>Hint 1</summary>

Which allowed request is the next one to fall out of the window? Where does it sit
among the ones you've stored?
</details>

<details><summary>Hint 2</summary>

Items are added at one end (newest) and expire from the other end (oldest). Pick a
structure where **both** of those are O(1).
</details>

<details><summary>Hint 3</summary>

On each call, first throw away expired timestamps from the old end while they are
`≤ t - window_ms`. Then the number of stored timestamps is exactly the count you need.
</details>

Reference solution and discussion: `data_structures/reference/ex02_rate_limiter.py`.
