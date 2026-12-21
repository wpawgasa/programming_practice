import random
from itertools import combinations, permutations

import pytest

from algorithms._impl import load

impl = load(__package__)


def test_exact_orders_readme():
    assert impl.exact_orders([10, 1, 2, 7, 6, 1, 5], 8) == [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
    assert impl.exact_orders([], 3) == []


def test_exact_orders_random():
    rng = random.Random(27)
    for _ in range(150):
        p = [rng.randint(1, 6) for _ in range(rng.randint(0, 7))]
        t = rng.randint(1, 12)
        want = sorted(
            {tuple(sorted(c)) for k in range(len(p) + 1) for c in combinations(p, k) if sum(c) == t}
        )
        assert impl.exact_orders(p, t) == [list(c) for c in want]


def test_exact_orders_perf_prunes():
    prices = [1] * 30
    assert impl.exact_orders(prices, 30) == [[1] * 30]


@pytest.mark.parametrize("word", ["aab", "", "abc", "aabb", "zzz", "abca"])
def test_seatings(word):
    assert impl.seatings(word) == sorted({"".join(p) for p in permutations(word)})


def test_seatings_perf_duplicates():
    assert impl.seatings("aaaaaaaaab") == sorted("a" * i + "b" + "a" * (9 - i) for i in range(10))


BOARD = ["ABCE", "SFCS", "ADEE"]


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("ABCCED", True),
        ("SEE", True),
        ("ABCB", False),
        ("A", True),
        ("Z", False),
        ("ASADFBCCEESE", True),
    ],
    ids=["readme", "short", "reuse", "single", "missing", "long"],
)
def test_stretch_find_word(word, expected):
    assert impl.find_word(BOARD, word) is expected


def test_stretch_find_word_pruning():
    board = ["AAAAAA"] * 6
    assert impl.find_word(board, "A" * 15 + "B") is False
