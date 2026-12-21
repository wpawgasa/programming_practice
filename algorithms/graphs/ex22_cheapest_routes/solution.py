"""Exercise 22 — Cheapest routes. See README.md in this folder."""


def signal_time(n: int, links: list[tuple[int, int, int]], src: int) -> int:
    """Time until every server has the message, or -1."""
    raise NotImplementedError


def min_effort(heights: list[list[int]]) -> int:
    """Minimum over routes of the largest single height step, top-left to bottom-right."""
    raise NotImplementedError


def cheapest_with_stops(
    n: int, flights: list[tuple[int, int, int]], src: int, dst: int, max_stops: int
) -> int:
    """Stretch: cheapest price using at most max_stops intermediate airports, or -1."""
    raise NotImplementedError
