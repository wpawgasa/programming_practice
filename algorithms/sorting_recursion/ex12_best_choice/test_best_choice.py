import random
from collections import deque
from itertools import combinations, permutations

import pytest

from algorithms._impl import load

impl = load(__package__)


def test_min_inspections_readme():
    assert impl.min_inspections([(1, 6), (2, 8), (7, 12), (10, 16)]) == 2
    assert impl.min_inspections([]) == 0
    assert impl.min_inspections([(1, 3), (3, 5)]) == 1


def test_min_inspections_random():
    rng = random.Random(28)
    for _ in range(200):
        w = [
            (s, s + rng.randint(0, 4))
            for s in (rng.randint(0, 10) for _ in range(rng.randint(1, 6)))
        ]
        pts = sorted({e for _, e in w})
        best = min(
            k
            for k in range(1, len(pts) + 1)
            for c in combinations(pts, k)
            if all(any(s <= t <= e for t in c) for s, e in w)
        )
        assert impl.min_inspections(w) == best


def test_feed_team_readme():
    assert impl.feed_team([1, 2, 3], [1, 1]) == 1
    assert impl.feed_team([1, 2], [1, 2, 3]) == 2
    assert impl.feed_team([], [1]) == 0


def test_feed_team_random():
    rng = random.Random(29)
    for _ in range(200):
        n = [rng.randint(1, 5) for _ in range(rng.randint(0, 4))]
        s = [rng.randint(1, 5) for _ in range(rng.randint(0, 4))]
        best = 0
        for perm in permutations(list(range(len(s))) + [None] * len(n), len(n)):
            best = max(best, sum(1 for i, j in enumerate(perm) if j is not None and s[j] >= n[i]))
        assert impl.feed_team(n, s) == best


def bfs_hops(reach):
    n = len(reach)
    dist = {0: 0}
    q = deque([0])
    while q:
        i = q.popleft()
        for j in range(i + 1, min(n, i + reach[i] + 1)):
            if j not in dist:
                dist[j] = dist[i] + 1
                q.append(j)
    return dist.get(n - 1, -1)


@pytest.mark.parametrize(
    ("reach", "expected"),
    [([2, 3, 1, 1, 4], 2), ([3, 2, 1, 0, 4], -1), ([0], 0), ([1, 1, 1], 2), ([5, 0, 0], 1)],
    ids=["readme", "stuck", "single", "steps", "one-jump"],
)
def test_stretch_fewest_hops(reach, expected):
    assert impl.fewest_hops(reach) == expected


def test_stretch_fewest_hops_random():
    rng = random.Random(30)
    for _ in range(400):
        r = [rng.randint(0, 3) for _ in range(rng.randint(1, 10))]
        assert impl.fewest_hops(r) == bfs_hops(r)


def test_stretch_fewest_hops_perf():
    n = 1_000_000
    assert impl.fewest_hops([1] * n) == n - 1
