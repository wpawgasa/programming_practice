"""Exercise 24 — Growing networks. See README.md in this folder."""


def groups_over_time(n: int, friendships: list[tuple[int, int]]) -> list[int]:
    """Number of groups after each friendship is added."""
    raise NotImplementedError


def first_redundant(n: int, cables: list[tuple[int, int]]) -> tuple[int, int] | None:
    """The first cable joining two already-connected machines, or None."""
    raise NotImplementedError


def cheapest_network(n: int, cables: list[tuple[int, int, int]]) -> int | None:
    """Stretch: minimum total cost connecting all n sites, or None."""
    raise NotImplementedError
