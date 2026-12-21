import random

import pytest

from algorithms._impl import load

impl = load(__package__)


def test_nearest_exit_readme():
    assert impl.nearest_exit(["E..#", ".#..", "...E"]) == [
        [0, 1, 2, -1],
        [1, -1, 2, 1],
        [2, 2, 1, 0],
    ]


def test_nearest_exit_unreachable_and_no_exit():
    assert impl.nearest_exit([".#E"]) == [[-1, -1, 0]]
    assert impl.nearest_exit(["..", ".."]) == [[-1, -1], [-1, -1]]


def brute_nearest(grid):
    rows, cols = len(grid), len(grid[0])
    exits = [(r, c) for r in range(rows) for c in range(cols) if grid[r][c] == "E"]
    out = []
    for r in range(rows):
        row = []
        for c in range(cols):
            if grid[r][c] == "#":
                row.append(-1)
                continue
            dist, frontier, seen = 0, [(r, c)], {(r, c)}
            found = -1
            while frontier and found < 0:
                if any(p in exits for p in frontier):
                    found = dist
                    break
                nxt = []
                for y, x in frontier:
                    for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                        if (
                            0 <= ny < rows
                            and 0 <= nx < cols
                            and grid[ny][nx] != "#"
                            and (ny, nx) not in seen
                        ):
                            seen.add((ny, nx))
                            nxt.append((ny, nx))
                frontier, dist = nxt, dist + 1
            row.append(found)
        out.append(row)
    return out


def test_nearest_exit_random():
    rng = random.Random(49)
    for _ in range(100):
        r, c = rng.randint(1, 5), rng.randint(1, 5)
        grid = ["".join(rng.choice("..#E") for _ in range(c)) for _ in range(r)]
        assert impl.nearest_exit(grid) == brute_nearest(grid)


def test_nearest_exit_perf_many_exits():
    grid = ["E" + "." * 498 + "E"] * 500
    out = impl.nearest_exit(grid)
    assert out[0][250] == 249 and out[499][1] == 1


@pytest.mark.parametrize(
    ("start", "end", "words", "expected"),
    [
        ("cold", "warm", ["cord", "card", "ward", "warm", "word", "worm"], 4),
        ("abc", "xyz", ["xyz"], -1),
        ("a", "c", ["c"], 1),
        ("same", "same", ["same"], 0),
        ("hit", "cog", ["hot", "dot", "dog", "lot", "log"], -1),
    ],
    ids=["readme", "unreachable", "one-letter", "already-there", "end-not-in-list"],
)
def test_ladder(start, end, words, expected):
    assert impl.ladder(start, end, words) == expected


def test_ladder_perf():
    words = [
        f"{a}{b}{c}"
        for a in "abcdefghijklmnopqrstuvwxyz"
        for b in "abcdefghij"
        for c in "abcdefghij"
    ]
    assert impl.ladder("aaa", "zjj", words) == 3


@pytest.mark.parametrize(
    ("deadends", "target", "expected"),
    [
        (["0201", "0101", "0102", "1212", "2002"], "0202", 6),
        (["8888"], "0009", 1),
        (["8887", "8889", "8878", "8898", "8788", "8988", "7888", "9888"], "8888", -1),
        (["0000"], "8888", -1),
        ([], "0000", 0),
    ],
    ids=["readme", "wrap-around", "walled-in", "start-jammed", "already-open"],
)
def test_stretch_open_lock(deadends, target, expected):
    assert impl.open_lock(deadends, target) == expected
