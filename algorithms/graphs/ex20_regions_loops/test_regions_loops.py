import random

import pytest

from algorithms._impl import load

impl = load(__package__)


@pytest.mark.parametrize(
    ("grid", "expected"),
    [
        (["##..#", "#...#", "..#.."], 3),
        (["..."], 0),
        (["###", "#.#", "###"], 8),
        (["#"], 1),
    ],
    ids=["readme", "no-land", "ring", "single"],
)
def test_largest_island(grid, expected):
    assert impl.largest_island(grid) == expected


def test_largest_island_perf_one_big_snake():
    rows = []
    for r in range(600):
        if r % 2 == 0:
            rows.append("#" * 600)
        else:
            rows.append(("." * 599 + "#") if r % 4 == 1 else ("#" + "." * 599))
    assert impl.largest_island(rows) == 300 * 600 + 300


def uf_cycle(n, es):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    for u, v in es:
        a, b = find(u), find(v)
        if a == b:
            return True
        parent[a] = b
    return False


@pytest.mark.parametrize(
    ("n", "cables", "expected"),
    [
        (3, [(0, 1), (1, 2), (2, 0)], True),
        (4, [(0, 1), (1, 2), (2, 3)], False),
        (2, [(0, 1), (0, 1)], True),
        (5, [], False),
        (6, [(0, 1), (2, 3), (3, 4), (4, 2)], True),
    ],
    ids=["triangle", "path", "parallel", "no-cables", "second-component"],
)
def test_has_redundant_cable(n, cables, expected):
    assert impl.has_redundant_cable(n, cables) is expected


def test_has_redundant_cable_random():
    rng = random.Random(50)
    for _ in range(300):
        n = rng.randint(1, 7)
        es = [
            (u, v)
            for u, v in ((rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(0, 7)))
            if u != v
        ]
        assert impl.has_redundant_cable(n, es) is uf_cycle(n, es)


def test_has_redundant_cable_perf_long_path():
    n = 100_000
    assert impl.has_redundant_cable(n, [(i, i + 1) for i in range(n - 1)]) is False


def assert_cycle(waits, cyc):
    assert cyc and len(set(cyc)) == len(cyc)
    for a, b in zip(cyc, cyc[1:] + cyc[:1], strict=True):
        assert b in waits.get(a, []), f"{a} does not wait for {b}"


def test_stretch_find_deadlock_readme():
    w = {"A": ["B"], "B": ["C"], "C": ["A"], "D": ["A"]}
    assert_cycle(w, impl.find_deadlock(w))
    assert impl.find_deadlock({"A": ["B", "C"], "B": ["D"], "C": ["D"]}) is None


def test_stretch_find_deadlock_self_wait():
    assert impl.find_deadlock({"X": ["X"]}) == ["X"]


def brute_has_cycle(w, names):
    color = dict.fromkeys(names, 0)

    def dfs(v):
        color[v] = 1
        for u in w[v]:
            if color[u] == 1 or (color[u] == 0 and dfs(u)):
                return True
        color[v] = 2
        return False

    return any(color[p] == 0 and dfs(p) for p in names)


def test_stretch_find_deadlock_random():
    rng = random.Random(51)
    for _ in range(300):
        names = [chr(65 + i) for i in range(rng.randint(1, 6))]
        w = {p: [q for q in names if q != p and rng.random() < 0.25] for p in names}
        got = impl.find_deadlock(w)
        if got is None:
            assert not brute_has_cycle(w, names)
        else:
            assert_cycle(w, got)


def test_stretch_find_deadlock_perf_long_chain():
    n = 100_000
    w = {f"p{i}": [f"p{i + 1}"] for i in range(n)}
    assert impl.find_deadlock(w) is None
    w[f"p{n}"] = ["p0"]
    cyc = impl.find_deadlock(w)
    assert len(cyc) == n + 1
