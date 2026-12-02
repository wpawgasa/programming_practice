"""Choose which implementation the tests run against.

By default every test imports *your* code from ``<exercise>/solution.py``.
Set ``PRACTICE_REFERENCE=1`` to run the same tests against the reference
solutions in ``data_structures/reference/`` instead:

    PRACTICE_REFERENCE=1 pytest data_structures
"""

import importlib
import os
from types import ModuleType


def load(package: str) -> ModuleType:
    """Return the solution module for the exercise package ``package``."""
    exercise = package.rsplit(".", 1)[-1]
    if os.environ.get("PRACTICE_REFERENCE") == "1":
        return importlib.import_module(f"data_structures.reference.{exercise}")
    return importlib.import_module(f"{package}.solution")
