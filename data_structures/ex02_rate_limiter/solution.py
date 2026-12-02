"""Exercise 2 — Recent requests limiter. See README.md in this folder."""


class RateLimiter:
    def __init__(self, limit: int, window_ms: int) -> None:
        raise NotImplementedError

    def allow(self, t: int) -> bool:
        """Return True and remember ``t`` if the request is allowed, else return False."""
        raise NotImplementedError
