import pytest

from data_structures._impl import load

impl = load(__package__)


def run(limit, window_ms, times):
    limiter = impl.RateLimiter(limit, window_ms)
    return [limiter.allow(t) for t in times]


def test_readme_example():
    times = [0, 100, 200, 300, 1000, 1050, 1100]
    assert run(3, 1000, times) == [True, True, True, False, True, False, True]


def test_limit_one():
    assert run(1, 10, [0, 5, 9, 10, 15, 20]) == [True, False, False, True, False, True]


def test_same_timestamp_burst():
    assert run(2, 1000, [7, 7, 7, 7]) == [True, True, False, False]


def test_boundary_is_exclusive_on_the_old_side():
    # A request at 0 is outside the window (t - window_ms, t] when t == window_ms.
    assert run(1, 500, [0, 499, 500]) == [True, False, True]


def test_rejected_requests_do_not_count():
    # If the rejected request at 50 were remembered, the request at 100 would fail.
    assert run(1, 100, [0, 50, 100, 110]) == [True, False, True, False]
    assert run(2, 100, [0, 50, 60, 120, 155]) == [True, True, False, True, True]


def test_long_gap_clears_everything():
    assert run(3, 1000, [0, 1, 2, 10**9, 10**9, 10**9, 10**9]) == [
        True,
        True,
        True,
        True,
        True,
        True,
        False,
    ]


@pytest.mark.parametrize(("limit", "window_ms"), [(0, 1000), (3, 0), (-1, 10)])
def test_invalid_arguments(limit, window_ms):
    with pytest.raises(ValueError):
        impl.RateLimiter(limit, window_ms)


def test_large_stream():
    # One request per ms: in every 1000 ms block only the first 100 are allowed.
    limiter = impl.RateLimiter(100, 1000)
    allowed = [t for t in range(200_000) if limiter.allow(t)]
    assert len(allowed) == 20_000
    assert all(t % 1000 < 100 for t in allowed)
