import random
import statistics

import pytest

from algorithms._impl import load

impl = load(__package__)


def stream(items):
    yield from items


@pytest.mark.parametrize(
    ("values", "k", "expected"),
    [([4, 9, 1, 7, 3], 2, [9, 7]), ([1, 2], 5, [2, 1]), ([5, 5, 1], 2, [5, 5]), ([3], 0, [])],
    ids=["readme", "k-too-big", "ties", "k-zero"],
)
def test_k_loudest(values, k, expected):
    assert impl.k_loudest(stream(values), k) == expected


def test_k_loudest_random():
    rng = random.Random(24)
    for _ in range(200):
        a = [rng.randint(0, 99) for _ in range(rng.randint(0, 20))]
        k = rng.randint(0, 6)
        assert impl.k_loudest(stream(a), k) == sorted(a, reverse=True)[:k]


def test_k_loudest_perf():
    assert impl.k_loudest(stream(range(1_000_000)), 3) == [999_999, 999_998, 999_997]


def test_running_median_readme():
    assert impl.running_median(stream([5, 15, 1, 3])) == [5, 10.0, 5, 4.0]
    assert impl.running_median(stream([])) == []


def test_running_median_random():
    rng = random.Random(25)
    for _ in range(200):
        a = [rng.randint(0, 30) for _ in range(rng.randint(1, 12))]
        assert impl.running_median(stream(a)) == [
            statistics.median(a[: i + 1]) for i in range(len(a))
        ]


def test_running_median_perf():
    n = 100_000
    out = impl.running_median(stream(range(n)))
    assert out[-1] == (n - 1) / 2


@pytest.mark.parametrize(
    ("meetings", "expected"),
    [([(0, 30), (5, 10), (15, 20)], 2), ([(1, 5), (5, 9)], 1), ([], 0), ([(1, 4)] * 3, 3)],
    ids=["readme", "touching", "empty", "identical"],
)
def test_stretch_min_rooms(meetings, expected):
    assert impl.min_rooms(meetings) == expected


def test_stretch_min_rooms_random():
    rng = random.Random(26)
    for _ in range(300):
        m = [
            (s, s + rng.randint(1, 6))
            for s in (rng.randint(0, 15) for _ in range(rng.randint(0, 8)))
        ]
        want = max((sum(1 for s, e in m if s <= t < e) for t in range(25)), default=0)
        assert impl.min_rooms(m) == want
