"""Exercise 19 — Fewest moves. See README.md in this folder."""


def nearest_exit(grid: list[str]) -> list[list[int]]:
    """Distance from every floor cell to the nearest 'E'; -1 for walls and unreachable cells."""
    raise NotImplementedError


def ladder(start: str, end: str, words: list[str]) -> int:
    """Fewest single-letter changes from start to end through words, or -1."""
    raise NotImplementedError


def open_lock(deadends: list[str], target: str) -> int:
    """Stretch: fewest wheel turns from '0000' to target avoiding deadends, or -1."""
    raise NotImplementedError
