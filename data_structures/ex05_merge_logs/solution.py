"""Exercise 5 — Merge delivery logs. See README.md in this folder."""

from collections.abc import Iterable, Iterator


def merge_logs(logs: list[Iterable[tuple[int, str]]]) -> Iterator[tuple[int, str]]:
    """Lazily merge k timestamp-sorted logs into one sorted stream."""
    raise NotImplementedError
