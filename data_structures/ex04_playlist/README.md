# Exercise 4 — Undo-able playlist

`junior · budget: 25 min core + 15 min undo stretch · edit: solution.py`

A music app keeps playlists of up to a million songs. Users drag songs around all the
time, so every edit must be **O(1)**, no matter how long the playlist is. Song titles
are unique within a playlist.

## Task

Implement the class `Playlist`:

| Method | Does | Must cost | Errors |
|---|---|---|---|
| `add(song)` | append at the end | O(1) | `ValueError` if already present |
| `insert_after(anchor, song)` | put `song` right after `anchor` | O(1) | `KeyError` if `anchor` is missing, then `ValueError` if `song` is already present |
| `remove(song)` | take it out | O(1) | `KeyError` if missing |
| `move_to_front(song)` | make it the first song | O(1) | `KeyError` if missing |
| `songs()` | return all titles in order as a `list` | O(n) | — |
| `len(playlist)` | number of songs | O(1) | — |
| `undo()` *(stretch)* | revert the most recent successful `add`, `insert_after`, `remove` or `move_to_front`; return `True`, or `False` if there is nothing to undo | O(1) | — |

**Rule.** Don't keep the order in a Python `list`, `deque` or `OrderedDict`: removing
from the middle of those isn't O(1) (or hides the structure you're practising). Build
the order yourself.

## Example

```python
p = Playlist()
for s in ["Intro", "Rain", "Neon", "Outro"]:
    p.add(s)
p.move_to_front("Neon")  # Neon, Intro, Rain, Outro
p.remove("Rain")  # Neon, Intro, Outro
p.insert_after("Neon", "Echo")  # Neon, Echo, Intro, Outro
p.undo()  # Neon, Intro, Outro          (insert undone)
p.undo()  # Neon, Intro, Rain, Outro    (Rain back where it was)
p.undo()  # Intro, Rain, Neon, Outro    (move undone)
```

## Before you code, write down

Your approach in 2–3 sentences, and its time and space complexity. Draw the
pointers for `remove` on paper first.

## Run the tests

```bash
pytest data_structures/ex04_playlist -k "not undo"   # core first
pytest data_structures/ex04_playlist                 # with the undo stretch
```

---

<details><summary>Hint 1</summary>

Two separate questions: "where is this song?" and "what comes before and after it?".
One structure answers each in O(1).
</details>

<details><summary>Hint 2</summary>

A dict maps each title to its **node**. Each node knows its `prev` and `next` node (a
doubly linked list), so unlinking needs no search.
</details>

<details><summary>Hint 3</summary>

Two dummy nodes, `head` and `tail`, that are never removed mean every real node always
has a neighbour on both sides: no special cases for first, last or empty.
For undo, push the **inverse** of each operation onto a stack, e.g. for `remove`
remember which song was before it.
</details>

Reference solution and discussion: `data_structures/reference/ex04_playlist.py`.
