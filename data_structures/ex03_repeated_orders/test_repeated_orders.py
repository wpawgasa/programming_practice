import pytest

from data_structures._impl import load

impl = load(__package__)


def stream(items):
    """A one-shot generator, so solutions can't index or call len()."""
    yield from items


# ---------- Part A: first_repeat ----------


@pytest.mark.parametrize(
    ("ids", "expected"),
    [
        (["A7", "B2", "C9", "B2", "A7"], "B2"),
        (["A7", "B2", "C9"], None),
        (["a7", "A7"], None),
        ([], None),
        (["X", "X"], "X"),
        (["P1", "P2", "P3", "P1", "P2"], "P1"),
    ],
    ids=["readme", "no-repeat", "case-sensitive", "empty", "adjacent", "earliest-repeat"],
)
def test_first_repeat(ids, expected):
    assert impl.first_repeat(stream(ids)) == expected


def test_first_repeat_stops_reading_once_found():
    def guarded():
        yield from ["A", "B", "A"]
        raise AssertionError("read past the answer")

    assert impl.first_repeat(guarded()) == "A"


def test_first_repeat_large():
    ids = [f"ORD-{i}" for i in range(1_000_000)] + ["ORD-0"]
    assert impl.first_repeat(stream(ids)) == "ORD-0"


# ---------- Part B: first_unique ----------


@pytest.mark.parametrize(
    ("ids", "expected"),
    [
        (["A", "B", "A", "C", "B"], "C"),
        (["A", "B", "A", "B"], None),
        ([], None),
        (["solo"], "solo"),
        (["Z", "Y", "X"], "Z"),
        (["A", "A", "A", "B"], "B"),
    ],
    ids=["readme", "none-unique", "empty", "single", "all-unique", "triple-repeat"],
)
def test_first_unique(ids, expected):
    assert impl.first_unique(stream(ids)) == expected


def test_first_unique_large():
    ids = [f"ORD-{i}" for i in range(500_000)] * 2 + ["LATE"]
    assert impl.first_unique(stream(ids)) == "LATE"
