"""Exercise 4 — Undo-able playlist. See README.md in this folder."""


class Playlist:
    def __init__(self) -> None:
        raise NotImplementedError

    def add(self, song: str) -> None:
        raise NotImplementedError

    def insert_after(self, anchor: str, song: str) -> None:
        raise NotImplementedError

    def remove(self, song: str) -> None:
        raise NotImplementedError

    def move_to_front(self, song: str) -> None:
        raise NotImplementedError

    def songs(self) -> list[str]:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    def undo(self) -> bool:
        """Stretch: revert the most recent successful edit. Return False if none."""
        raise NotImplementedError
