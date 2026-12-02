"""Reference solution — Exercise 4, Undo-able playlist.  SPOILER.

Pattern: **doubly linked list + hash table** (the LRU-cache shape), plus a
**stack** of inverse operations for undo.

Approach
    A dict maps each title to its node, so "find the song" is O(1). Nodes form a
    doubly linked list between two sentinel nodes (head and tail) that are never
    removed, so unlinking or linking a node only rewires its neighbours: no
    searching and no special cases for the first, last or only song.
    For undo, every successful edit pushes its inverse onto a stack:
        add / insert_after  ->  ("remove", song)
        remove              ->  ("insert", song, previous song or None)
        move_to_front       ->  ("move",   song, previous song or None)
    Undos run in reverse order, so the remembered previous song is guaranteed to be
    back in the playlist when its undo runs.

Complexity
    Every edit and undo: O(1). songs(): O(n). Space: O(n) nodes + O(edits) history.
    With a Python list, remove/insert/move are O(n) because items shift.

Edge cases that commonly break submissions
    - Forgetting to update the neighbour's back pointer (prev) when unlinking.
    - Losing the tail pointer after moving or removing the last song.
    - Recording failed operations in the undo history.
    - Undo of remove putting the song at the end instead of its old position.

What interviewers look for (junior)
    Explains why both a dict and a linked list are needed, uses sentinels (or
    handles head/tail cases carefully), and can draw the pointer changes.

Follow-ups
    - Redo: a second stack; clear it on any new edit.
    - Bounded history: keep the undo stack in a deque(maxlen=N).
    - Duplicate titles allowed: map title -> set of nodes, and give each entry an id.
    - This exact structure is an LRU cache: move_to_front on access, evict from tail.
      In production Python, OrderedDict.move_to_end does this in C.
"""

from __future__ import annotations


class _Node:
    __slots__ = ("song", "prev", "next")

    def __init__(self, song: str | None) -> None:
        self.song = song
        self.prev: _Node | None = None
        self.next: _Node | None = None


class Playlist:
    def __init__(self) -> None:
        self._head = _Node(None)  # sentinel before the first song
        self._tail = _Node(None)  # sentinel after the last song
        self._head.next = self._tail
        self._tail.prev = self._head
        self._nodes: dict[str, _Node] = {}
        self._history: list[tuple[str, str, str | None]] = []

    # --- pointer helpers -------------------------------------------------
    @staticmethod
    def _link_after(anchor: _Node, node: _Node) -> None:
        node.prev = anchor
        node.next = anchor.next
        anchor.next.prev = node
        anchor.next = node

    @staticmethod
    def _unlink(node: _Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev

    def _node_or_head(self, song: str | None) -> _Node:
        return self._head if song is None else self._nodes[song]

    # --- public API ------------------------------------------------------
    def add(self, song: str) -> None:
        if song in self._nodes:
            raise ValueError(f"{song!r} is already in the playlist")
        node = _Node(song)
        self._link_after(self._tail.prev, node)
        self._nodes[song] = node
        self._history.append(("remove", song, None))

    def insert_after(self, anchor: str, song: str) -> None:
        anchor_node = self._nodes[anchor]  # KeyError if missing
        if song in self._nodes:
            raise ValueError(f"{song!r} is already in the playlist")
        node = _Node(song)
        self._link_after(anchor_node, node)
        self._nodes[song] = node
        self._history.append(("remove", song, None))

    def remove(self, song: str) -> None:
        node = self._nodes.pop(song)  # KeyError if missing
        prev_song = node.prev.song  # None when it was first
        self._unlink(node)
        self._history.append(("insert", song, prev_song))

    def move_to_front(self, song: str) -> None:
        node = self._nodes[song]
        prev_song = node.prev.song
        self._unlink(node)
        self._link_after(self._head, node)
        self._history.append(("move", song, prev_song))

    def songs(self) -> list[str]:
        out = []
        node = self._head.next
        while node is not self._tail:
            out.append(node.song)
            node = node.next
        return out

    def __len__(self) -> int:
        return len(self._nodes)

    def undo(self) -> bool:
        if not self._history:
            return False
        op, song, prev_song = self._history.pop()
        if op == "remove":
            self._unlink(self._nodes.pop(song))
        elif op == "insert":
            node = _Node(song)
            self._link_after(self._node_or_head(prev_song), node)
            self._nodes[song] = node
        else:  # "move"
            node = self._nodes[song]
            anchor = self._node_or_head(prev_song)
            self._unlink(node)
            self._link_after(anchor, node)
        return True
