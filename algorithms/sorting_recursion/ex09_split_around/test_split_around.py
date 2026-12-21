import random

import pytest

from algorithms._impl import load

impl = load(__package__)

RANK = {"red": 0, "amber": 1, "green": 2}


def test_sort_lights_in_place():
    lights = ["green", "red", "amber", "red", "green", "amber"]
    out = impl.sort_lights(lights)
    assert out is lights
    assert lights == ["red", "red", "amber", "amber", "green", "green"]


def test_sort_lights_random():
    rng = random.Random(21)
    for _ in range(300):
        a = [rng.choice(list(RANK)) for _ in range(rng.randint(0, 12))]
        assert impl.sort_lights(list(a)) == sorted(a, key=RANK.get)


@pytest.mark.parametrize(
    ("values", "k", "expected"),
    [([7, 2, 9, 4, 9, 1], 2, 9), ([7, 2, 9, 4, 9, 1], 3, 7), ([5], 1, 5), ([3, 3, 3], 2, 3)],
    ids=["readme-2", "readme-3", "single", "all-equal"],
)
def test_kth_largest(values, k, expected):
    original = list(values)
    assert impl.kth_largest(values, k) == expected
    assert values == original


def test_kth_largest_random():
    rng = random.Random(22)
    for _ in range(300):
        a = [rng.randint(0, 20) for _ in range(rng.randint(1, 15))]
        k = rng.randint(1, len(a))
        assert impl.kth_largest(a, k) == sorted(a, reverse=True)[k - 1]


def test_kth_largest_perf_sorted_input():
    n = 1_000_000
    assert impl.kth_largest(list(range(n)), n // 2) == n - n // 2


def test_kth_largest_perf_many_duplicates():
    a = [5] * 500_000 + [1] * 500_000
    assert impl.kth_largest(a, 600_000) == 1


def test_stretch_closest_stores_random():
    rng = random.Random(23)
    for _ in range(200):
        pts = [(rng.randint(-5, 5), rng.randint(-5, 5)) for _ in range(rng.randint(1, 12))]
        k = rng.randint(1, len(pts))
        got = impl.closest_stores(pts, k)
        d = sorted(x * x + y * y for x, y in pts)
        assert len(got) == k
        assert sorted(x * x + y * y for x, y in got) == d[:k]
        remaining = list(pts)
        for p in got:
            remaining.remove(p)  # every returned store really is one of the inputs


def test_stretch_closest_stores_perf():
    pts = [(i, i) for i in range(100_000, 0, -1)]
    got = impl.closest_stores(pts, 3)
    assert sorted(got) == [(1, 1), (2, 2), (3, 3)]
