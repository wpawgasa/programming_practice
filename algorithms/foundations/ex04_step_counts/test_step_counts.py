import random

import pytest

from algorithms._impl import load

impl = load(__package__)


def test_range_totals_readme():
    assert impl.range_totals([4, 0, 3, 7, 1], [(0, 2), (1, 4), (3, 3)]) == [7, 11, 7]


def test_range_totals_random():
    rng = random.Random(9)
    a = [rng.randint(-50, 50) for _ in range(60)]
    qs = [(lo, rng.randint(lo, 59)) for lo in (rng.randint(0, 59) for _ in range(300))]
    assert impl.range_totals(a, qs) == [sum(a[lo : hi + 1]) for lo, hi in qs]


def test_range_totals_perf():
    n = 200_000
    a = [1] * n
    qs = [(0, n - 1)] * n
    assert impl.range_totals(a, qs) == [n] * n


@pytest.mark.parametrize(
    ("events", "expected"),
    [
        (["up", "up", "down", "up", "down", "down", "down"], 6),
        ([], 0),
        (["up", "up"], 0),
        (["down", "up"], 2),
    ],
    ids=["readme", "empty", "never-balanced", "starts-at-zero"],
)
def test_longest_balanced(events, expected):
    assert impl.longest_balanced(events) == expected


def test_longest_balanced_random():
    rng = random.Random(10)
    for _ in range(400):
        ev = [rng.choice(["up", "down"]) for _ in range(rng.randint(0, 10))]
        want = max(
            [
                j - i
                for i in range(len(ev))
                for j in range(i, len(ev) + 1)
                if ev[i:j].count("up") * 2 == j - i
            ]
            or [0]
        )
        assert impl.longest_balanced(ev) == want


@pytest.mark.parametrize(
    ("amounts", "m", "expected"),
    [([4, 5, 0, -2, -3, 1], 5, 7), ([], 3, 0), ([3], 3, 1), ([1, 1], 3, 0), ([-1, 1], 2, 1)],
    ids=["readme", "empty", "single", "none", "negative"],
)
def test_stretch_count_divisible(amounts, m, expected):
    assert impl.count_divisible(amounts, m) == expected


def test_stretch_count_divisible_random():
    rng = random.Random(11)
    for _ in range(300):
        a = [rng.randint(-6, 6) for _ in range(rng.randint(0, 10))]
        m = rng.randint(1, 5)
        n = len(a)
        want = sum(1 for i in range(n) for j in range(i + 1, n + 1) if sum(a[i:j]) % m == 0)
        assert impl.count_divisible(a, m) == want
