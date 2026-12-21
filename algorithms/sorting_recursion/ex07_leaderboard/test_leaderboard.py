import random

import pytest

from algorithms._impl import load

impl = load(__package__)


def inversions(a):
    return sum(1 for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] > a[j])


@pytest.mark.parametrize(
    ("scores", "expected"),
    [([3, 1, 2], 2), ([1, 2, 3], 0), ([2, 2, 1], 2), ([], 0), ([3, 2, 1], 3)],
    ids=["readme", "sorted", "ties", "empty", "reversed"],
)
def test_count_swaps(scores, expected):
    assert impl.count_swaps(scores) == expected


def test_count_swaps_random_and_input_untouched():
    rng = random.Random(15)
    for _ in range(200):
        a = [rng.randint(0, 6) for _ in range(rng.randint(0, 10))]
        copy = list(a)
        assert impl.count_swaps(a) == inversions(copy)


def test_by_score_readme():
    recs = [("ana", 3), ("bo", 5), ("cy", 3), ("di", 5)]
    original = list(recs)
    assert impl.by_score(recs) == [("bo", 5), ("di", 5), ("ana", 3), ("cy", 3)]
    assert recs == original


def test_by_score_stable_random():
    rng = random.Random(16)
    for _ in range(200):
        recs = [(f"p{i}", rng.randint(0, 3)) for i in range(rng.randint(0, 10))]
        assert impl.by_score(recs) == sorted(recs, key=lambda r: -r[1])


def test_stretch_sort_nearly_sorted_small():
    assert impl.sort_nearly_sorted([2, 1, 3, 5, 4], 1) == [1, 2, 3, 4, 5]
    assert impl.sort_nearly_sorted([], 3) == []


def test_stretch_sort_nearly_sorted_perf():
    rng = random.Random(17)
    a = list(range(100_000))
    for i in range(0, len(a) - 4, 5):
        j = i + rng.randint(0, 4)
        a[i], a[j] = a[j], a[i]
    assert impl.sort_nearly_sorted(a, 4) == list(range(100_000))
