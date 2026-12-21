import random
from functools import cache

import pytest

from algorithms._impl import load

impl = load(__package__)


def lcs_len(a, b):
    @cache
    def go(i, j):
        if i == len(a) or j == len(b):
            return 0
        if a[i] == b[j]:
            return 1 + go(i + 1, j + 1)
        return max(go(i + 1, j), go(i, j + 1))

    return go(0, 0)


def edit(a, b):
    @cache
    def go(i, j):
        if i == len(a):
            return len(b) - j
        if j == len(b):
            return len(a) - i
        if a[i] == b[j]:
            return go(i + 1, j + 1)
        return 1 + min(go(i + 1, j + 1), go(i + 1, j), go(i, j + 1))

    return go(0, 0)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [("abac", "cab", 5), ("", "xy", 2), ("abc", "abc", 3), ("abc", "def", 6)],
    ids=["readme", "empty", "same", "disjoint"],
)
def test_shortest_merge(a, b, expected):
    assert impl.shortest_merge(a, b) == expected


def test_shortest_merge_random():
    rng = random.Random(38)
    for _ in range(300):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))
        assert impl.shortest_merge(a, b) == len(a) + len(b) - lcs_len(a, b)


def test_shortest_merge_perf():
    a = "ab" * 1_000
    assert impl.shortest_merge(a, a[::-1]) == 2_001


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [("xabcdz", "yzabcdq", 4), ("", "a", 0), ("abc", "xyz", 0), ("aaaa", "aa", 2)],
    ids=["readme", "empty", "none", "repeats"],
)
def test_longest_shared(a, b, expected):
    assert impl.longest_shared(a, b) == expected


def test_longest_shared_random():
    rng = random.Random(39)
    for _ in range(300):
        a = "".join(rng.choice("ab") for _ in range(rng.randint(0, 8)))
        b = "".join(rng.choice("ab") for _ in range(rng.randint(0, 8)))
        want = max(
            [j - i for i in range(len(a)) for j in range(i + 1, len(a) + 1) if a[i:j] in b] or [0]
        )
        assert impl.longest_shared(a, b) == want


def test_longest_shared_perf():
    a = "abcde" * 400
    assert impl.longest_shared(a, "zz" + a[100:1900] + "zz") == 1_800


def test_stretch_suggest_readme():
    words = ["spelling", "spieling", "spell", "sapling", "smiling"]
    assert impl.suggest("speling", words, 1) == ["spelling", "spieling"]
    assert impl.suggest("speling", words, 0) == []


def test_stretch_suggest_random():
    rng = random.Random(40)
    for _ in range(100):
        word = "".join(rng.choice("abc") for _ in range(rng.randint(0, 5)))
        dic = sorted(
            {"".join(rng.choice("abc") for _ in range(rng.randint(0, 6))) for _ in range(15)}
        )
        k = rng.randint(0, 2)
        want = sorted((edit(word, w), w) for w in dic if edit(word, w) <= k)
        assert impl.suggest(word, dic, k) == [w for _, w in want]
