"""Exercise 10 — Always the next one. See README.md in this folder."""

from collections.abc import Iterable


def k_loudest(stream: Iterable[int], k: int) -> list[int]:
    """The k largest readings, largest first, with O(k) memory."""
    raise NotImplementedError


def running_median(stream: Iterable[int]) -> list[float]:
    """The median after each number."""
    raise NotImplementedError


def min_rooms(meetings: list[tuple[int, int]]) -> int:
    """Stretch: minimum rooms so overlapping half-open meetings never share one."""
    raise NotImplementedError
