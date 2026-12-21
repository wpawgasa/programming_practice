"""Exercise 6 — Nested folders. See README.md in this folder."""

Folder = list  # items are int (file size) or Folder


def flatten(folder: Folder) -> list[int]:
    """All file sizes, in order."""
    raise NotImplementedError


def fast_pow(x, n: int):
    """x ** n with O(log n) multiplications; fast_pow(x, 0) == 1."""
    raise NotImplementedError


def deepest(folder: Folder) -> int:
    """Stretch: nesting depth (a folder with no subfolders has depth 1), no recursion limit."""
    raise NotImplementedError
