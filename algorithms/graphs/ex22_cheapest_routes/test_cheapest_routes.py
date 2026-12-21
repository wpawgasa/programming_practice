import random
from itertools import permutations

import pytest

from algorithms._impl import load

impl = load(__package__)


def floyd(n, edges):
    inf = float("inf")
    d = [[0 if i == j else inf for j in range(n)] for i in range(n)]
    for u, v, w in edges:
        d[u][v] = min(d[u][v], w)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    return d


@pytest.mark.parametrize(
    ("n", "links", "src", "expected"),
    [
        (4, [(1, 0, 1), (1, 2, 1), (2, 3, 1)], 1, 2),
        (2, [(0, 1, 5)], 1, -1),
        (1, [], 0, 0),
        (3, [(0, 1, 4), (0, 2, 1), (2, 1, 1)], 0, 2),
    ],
    ids=["readme", "unreachable", "alone", "detour-is-faster"],
)
def test_signal_time(n, links, src, expected):
    assert impl.signal_time(n, links, src) == expected


def test_signal_time_random():
    rng = random.Random(54)
    for _ in range(200):
        n = rng.randint(1, 7)
        links = [
            (rng.randrange(n), rng.randrange(n), rng.randint(0, 9))
            for _ in range(rng.randint(0, 14))
        ]
        s = rng.randrange(n)
        d = floyd(n, links)[s]
        want = -1 if any(x == float("inf") for x in d) else max(d)
        assert impl.signal_time(n, links, s) == want


def test_signal_time_perf():
    n = 100_000
    links = [(i, i + 1, 1) for i in range(n - 1)] + [(0, i, 10**6) for i in range(1, n, 7)]
    assert impl.signal_time(n, links, 0) == n - 1


@pytest.mark.parametrize(
    ("heights", "expected"),
    [
        ([[1, 2, 2], [3, 8, 2], [5, 3, 5]], 2),
        ([[7]], 0),
        ([[1, 10, 6, 7, 9, 10, 4, 9]], 9),
        ([[1, 2], [3, 4]], 2),
    ],
    ids=["readme", "single", "one-row", "square"],
)
def test_min_effort(heights, expected):
    assert impl.min_effort(heights) == expected


def test_min_effort_perf():
    n = 300
    h = [[(r * 7 + c * 13) % 10 for c in range(n)] for r in range(n)]
    assert 0 < impl.min_effort(h) <= 9


def brute_stops(n, flights, src, dst, k):
    best = -1
    cost = {(u, v): min(w for a, b, w in flights if (a, b) == (u, v)) for u, v, _ in flights}
    others = [x for x in range(n) if x not in (src, dst)]
    for m in range(0, min(k, len(others)) + 1):
        for mid in permutations(others, m):
            path = (src, *mid, dst)
            if all((a, b) in cost for a, b in zip(path, path[1:], strict=False)):
                total = sum(cost[(a, b)] for a, b in zip(path, path[1:], strict=False))
                best = total if best < 0 else min(best, total)
    return best


def test_stretch_cheapest_with_stops_readme():
    flights = [(0, 1, 100), (1, 2, 100), (0, 2, 500)]
    assert impl.cheapest_with_stops(3, flights, 0, 2, 1) == 200
    assert impl.cheapest_with_stops(3, flights, 0, 2, 0) == 500


def test_stretch_dijkstra_trap():
    # cheapest path to 2 uses many stops; the constrained answer must ignore it
    flights = [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (0, 2, 50), (2, 4, 50)]
    assert impl.cheapest_with_stops(5, flights, 0, 4, 1) == 100
    assert impl.cheapest_with_stops(5, flights, 0, 4, 3) == 4


def test_stretch_cheapest_with_stops_random():
    rng = random.Random(55)
    for _ in range(200):
        n = rng.randint(2, 6)
        fl = [
            (u, v, rng.randint(1, 20))
            for u, v in ((rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 12)))
            if u != v
        ]
        s, t = rng.sample(range(n), 2)
        k = rng.randint(0, 3)
        assert impl.cheapest_with_stops(n, fl, s, t, k) == brute_stops(n, fl, s, t, k)
