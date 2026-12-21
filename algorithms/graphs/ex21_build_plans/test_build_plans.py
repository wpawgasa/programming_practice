import random

import pytest

from algorithms._impl import load

impl = load(__package__)


def assert_topo(n, deps, order):
    assert order is not None and sorted(order) == list(range(n))
    pos = {v: i for i, v in enumerate(order)}
    for u, v in deps:
        assert pos[u] < pos[v], f"{u} must come before {v}"


def test_build_order_readme():
    deps = [(0, 1), (0, 2), (1, 3), (2, 3)]
    assert_topo(4, deps, impl.build_order(4, deps))


@pytest.mark.parametrize(
    ("n", "deps"),
    [(3, [(0, 1), (1, 2), (2, 0)]), (2, [(0, 1), (1, 0)]), (1, [(0, 0)])],
    ids=["triangle", "pair", "self-loop"],
)
def test_build_order_cycle(n, deps):
    assert impl.build_order(n, deps) is None


def test_build_order_random_dags():
    rng = random.Random(52)
    for _ in range(300):
        n = rng.randint(1, 8)
        perm = rng.sample(range(n), n)
        deps = [(perm[i], perm[j]) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.3]
        assert_topo(n, deps, impl.build_order(n, deps))


def test_build_order_perf_long_chain():
    n = 100_000
    deps = [(i, i + 1) for i in range(n - 1)]
    assert impl.build_order(n, deps) == list(range(n))


@pytest.mark.parametrize(
    ("n", "prereqs", "expected"),
    [(4, [(0, 1), (0, 2), (1, 3), (2, 3)], 3), (3, [], 1), (2, [(0, 1), (1, 0)], -1), (1, [], 1)],
    ids=["readme", "independent", "cycle", "single"],
)
def test_min_semesters(n, prereqs, expected):
    assert impl.min_semesters(n, prereqs) == expected


def test_min_semesters_random():
    rng = random.Random(53)
    for _ in range(200):
        n = rng.randint(1, 8)
        perm = rng.sample(range(n), n)
        deps = [(perm[i], perm[j]) for i in range(n) for j in range(i + 1, n) if rng.random() < 0.3]
        level = {}
        for v in perm:  # perm is a topological order
            level[v] = 1 + max((level[u] for u, w in deps if w == v), default=0)
        assert impl.min_semesters(n, deps) == max(level.values())


@pytest.mark.parametrize(
    ("durations", "deps", "expected"),
    [
        ([3, 2, 4, 1], [(0, 2), (1, 2), (2, 3)], 8),
        ([5], [], 5),
        ([1, 1], [(0, 1), (1, 0)], None),
        ([2, 9, 3], [], 9),
    ],
    ids=["readme", "single", "cycle", "parallel"],
)
def test_stretch_project_length(durations, deps, expected):
    assert impl.project_length(durations, deps) == expected
