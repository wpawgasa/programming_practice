import pytest

from algorithms._impl import load

impl = load(__package__)


@pytest.mark.parametrize(
    ("folder", "expected"),
    [
        ([4, [2, [3, 1]], 5], [4, 2, 3, 1, 5]),
        ([[], [[7]]], [7]),
        ([], []),
        ([[[[[9]]]], 1], [9, 1]),
    ],
    ids=["readme", "empty-subfolders", "empty", "deep-first"],
)
def test_flatten(folder, expected):
    assert impl.flatten(folder) == expected


def test_flatten_does_not_share_state_between_calls():
    assert impl.flatten([1]) == [1]
    assert impl.flatten([2]) == [2]


class Mul:
    """A number-like object that counts multiplications."""

    count = 0

    def __init__(self, v):
        self.v = v

    def __mul__(self, other):
        Mul.count += 1
        return Mul(self.v * (other.v if isinstance(other, Mul) else other))

    __rmul__ = __mul__


@pytest.mark.parametrize("n", [0, 1, 2, 3, 10, 31, 64, 1000, 123_456])
def test_fast_pow_value_and_multiplications(n):
    Mul.count = 0
    got = impl.fast_pow(Mul(3), n)
    value = got.v if isinstance(got, Mul) else got
    assert value == 3**n
    assert Mul.count <= 2 * n.bit_length() + 2


@pytest.mark.parametrize(("x", "n"), [(2, 10), (-3, 5), (5, 0), (0, 0), (1.5, 2)])
def test_fast_pow_numbers(x, n):
    assert impl.fast_pow(x, n) == x**n


@pytest.mark.parametrize(
    ("folder", "expected"),
    [([4, [2, [3, 1]], 5], 3), ([], 1), ([1, 2], 1), ([[], []], 2)],
    ids=["readme", "empty", "flat", "empty-subfolders"],
)
def test_stretch_deepest(folder, expected):
    assert impl.deepest(folder) == expected


def test_stretch_deepest_very_deep():
    folder = [1]
    for _ in range(100_000):
        folder = [folder]
    assert impl.deepest(folder) == 100_001
