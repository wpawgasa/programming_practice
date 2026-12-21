import random
from itertools import combinations

import pytest

from algorithms._impl import load

impl = load(__package__)


# ---------- Part A ----------


@pytest.mark.parametrize(
    ("readings", "expected"),
    [
        ([-7, -3, 0, 2, 5], [0, 4, 9, 25, 49]),
        ([-2, -1], [1, 4]),
        ([], []),
        ([3], [9]),
        ([-3, 3], [9, 9]),
    ],
    ids=["readme", "all-negative", "empty", "single", "mirror"],
)
def test_sorted_squares(readings, expected):
    assert impl.sorted_squares(readings) == expected


def test_sorted_squares_random():
    rng = random.Random(3)
    for _ in range(300):
        a = sorted(rng.randint(-9, 9) for _ in range(rng.randint(0, 10)))
        assert impl.sorted_squares(a) == sorted(x * x for x in a)


# ---------- Part B ----------


@pytest.mark.parametrize(
    ("prices", "budget", "expected"),
    [([1, 2, 3, 5, 8], 6, 4), ([5, 5], 9, 0), ([], 3, 0), ([1, 1, 1], 2, 3)],
    ids=["readme", "too-expensive", "empty", "all-fit"],
)
def test_count_pairs_within(prices, budget, expected):
    assert impl.count_pairs_within(prices, budget) == expected


def test_count_pairs_within_random():
    rng = random.Random(4)
    for _ in range(300):
        a = sorted(rng.randint(0, 10) for _ in range(rng.randint(0, 10)))
        b = rng.randint(0, 20)
        want = sum(1 for i, j in combinations(range(len(a)), 2) if a[i] + a[j] <= b)
        assert impl.count_pairs_within(a, b) == want


def test_count_pairs_within_perf():
    n = 200_000
    assert impl.count_pairs_within([1] * n, 2) == n * (n - 1) // 2


# ---------- Part C (stretch) ----------


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([-4, -1, -1, 0, 1, 2], [(-1, -1, 2), (-1, 0, 1)]),
        ([0, 0, 0, 0], [(0, 0, 0)]),
        ([], []),
        ([1, 2, 3], []),
        ([-2, -2, 1, 1, 4], [(-2, -2, 4), (-2, 1, 1)]),
    ],
    ids=["readme", "zeros", "empty", "none", "duplicates"],
)
def test_stretch_zero_sum_triples(values, expected):
    assert impl.zero_sum_triples(values) == expected


def test_stretch_zero_sum_triples_random():
    rng = random.Random(5)
    for _ in range(200):
        a = sorted(rng.randint(-5, 5) for _ in range(rng.randint(0, 9)))
        want = sorted({c for c in combinations(a, 3) if sum(c) == 0})
        assert impl.zero_sum_triples(a) == want
