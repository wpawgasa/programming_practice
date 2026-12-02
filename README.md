# Programming Practice

Interview-style programming exercises in Python, each with tests, hints and a
reference solution.

## Topics

| Topic | Exercises |
|---|---|
| [Data structures](data_structures/) | Stack, queue, hash table, linked list, heap, graph (6 exercises) |

## Setup

Open the folder in the dev container (VS Code: **Reopen in Container**), or locally:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
```

## Run

```bash
pytest                                   # all exercises (fail until you solve them)
pytest data_structures/ex01_config_checker
PRACTICE_REFERENCE=1 pytest              # run the tests against the reference solutions
ruff check .                             # lint
```

## Layout

```
data_structures/
  exNN_<name>/
    README.md        problem statement, examples, hints
    solution.py      your code goes here
    test_<name>.py   pytest suite
  reference/         reference solutions with discussion (spoilers)
```
