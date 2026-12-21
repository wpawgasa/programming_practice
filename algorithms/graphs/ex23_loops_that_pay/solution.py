"""Exercise 23 — Loops that pay. See README.md in this folder."""


def has_arbitrage(rates: list[list[float]]) -> bool:
    """Is there a cycle of trades multiplying money by more than 1 + 1e-9?"""
    raise NotImplementedError


def most_central(n: int, roads: list[tuple[int, int, int]]) -> int:
    """Site minimising its distance to the farthest site (smallest index on ties)."""
    raise NotImplementedError


def distances_with_debts(n: int, edges: list[tuple[int, int, int]], src: int) -> list[float]:
    """Stretch: shortest distances; inf if unreachable, -inf if a negative cycle interferes."""
    raise NotImplementedError
