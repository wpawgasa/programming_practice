import random

import pytest

from algorithms._impl import load

impl = load(__package__)


def test_sort_and_count_readme():
    assert impl.sort_and_count([3, 1, 2]) == ([1, 2, 3], 2)
    assert impl.sort_and_count([]) == ([], 0)


def test_sort_and_count_random():
    rng = random.Random(18)
    for _ in range(300):
        a = [rng.randint(0, 9) for _ in range(rng.randint(0, 14))]
        inv = sum(1 for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] > a[j])
        assert impl.sort_and_count(a) == (sorted(a), inv)


def test_sort_and_count_perf():
    n = 100_000
    a = list(range(n, 0, -1))
    s, c = impl.sort_and_count(a)
    assert s == list(range(1, n + 1)) and c == n * (n - 1) // 2


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        ([(1, 5), (8, 12)], [(2, 3), (4, 10)], [(2, 3), (4, 5), (8, 10)]),
        ([], [(1, 2)], []),
        ([(1, 3)], [(3, 5)], []),
        ([(0, 10)], [(0, 10)], [(0, 10)]),
        ([(0, 2), (3, 5), (6, 9)], [(1, 7)], [(1, 2), (3, 5), (6, 7)]),
    ],
    ids=["readme", "empty", "touching", "identical", "one-long"],
)
def test_common_free(a, b, expected):
    assert impl.common_free(a, b) == expected


def test_common_free_random():
    rng = random.Random(19)

    def slots():
        cuts = sorted(rng.sample(range(30), 2 * rng.randint(0, 4)))
        return list(zip(cuts[::2], cuts[1::2], strict=True))

    for _ in range(300):
        a, b = slots(), slots()
        both = [
            t for t in range(30) if any(s <= t < e for s, e in a) and any(s <= t < e for s, e in b)
        ]
        got = impl.common_free(a, b)
        assert [t for s, e in got for t in range(s, e)] == both
        assert all(s < e for s, e in got)


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([1, 3, 2, 3, 1], 2),
        ([2, 4, 3, 5, 1], 3),
        ([], 0),
        ([-5, -3], 1),
        ([3, -1], 1),
        ([-6, -3], 0),
    ],
    ids=["readme", "classic", "empty", "negatives", "mixed", "boundary"],
)
def test_stretch_count_big_drops(values, expected):
    assert impl.count_big_drops(values) == expected


def test_stretch_count_big_drops_random():
    rng = random.Random(20)
    for _ in range(300):
        a = [rng.randint(-8, 8) for _ in range(rng.randint(0, 12))]
        want = sum(1 for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] > 2 * a[j])
        assert impl.count_big_drops(a) == want


def test_stretch_count_big_drops_perf():
    n = 100_000
    assert impl.count_big_drops(list(range(n, 0, -1))) > 0
