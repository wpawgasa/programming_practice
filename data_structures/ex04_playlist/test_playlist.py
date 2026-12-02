import pytest

from data_structures._impl import load

impl = load(__package__)


def make(*songs):
    p = impl.Playlist()
    for s in songs:
        p.add(s)
    return p


# ---------- core ----------


def test_empty_playlist():
    p = impl.Playlist()
    assert p.songs() == []
    assert len(p) == 0


def test_add_keeps_order():
    p = make("A", "B", "C")
    assert p.songs() == ["A", "B", "C"]
    assert len(p) == 3


def test_add_duplicate_raises():
    p = make("A")
    with pytest.raises(ValueError):
        p.add("A")
    assert p.songs() == ["A"]


@pytest.mark.parametrize(
    ("song", "expected"),
    [("A", ["B", "C"]), ("B", ["A", "C"]), ("C", ["A", "B"])],
    ids=["head", "middle", "tail"],
)
def test_remove(song, expected):
    p = make("A", "B", "C")
    p.remove(song)
    assert p.songs() == expected
    assert len(p) == 2


def test_remove_only_song_then_add_again():
    p = make("A")
    p.remove("A")
    assert p.songs() == []
    p.add("A")
    p.add("B")
    assert p.songs() == ["A", "B"]


def test_remove_missing_raises():
    p = make("A")
    with pytest.raises(KeyError):
        p.remove("Z")


@pytest.mark.parametrize(
    ("song", "expected"),
    [("A", ["A", "B", "C"]), ("B", ["B", "A", "C"]), ("C", ["C", "A", "B"])],
    ids=["already-first", "middle", "last"],
)
def test_move_to_front(song, expected):
    p = make("A", "B", "C")
    p.move_to_front(song)
    assert p.songs() == expected
    p.add("D")  # the tail must still be correct afterwards
    assert p.songs() == expected + ["D"]


def test_move_to_front_missing_raises():
    with pytest.raises(KeyError):
        make("A").move_to_front("Z")


def test_insert_after_middle_and_tail():
    p = make("A", "C")
    p.insert_after("A", "B")
    p.insert_after("C", "D")
    assert p.songs() == ["A", "B", "C", "D"]
    p.add("E")
    assert p.songs() == ["A", "B", "C", "D", "E"]


def test_insert_after_errors():
    p = make("A", "B")
    with pytest.raises(KeyError):
        p.insert_after("Z", "C")
    with pytest.raises(ValueError):
        p.insert_after("A", "B")
    with pytest.raises(KeyError):  # anchor is checked first
        p.insert_after("Z", "B")
    assert p.songs() == ["A", "B"]


def test_readme_example_core():
    p = make("Intro", "Rain", "Neon", "Outro")
    p.move_to_front("Neon")
    p.remove("Rain")
    p.insert_after("Neon", "Echo")
    assert p.songs() == ["Neon", "Echo", "Intro", "Outro"]


def test_many_operations():
    n = 100_000
    p = impl.Playlist()
    for i in range(n):
        p.add(f"s{i}")
    for i in range(0, n, 2):
        p.remove(f"s{i}")
    for i in range(1, n, 4):
        p.move_to_front(f"s{i}")
    assert len(p) == n // 2
    songs = p.songs()
    assert songs[0] == f"s{n - 3}"
    assert songs[-1] == f"s{n - 1}"


# ---------- stretch: undo ----------


def test_undo_readme_example():
    p = make("Intro", "Rain", "Neon", "Outro")
    p.move_to_front("Neon")
    p.remove("Rain")
    p.insert_after("Neon", "Echo")
    assert p.undo() is True
    assert p.songs() == ["Neon", "Intro", "Outro"]
    assert p.undo() is True
    assert p.songs() == ["Neon", "Intro", "Rain", "Outro"]
    assert p.undo() is True
    assert p.songs() == ["Intro", "Rain", "Neon", "Outro"]


def test_undo_with_empty_history():
    assert impl.Playlist().undo() is False


def test_undo_everything_back_to_empty():
    p = make("A", "B")
    assert p.undo() and p.undo()
    assert p.songs() == []
    assert len(p) == 0
    assert p.undo() is False


@pytest.mark.parametrize("song", ["A", "B", "C"], ids=["head", "middle", "tail"])
def test_undo_remove_restores_position(song):
    p = make("A", "B", "C")
    p.remove(song)
    p.undo()
    assert p.songs() == ["A", "B", "C"]
    assert len(p) == 3


def test_undo_move_to_front_of_first_song_is_harmless():
    p = make("A", "B")
    p.move_to_front("A")
    p.undo()
    assert p.songs() == ["A", "B"]


def test_failed_operations_are_not_recorded():
    p = make("A")
    with pytest.raises(ValueError):
        p.add("A")
    with pytest.raises(KeyError):
        p.remove("Z")
    assert p.undo() is True  # undoes add("A")
    assert p.songs() == []
    assert p.undo() is False


def test_undo_then_continue_editing():
    p = make("A", "B", "C")
    p.remove("B")
    p.undo()
    p.move_to_front("C")
    assert p.songs() == ["C", "A", "B"]
    p.undo()
    assert p.songs() == ["A", "B", "C"]
