import pytest

from data_structures._impl import load

impl = load(__package__)

LINES = {
    "Red": ["Harbor", "Market", "Central", "Museum", "Airport"],
    "Blue": ["University", "Central", "Stadium", "Park"],
    "Green": ["Harbor", "Old Town", "Park"],
    "Yellow": ["Depot", "Yard"],
}


def neighbours(lines):
    adj = {}
    for stations in lines.values():
        for s in stations:
            adj.setdefault(s, set())
        for a, b in zip(stations, stations[1:], strict=False):
            adj[a].add(b)
            adj[b].add(a)
    return adj


def assert_valid_route(lines, route, start, goal, hops):
    """Accept any route that is connected, starts/ends correctly and has `hops` hops."""
    assert route is not None, "expected a route, got None"
    assert route[0] == start and route[-1] == goal
    assert len(route) == hops + 1, f"expected {hops} hops, got {len(route) - 1}: {route}"
    adj = neighbours(lines)
    for a, b in zip(route, route[1:], strict=False):
        assert b in adj[a], f"{a} and {b} are not neighbours"


@pytest.mark.parametrize(
    ("start", "goal", "hops"),
    [
        ("Harbor", "Park", 2),
        ("Museum", "University", 2),
        ("Airport", "Old Town", 5),
        ("Park", "Harbor", 2),
        ("Market", "Stadium", 2),
    ],
)
def test_shortest_routes(start, goal, hops):
    route = impl.fewest_hops(LINES, start, goal)
    assert_valid_route(LINES, route, start, goal, hops)


def test_readme_exact_answers():
    assert impl.fewest_hops(LINES, "Harbor", "Park") == ["Harbor", "Old Town", "Park"]
    assert impl.fewest_hops(LINES, "Museum", "University") == ["Museum", "Central", "University"]


def test_unreachable():
    assert impl.fewest_hops(LINES, "Depot", "Harbor") is None


def test_start_equals_goal():
    assert impl.fewest_hops(LINES, "Central", "Central") == ["Central"]


def test_single_station_line():
    lines = {**LINES, "Shuttle": ["Lonely Pier"]}
    assert impl.fewest_hops(lines, "Lonely Pier", "Lonely Pier") == ["Lonely Pier"]
    assert impl.fewest_hops(lines, "Lonely Pier", "Harbor") is None


@pytest.mark.parametrize(("start", "goal"), [("Nowhere", "Park"), ("Park", "Nowhere")])
def test_unknown_station_raises(start, goal):
    with pytest.raises(ValueError):
        impl.fewest_hops(LINES, start, goal)


def test_loop_line_does_not_hang():
    lines = {"Circle": ["A", "B", "C", "D", "E", "A"], "Spur": ["C", "X"]}
    route = impl.fewest_hops(lines, "A", "X")
    assert_valid_route(lines, route, "A", "X", 3)


def test_very_long_line():
    n = 100_000
    stations = [f"S{i}" for i in range(n)]
    lines = {"Long": stations, "Express": ["S0", "S50000"]}
    route = impl.fewest_hops(lines, "S0", f"S{n - 1}")
    assert_valid_route(lines, route, "S0", f"S{n - 1}", 1 + (n - 1 - 50_000))
