import random
from itertools import combinations, permutations

import pytest

from algorithms._impl import load

impl = load(__package__)


@pytest.mark.parametrize(
    ("text", "expected"),
    [("character", 5), ("", 0), ("a", 1), ("abcba", 5), ("abcd", 1), ("bbbab", 4)],
)
def test_longest_pal_subseq(text, expected):
    assert impl.longest_pal_subseq(text) == expected


def test_longest_pal_subseq_random():
    rng = random.Random(45)
    for _ in range(200):
        s = "".join(rng.choice("abc") for _ in range(rng.randint(1, 9)))
        want = max(k for k in range(1, len(s) + 1) for c in combinations(s, k) if c == c[::-1])
        assert impl.longest_pal_subseq(s) == want


def test_longest_pal_subseq_perf():
    assert impl.longest_pal_subseq("ab" * 300) == 599


def test_assign_readme():
    assert impl.assign([[9, 2, 7], [6, 4, 3], [5, 8, 1]]) == 9
    assert impl.assign([[4]]) == 4


def test_assign_random():
    rng = random.Random(46)
    for _ in range(100):
        n = rng.randint(1, 6)
        c = [[rng.randint(0, 20) for _ in range(n)] for _ in range(n)]
        want = min(sum(c[p][t] for p, t in enumerate(perm)) for perm in permutations(range(n)))
        assert impl.assign(c) == want


def test_assign_perf():
    rng = random.Random(48)
    n = 15
    hidden = rng.sample(range(n), n)  # the only zero-cost assignment
    c = [[0 if t == hidden[p] else rng.randint(1, 9) for t in range(n)] for p in range(n)]
    assert impl.assign(c) == 0


def brute_cuts(length, cuts):
    best = None
    for order in permutations(cuts):
        pieces, total = [(0, length)], 0
        for x in order:
            for k, (a, b) in enumerate(pieces):
                if a < x < b:
                    total += b - a
                    pieces[k : k + 1] = [(a, x), (x, b)]
                    break
        best = total if best is None else min(best, total)
    return best if best is not None else 0


@pytest.mark.parametrize(
    ("length", "cuts", "expected"),
    [(7, [1, 3, 4, 5], 16), (9, [5, 6, 1, 4, 2], 22), (10, [], 0), (10, [5], 10)],
    ids=["readme", "classic", "no-cuts", "one-cut"],
)
def test_stretch_min_cut_cost(length, cuts, expected):
    assert impl.min_cut_cost(length, cuts) == expected


def test_stretch_min_cut_cost_random():
    rng = random.Random(47)
    for _ in range(100):
        length = rng.randint(2, 12)
        cuts = rng.sample(range(1, length), rng.randint(0, min(5, length - 1)))
        assert impl.min_cut_cost(length, cuts) == brute_cuts(length, cuts)


def test_stretch_min_cut_cost_perf():
    assert impl.min_cut_cost(1_000, list(range(10, 1_000, 10))) > 0
