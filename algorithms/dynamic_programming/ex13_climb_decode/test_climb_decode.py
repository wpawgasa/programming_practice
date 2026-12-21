import random
from itertools import product

import pytest

from algorithms._impl import load

impl = load(__package__)


@pytest.mark.parametrize(
    ("tolls", "expected"),
    [([10, 15, 20], 15), ([1, 100, 1, 1, 1, 100, 1, 1, 100, 1], 6), ([], 0), ([5], 0), ([5, 1], 1)],
    ids=["readme", "long", "empty", "skip-only-step", "land-on-second"],
)
def test_cheapest_climb(tolls, expected):
    assert impl.cheapest_climb(tolls) == expected


def brute_climb(c):
    best = float("inf")
    for moves in product([1, 2], repeat=len(c) + 1):
        pos, tot = -1, 0
        for m in moves:
            pos += m
            if pos >= len(c):
                best = min(best, tot)
                break
            tot += c[pos]
    return best


def test_cheapest_climb_random():
    rng = random.Random(31)
    for _ in range(200):
        c = [rng.randint(0, 9) for _ in range(rng.randint(0, 7))]
        assert impl.cheapest_climb(c) == brute_climb(c)


def test_cheapest_climb_perf():
    assert impl.cheapest_climb([1] * 100_000) == 50_000


@pytest.mark.parametrize(
    ("digits", "expected"),
    [("226", 3), ("10", 1), ("06", 0), ("", 1), ("0", 0), ("11106", 2), ("27", 1), ("100", 0)],
)
def test_decodings(digits, expected):
    assert impl.decodings(digits) == expected


def brute_decode(s):
    if not s:
        return 1
    total = brute_decode(s[1:]) if s[0] != "0" else 0
    if len(s) >= 2 and s[0] != "0" and int(s[:2]) <= 26:
        total += brute_decode(s[2:])
    return total


def test_decodings_random():
    rng = random.Random(32)
    for _ in range(300):
        s = "".join(rng.choice("0123456") for _ in range(rng.randint(0, 9)))
        assert impl.decodings(s) == brute_decode(s)


def test_decodings_perf():
    assert impl.decodings("1" * 100_000) > 0


def brute_no_double(n):
    total = 0
    for k in range(n + 1):
        for moves in product([1, 2], repeat=k):
            if sum(moves) == n and all(
                not (a == b == 2) for a, b in zip(moves, moves[1:], strict=False)
            ):
                total += 1
    return total


@pytest.mark.parametrize("n", range(0, 11))
def test_stretch_climbs_without_double_twos(n):
    assert impl.climbs_without_double_twos(n) == brute_no_double(n)


def test_stretch_climbs_without_double_twos_perf():
    assert impl.climbs_without_double_twos(10_000) > 0
