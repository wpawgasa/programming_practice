import math
import random
from itertools import combinations

import pytest

from algorithms._impl import load

impl = load(__package__)


@pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 24, 25, 26, 10**18, 10**18 - 1, 999_999_999_999])
def test_isqrt(n):
    assert impl.isqrt(n) == math.isqrt(n)


def test_isqrt_random():
    rng = random.Random(12)
    for _ in range(500):
        n = rng.randint(0, 10**18)
        assert impl.isqrt(n) == math.isqrt(n)


@pytest.mark.parametrize(
    ("jobs", "hours", "expected"),
    [([30, 11, 23, 4, 20], 6, 23), ([30, 11, 23, 4, 20], 5, 30), ([7], 7, 1), ([10], 3, 4)],
    ids=["readme", "tight", "slow-is-fine", "ceiling"],
)
def test_min_speed(jobs, hours, expected):
    assert impl.min_speed(jobs, hours) == expected


def test_min_speed_random():
    rng = random.Random(13)
    for _ in range(200):
        jobs = [rng.randint(1, 30) for _ in range(rng.randint(1, 6))]
        h = rng.randint(len(jobs), 3 * len(jobs) + 5)
        want = next(s for s in range(1, max(jobs) + 1) if sum(-(-p // s) for p in jobs) <= h)
        assert impl.min_speed(jobs, h) == want


def test_min_speed_perf():
    jobs = [10**9] * 100_000
    assert impl.min_speed(jobs, 100_000) == 10**9


def best_spacing(pos, k):
    return max(
        min(b - a for a, b in zip(c, c[1:], strict=False)) for c in combinations(sorted(pos), k)
    )


@pytest.mark.parametrize(
    ("positions", "k", "expected"),
    [([1, 2, 8, 4, 9], 3, 3), ([5, 1], 2, 4), ([1, 2, 3, 4], 4, 1), ([10, 0, 5], 3, 5)],
    ids=["readme", "two", "all-used", "unsorted"],
)
def test_stretch_widest_spacing(positions, k, expected):
    assert impl.widest_spacing(positions, k) == expected


def test_stretch_widest_spacing_random():
    rng = random.Random(14)
    for _ in range(200):
        pos = rng.sample(range(40), rng.randint(2, 7))
        k = rng.randint(2, len(pos))
        assert impl.widest_spacing(pos, k) == best_spacing(pos, k)


def test_stretch_widest_spacing_perf():
    pos = list(range(0, 10**9, 10_000))
    assert impl.widest_spacing(pos, 2) == pos[-1]
