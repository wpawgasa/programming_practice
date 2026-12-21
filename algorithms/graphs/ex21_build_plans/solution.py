"""Exercise 21 — Build plans. See README.md in this folder."""


def build_order(n: int, deps: list[tuple[int, int]]) -> list[int] | None:
    """A topological order of 0..n-1, or None if deps contain a cycle."""
    raise NotImplementedError


def min_semesters(n: int, prereqs: list[tuple[int, int]]) -> int:
    """Fewest semesters to take all courses, or -1 if impossible."""
    raise NotImplementedError


def project_length(durations: list[int], deps: list[tuple[int, int]]) -> int | None:
    """Stretch: earliest finish of the whole project (critical path), or None if cyclic."""
    raise NotImplementedError
