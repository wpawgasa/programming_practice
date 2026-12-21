import random
from itertools import combinations

import pytest

from algorithms._impl import load

impl = load(__package__)


@pytest.mark.parametrize(
    ("text", "words", "expected"),
    [
        ("applepenapple", {"apple", "pen"}, True),
        ("catsandog", {"cats", "dog", "sand", "and", "cat"}, False),
        ("", {"a"}, True),
        ("aaaa", {"aa", "aaa"}, True),
        ("ab", set(), False),
    ],
    ids=["readme", "readme-false", "empty", "overlapping", "no-words"],
)
def test_can_split(text, words, expected):
    assert impl.can_split(text, words) is expected


def test_can_split_perf_backtracking_trap():
    text = "a" * 2_000 + "b"
    words = {"a" * k for k in range(1, 11)}
    assert impl.can_split(text, words) is False


@pytest.mark.parametrize(
    ("profits", "expected"),
    [([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6), ([-3, -1, -2], -1), ([5], 5), ([1, 2, 3], 6)],
    ids=["readme", "all-negative", "single", "all-positive"],
)
def test_best_stretch(profits, expected):
    assert impl.best_stretch(profits) == expected


def test_best_stretch_random():
    rng = random.Random(33)
    for _ in range(300):
        a = [rng.randint(-6, 6) for _ in range(rng.randint(1, 9))]
        want = max(sum(a[i:j]) for i in range(len(a)) for j in range(i + 1, len(a) + 1))
        assert impl.best_stretch(a) == want


def test_best_stretch_perf():
    assert impl.best_stretch([1, -1] * 50_000 + [3]) == 3


def brute_circle(v):
    n = len(v)
    best = 0
    for k in range(n + 1):
        for c in combinations(range(n), k):
            s = set(c)
            if all((i + 1) % n not in s for i in s) or n == 1:
                best = max(best, sum(v[i] for i in c))
    return best


@pytest.mark.parametrize(
    ("values", "expected"),
    [([2, 3, 2], 3), ([1, 2, 3, 1], 4), ([5], 5), ([], 0), ([4, 1], 4)],
    ids=["readme", "readme-2", "single", "empty", "pair"],
)
def test_stretch_best_haul_circle(values, expected):
    assert impl.best_haul_circle(values) == expected


def test_stretch_best_haul_circle_random():
    rng = random.Random(34)
    for _ in range(300):
        v = [rng.randint(0, 9) for _ in range(rng.randint(0, 8))]
        assert impl.best_haul_circle(v) == brute_circle(v)
