import random

import pytest

from algorithms._impl import load

impl = load(__package__)


def brute_has_pair(a, t):
    return any(a[i] + a[j] == t for i in range(len(a)) for j in range(i + 1, len(a)))


# ---------- Part A: pair_with_total ----------


@pytest.mark.parametrize(
    ("amounts", "target", "has_pair"),
    [
        ([5, 8, 1, 6, 3, 9], 9, True),
        ([3, 3], 6, True),
        ([3], 6, False),
        ([], 0, False),
        ([2, 7], 100, False),
        ([-4, 10, 14], 10, True),
        ([0, 0, 5], 0, True),
    ],
    ids=["readme", "duplicates", "single", "empty", "none", "negative", "zeros"],
)
def test_pair_with_total(amounts, target, has_pair):
    got = impl.pair_with_total(list(amounts), target)
    if not has_pair:
        assert got is None
    else:
        i, j = got
        assert 0 <= i < j < len(amounts) and amounts[i] + amounts[j] == target


def test_pair_with_total_random():
    rng = random.Random(1)
    for _ in range(500):
        a = [rng.randint(-6, 6) for _ in range(rng.randint(0, 10))]
        t = rng.randint(-10, 10)
        got = impl.pair_with_total(a, t)
        if brute_has_pair(a, t):
            i, j = got
            assert i < j and a[i] + a[j] == t
        else:
            assert got is None


def test_pair_with_total_perf():
    n = 200_000
    a = list(range(0, 4 * n, 4)) + [1, 2]  # only 1 + 2 makes 3
    assert impl.pair_with_total(a, 3) == (n, n + 1)


# ---------- Part B: count_pairs_with_gap ----------


@pytest.mark.parametrize(
    ("values", "k", "expected"),
    [
        ([1, 5, 3, 4, 2], 2, 3),
        ([7, 7, 7], 0, 3),
        ([1, 2], 5, 0),
        ([], 1, 0),
        ([1, 3, 1, 3], 2, 4),
        ([-2, 2, 0], 2, 2),
    ],
    ids=["readme", "k-zero", "none", "empty", "duplicates", "negative"],
)
def test_count_pairs_with_gap(values, k, expected):
    assert impl.count_pairs_with_gap(values, k) == expected


def test_count_pairs_with_gap_random():
    rng = random.Random(2)
    for _ in range(400):
        v = [rng.randint(-5, 5) for _ in range(rng.randint(0, 10))]
        k = rng.randint(0, 4)
        want = sum(1 for i in range(len(v)) for j in range(i + 1, len(v)) if abs(v[i] - v[j]) == k)
        assert impl.count_pairs_with_gap(v, k) == want


def test_count_pairs_with_gap_perf():
    v = [7] * 200_000
    assert impl.count_pairs_with_gap(v, 0) == 200_000 * 199_999 // 2
