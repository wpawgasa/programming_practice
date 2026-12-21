"""Choose which implementation the tests run against.

By default every test imports *your* code from ``<exercise>/solution.py``.
Set ``PRACTICE_REFERENCE=1`` to run the same tests against the reference
solutions in ``algorithms/<group>/reference/`` instead:

    PRACTICE_REFERENCE=1 pytest algorithms
"""

import importlib
import os
from types import ModuleType


def load(package: str) -> ModuleType:
    """Return the solution module for the exercise package ``package``.

    ``package`` looks like ``algorithms.<group>.<exercise>``.
    """
    group, exercise = package.rsplit(".", 1)
    if os.environ.get("PRACTICE_REFERENCE") == "1":
        return importlib.import_module(f"{group}.reference.{exercise}")
    return importlib.import_module(f"{package}.solution")
