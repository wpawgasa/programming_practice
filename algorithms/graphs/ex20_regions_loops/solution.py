"""Exercise 20 — Regions and loops. See README.md in this folder."""


def largest_island(grid: list[str]) -> int:
    """Size of the largest 4-connected group of '#' cells, or 0."""
    raise NotImplementedError


def has_redundant_cable(n: int, cables: list[tuple[int, int]]) -> bool:
    """Does the undirected multigraph contain a cycle?"""
    raise NotImplementedError


def find_deadlock(waits: dict[str, list[str]]) -> list[str] | None:
    """Stretch: one directed cycle [p0, ..., pk] (pk waits for p0), or None."""
    raise NotImplementedError
