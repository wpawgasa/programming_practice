import random
from itertools import combinations

import pytest

from algorithms._impl import load

impl = load(__package__)


def components(n, pairs):
    adj = [[] for _ in range(n)]
    for a, b in pairs:
        adj[a].append(b)
        adj[b].append(a)
    seen, count = [False] * n, 0
    for s in range(n):
        if not seen[s]:
            count += 1
            seen[s] = True
            stack = [s]
            while stack:
                v = stack.pop()
                for u in adj[v]:
                    if not seen[u]:
                        seen[u] = True
                        stack.append(u)
    return count


def test_groups_over_time_readme():
    assert impl.groups_over_time(5, [(0, 1), (1, 2), (3, 4), (0, 2)]) == [4, 3, 2, 2]
    assert impl.groups_over_time(3, []) == []


def test_groups_over_time_random():
    rng = random.Random(57)
    for _ in range(200):
        n = rng.randint(1, 8)
        fr = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 10))]
        assert impl.groups_over_time(n, fr) == [components(n, fr[: i + 1]) for i in range(len(fr))]


def test_groups_over_time_perf():
    n = 100_000
    fr = [(i, i + 1) for i in range(n - 1)] + [(0, n - 1)] * 100_000
    out = impl.groups_over_time(n, fr)
    assert out[-1] == 1 and out[0] == n - 1


@pytest.mark.parametrize(
    ("n", "cables", "expected"),
    [
        (4, [(0, 1), (1, 2), (2, 0), (2, 3)], (2, 0)),
        (3, [(0, 1), (1, 2)], None),
        (2, [(0, 1), (1, 0)], (1, 0)),
        (3, [(0, 0)], (0, 0)),
    ],
    ids=["readme", "tree", "parallel", "self-loop"],
)
def test_first_redundant(n, cables, expected):
    assert impl.first_redundant(n, cables) == expected


def brute_mst(n, cables):
    best = None
    for c in combinations(cables, n - 1):
        if components(n, [(u, v) for u, v, _ in c]) == 1:
            s = sum(w for _, _, w in c)
            best = s if best is None else min(best, s)
    return best


def test_stretch_cheapest_network_readme():
    assert impl.cheapest_network(4, [(0, 1, 4), (0, 2, 2), (2, 1, 1), (1, 3, 5), (2, 3, 8)]) == 8
    assert impl.cheapest_network(3, [(0, 1, 1)]) is None
    assert impl.cheapest_network(1, []) == 0


def test_stretch_cheapest_network_random():
    rng = random.Random(58)
    for _ in range(150):
        n = rng.randint(2, 6)
        cables = [
            (u, v, rng.randint(1, 9)) for u, v in combinations(range(n), 2) if rng.random() < 0.7
        ]
        assert impl.cheapest_network(n, cables) == brute_mst(n, cables)
