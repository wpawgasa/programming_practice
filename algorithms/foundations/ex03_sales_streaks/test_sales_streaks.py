import random
from collections import Counter

import pytest

from algorithms._impl import load

impl = load(__package__)


# ---------- Part A ----------


@pytest.mark.parametrize(
    ("sales", "quota", "expected"),
    [([2, 3, 1, 2, 4, 3], 7, 2), ([1, 1, 1], 5, 0), ([], 1, 0), ([9], 9, 1), ([0, 0, 5], 5, 1)],
    ids=["readme", "unreachable", "empty", "single", "zeros"],
)
def test_shortest_quota(sales, quota, expected):
    assert impl.shortest_quota(sales, quota) == expected


def test_shortest_quota_random():
    rng = random.Random(6)
    for _ in range(400):
        a = [rng.randint(0, 6) for _ in range(rng.randint(0, 10))]
        q = rng.randint(1, 15)
        lens = [j - i for i in range(len(a)) for j in range(i + 1, len(a) + 1) if sum(a[i:j]) >= q]
        assert impl.shortest_quota(a, q) == (min(lens) if lens else 0)


def test_shortest_quota_perf():
    a = [1] * 100_000
    assert impl.shortest_quota(a, 50_000) == 50_000


# ---------- Part B ----------


@pytest.mark.parametrize(
    ("days", "k", "expected"),
    [([1, 1, 0, 0, 1, 1, 1, 0, 1], 1, 5), ([0, 0], 0, 0), ([], 2, 0), ([0, 0], 5, 2)],
    ids=["readme", "no-excuses", "empty", "k-larger"],
)
def test_longest_with_k_bad(days, k, expected):
    assert impl.longest_with_k_bad(days, k) == expected


def test_longest_with_k_bad_random():
    rng = random.Random(7)
    for _ in range(400):
        a = [rng.randint(0, 1) for _ in range(rng.randint(0, 12))]
        k = rng.randint(0, 3)
        runs = [j - i for i in range(len(a)) for j in range(i, len(a) + 1) if a[i:j].count(0) <= k]
        assert impl.longest_with_k_bad(a, k) == max(runs, default=0)


def test_longest_with_k_bad_perf():
    a = [1, 0] * 50_000
    assert impl.longest_with_k_bad(a, 25_000) == 50_001


# ---------- Part C (stretch) ----------


@pytest.mark.parametrize(
    ("text", "required", "expected"),
    [
        ("ADOBECODEBANC", "ABC", "BANC"),
        ("aa", "aa", "aa"),
        ("a", "aa", ""),
        ("abc", "", ""),
        ("abab", "ab", "ab"),
        ("xyz", "q", ""),
    ],
    ids=["readme", "repeats", "not-enough", "empty-required", "leftmost", "missing-char"],
)
def test_stretch_smallest_cover(text, required, expected):
    assert impl.smallest_cover(text, required) == expected


def test_stretch_smallest_cover_random():
    rng = random.Random(8)
    for _ in range(300):
        t = "".join(rng.choice("abc") for _ in range(rng.randint(0, 9)))
        r = "".join(rng.choice("abc") for _ in range(rng.randint(1, 3)))
        need = Counter(r)
        best = ""
        for length in range(1, len(t) + 1):
            for i in range(len(t) - length + 1):
                if not need - Counter(t[i : i + length]):
                    best = t[i : i + length]
                    break
            if best:
                break
        assert impl.smallest_cover(t, r) == best


def test_stretch_smallest_cover_perf():
    t = "a" * 100_000 + "b"
    assert impl.smallest_cover(t, "ab") == "ab"
