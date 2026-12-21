import random
from itertools import combinations, permutations

import pytest

from algorithms._impl import load

impl = load(__package__)


def lis_len(a):
    end = [1] * len(a)
    for i in range(len(a)):
        for j in range(i):
            if a[j] < a[i]:
                end[i] = max(end[i], end[j] + 1)
    return max(end, default=0)


def test_max_nesting_readme():
    assert impl.max_nesting([(5, 4), (6, 4), (6, 7), (2, 3)]) == 3
    assert impl.max_nesting([]) == 0
    assert impl.max_nesting([(1, 1), (1, 1)]) == 1


def test_max_nesting_random():
    rng = random.Random(41)
    for _ in range(150):
        bx = [(rng.randint(1, 5), rng.randint(1, 5)) for _ in range(rng.randint(1, 6))]
        best = 0
        for k in range(1, len(bx) + 1):
            for p in permutations(bx, k):
                if all(p[i][0] < p[i + 1][0] and p[i][1] < p[i + 1][1] for i in range(k - 1)):
                    best = max(best, k)
        assert impl.max_nesting(bx) == best


def test_max_nesting_perf():
    boxes = [(i, i) for i in range(100_000, 0, -1)]
    assert impl.max_nesting(boxes) == 100_000


@pytest.mark.parametrize(
    ("values", "expected"),
    [([1, 101, 2, 3, 100, 4, 5], 106), ([5], 5), ([3, 2, 1], 3), ([], 0)],
    ids=["readme", "single", "decreasing", "empty"],
)
def test_best_rising_sum(values, expected):
    assert impl.best_rising_sum(values) == expected


def test_best_rising_sum_random():
    rng = random.Random(42)
    for _ in range(200):
        a = [rng.randint(1, 9) for _ in range(rng.randint(1, 8))]
        want = max(
            sum(c)
            for k in range(1, len(a) + 1)
            for c in combinations(a, k)
            if all(c[i] < c[i + 1] for i in range(k - 1))
        )
        assert impl.best_rising_sum(a) == want


def assert_is_lis(a, s):
    it = iter(a)
    assert all(x in it for x in s), "not a subsequence"
    assert all(x < y for x, y in zip(s, s[1:], strict=False)), "not strictly increasing"


def test_stretch_longest_rise_readme():
    a = [3, 10, 2, 1, 20, 4, 6, 7, 5]
    s = impl.longest_rise(a)
    assert_is_lis(a, s)
    assert len(s) == 4
    assert impl.longest_rise([]) == []


def test_stretch_longest_rise_random():
    rng = random.Random(43)
    for _ in range(300):
        a = [rng.randint(0, 12) for _ in range(rng.randint(0, 12))]
        s = impl.longest_rise(a)
        assert_is_lis(a, s)
        assert len(s) == lis_len(a)


def test_stretch_longest_rise_perf():
    rng = random.Random(44)
    a = [rng.randint(0, 10**9) for _ in range(100_000)]
    s = impl.longest_rise(a)
    assert_is_lis(a, s)
    assert len(s) > 500
