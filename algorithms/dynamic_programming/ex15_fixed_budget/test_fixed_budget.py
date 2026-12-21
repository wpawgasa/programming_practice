import random
from itertools import combinations

import pytest

from algorithms._impl import load

impl = load(__package__)


@pytest.mark.parametrize(
    ("amounts", "expected"),
    [([1, 5, 11, 5], True), ([1, 2, 3, 5], False), ([], True), ([2], False), ([3, 3], True)],
    ids=["readme", "readme-false", "empty", "single", "pair"],
)
def test_even_split(amounts, expected):
    assert impl.even_split(amounts) is expected


def test_even_split_random():
    rng = random.Random(35)
    for _ in range(300):
        a = [rng.randint(1, 9) for _ in range(rng.randint(0, 8))]
        t = sum(a)
        want = t % 2 == 0 and any(
            sum(c) * 2 == t for k in range(len(a) + 1) for c in combinations(a, k)
        )
        assert impl.even_split(a) is want


def test_even_split_perf():
    a = [97] * 100 + [3] * 100
    assert impl.even_split(a) is True


def test_count_baskets_readme():
    assert impl.count_baskets([2, 3, 5, 6, 8, 10], 10) == 3
    assert impl.count_baskets([], 0) == 1
    assert impl.count_baskets([1, 1], 1) == 2


def test_count_baskets_random():
    rng = random.Random(36)
    for _ in range(300):
        a = [rng.randint(1, 6) for _ in range(rng.randint(0, 8))]
        b = rng.randint(0, 15)
        want = sum(1 for k in range(len(a) + 1) for c in combinations(a, k) if sum(c) == b)
        assert impl.count_baskets(a, b) == want


def test_count_baskets_perf():
    assert (
        impl.count_baskets([1] * 200, 100)
        == 90548514656103281165404177077484163874504589675413336841320
    )


def brute_pack(items, cap):
    best = 0
    for k in range(len(items) + 1):
        for c in combinations(range(len(items)), k):
            if sum(items[i][0] for i in c) <= cap:
                best = max(best, sum(items[i][1] for i in c))
    return best


def test_stretch_best_pack_readme():
    assert impl.best_pack([(1, 1), (3, 4), (4, 5), (5, 7)], 7) == (9, [1, 2])
    assert impl.best_pack([], 5) == (0, [])


def test_stretch_best_pack_random():
    rng = random.Random(37)
    for _ in range(300):
        items = [(rng.randint(1, 6), rng.randint(0, 9)) for _ in range(rng.randint(0, 7))]
        cap = rng.randint(0, 12)
        value, chosen = impl.best_pack(items, cap)
        assert value == brute_pack(items, cap)
        assert chosen == sorted(set(chosen))
        assert sum(items[i][0] for i in chosen) <= cap
        assert sum(items[i][1] for i in chosen) == value
