import itertools
import random

from data_structures._impl import load

impl = load(__package__)


def expected_merge(logs):
    """Slow but obviously-correct oracle: sort by (timestamp, log index, position)."""
    tagged = [(ts, i, pos, msg) for i, log in enumerate(logs) for pos, (ts, msg) in enumerate(log)]
    return [(ts, msg) for ts, _, _, msg in sorted(tagged)]


def test_readme_example():
    logs = [
        [(1, "BKK: van 3 out"), (5, "BKK: van 3 back")],
        [(2, "CNX: parcel scan"), (5, "CNX: van 1 back"), (9, "CNX: close")],
        [],
        [(1, "HKT: open")],
    ]
    assert list(impl.merge_logs(logs)) == [
        (1, "BKK: van 3 out"),
        (1, "HKT: open"),
        (2, "CNX: parcel scan"),
        (5, "BKK: van 3 back"),
        (5, "CNX: van 1 back"),
        (9, "CNX: close"),
    ]


def test_no_logs():
    assert list(impl.merge_logs([])) == []


def test_all_logs_empty():
    assert list(impl.merge_logs([[], [], []])) == []


def test_single_log_passes_through():
    log = [(1, "a"), (1, "b"), (4, "c")]
    assert list(impl.merge_logs([log])) == log


def test_ties_keep_log_order_then_position():
    logs = [[(5, "x1"), (5, "x2")], [(5, "y1")], [(5, "z1"), (5, "z2")]]
    assert list(impl.merge_logs(logs)) == [
        (5, "x1"),
        (5, "x2"),
        (5, "y1"),
        (5, "z1"),
        (5, "z2"),
    ]


def test_messages_are_never_compared():
    class Opaque:  # no ordering defined: comparing two of these raises TypeError
        pass

    a, b = Opaque(), Opaque()
    out = list(impl.merge_logs([[(1, a)], [(1, b)]]))
    assert out[0][1] is a and out[1][1] is b


def test_accepts_generators():
    logs = [((t, f"g{t}") for t in range(0, 10, 2)), iter([(3, "x"), (7, "y")])]
    assert [ts for ts, _ in impl.merge_logs(logs)] == [0, 2, 3, 4, 6, 7, 8]


def test_is_lazy():
    def huge_log(name, step):
        for i in range(1_000):
            yield (i * step, f"{name}{i}")
        raise AssertionError("merge_logs read too far ahead: it must be lazy")

    merged = impl.merge_logs([huge_log("a", 2), huge_log("b", 3)])
    first = list(itertools.islice(merged, 6))
    assert [ts for ts, _ in first] == [0, 0, 2, 3, 4, 6]


def test_random_logs_match_oracle():
    rng = random.Random(42)
    for _ in range(50):
        k = rng.randint(1, 8)
        logs = []
        for i in range(k):
            times = sorted(rng.randint(0, 20) for _ in range(rng.randint(0, 15)))
            logs.append([(t, f"L{i}-{j}") for j, t in enumerate(times)])
        assert list(impl.merge_logs(logs)) == expected_merge(logs)


def test_many_logs():
    rng = random.Random(7)
    logs = [
        [(t, f"hub{i}") for t in sorted(rng.randint(0, 10**6) for _ in range(20))]
        for i in range(5_000)
    ]
    assert list(impl.merge_logs(logs)) == expected_merge(logs)
