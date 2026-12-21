import math
import random
from itertools import permutations

import pytest

from algorithms._impl import load

impl = load(__package__)

INF = math.inf


def brute_arbitrage(rates):
    n = len(rates)
    for k in range(2, n + 1):
        for cyc in permutations(range(n), k):
            prod = 1.0
            for a, b in zip(cyc, cyc[1:] + cyc[:1], strict=True):
                prod *= rates[a][b]
            if prod > 1 + 1e-9:
                return True
    return False


@pytest.mark.parametrize(
    ("rates", "expected"),
    [
        ([[1, 0.9, 0], [0, 1, 1.2], [0.95, 0, 1]], True),
        ([[1, 0.5], [1.9, 1]], False),
        ([[1, 0.5], [2.1, 1]], True),
        ([[1]], False),
        ([[1, 0.5], [2.0, 1]], False),
    ],
    ids=["readme", "losing", "pair-profit", "single", "break-even"],
)
def test_has_arbitrage(rates, expected):
    assert impl.has_arbitrage(rates) is expected


def test_has_arbitrage_random():
    rng = random.Random(56)
    for _ in range(150):
        n = rng.randint(1, 5)
        rates = [
            [
                1.0 if i == j else (round(rng.uniform(0.5, 1.4), 2) if rng.random() < 0.7 else 0)
                for j in range(n)
            ]
            for i in range(n)
        ]
        assert impl.has_arbitrage(rates) is brute_arbitrage(rates)


@pytest.mark.parametrize(
    ("n", "roads", "expected"),
    [
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1)], 1),
        (1, [], 0),
        (3, [(0, 1, 5), (0, 2, 1)], 0),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)], 2),
    ],
    ids=["readme", "single", "star", "line"],
)
def test_most_central(n, roads, expected):
    assert impl.most_central(n, roads) == expected


def test_most_central_perf():
    n = 300
    roads = [(i, i + 1, 1) for i in range(n - 1)]
    assert impl.most_central(n, roads) == 149


def test_stretch_distances_with_debts_readme():
    edges = [(0, 1, 1), (1, 2, -1), (2, 1, -1), (2, 3, 1), (0, 4, 2)]
    assert impl.distances_with_debts(6, edges, 0) == [0, -INF, -INF, -INF, 2, INF]


def test_stretch_distances_with_debts_no_cycle():
    edges = [(0, 1, 4), (0, 2, 2), (2, 1, -3), (1, 3, 1)]
    assert impl.distances_with_debts(4, edges, 0) == [0, -1, 2, 0]


def test_stretch_negative_cycle_not_reachable():
    edges = [(0, 1, 1), (2, 3, -1), (3, 2, -1)]
    assert impl.distances_with_debts(4, edges, 0) == [0, 1, INF, INF]
