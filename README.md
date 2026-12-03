# Expense Tracker CLI

Week 1 project of my 60-day AI Agent Engineer roadmap: a small command-line app
that records expenses in a JSON file and can **add**, **list**, **filter** and
**summarise** them.

This repo is a **starter scaffold**. The files exist and explain what goes
where, but the real code is left for me to write by hand. That's the point.

## What it will do when finished

```bash
uv run expense-tracker add 12.50 food "Lunch" --date 2026-12-08
uv run expense-tracker list
uv run expense-tracker filter --category food
uv run expense-tracker summary
```

## Setup (one time)

1. **Install uv**, the tool that manages Python and packages for this project:
   - macOS / Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
2. **Clone the repo** and go into it:
   ```bash
   git clone https://github.com/kolursamith/expense-tracker-cli.git
   cd expense-tracker-cli
   ```
3. **Install everything** (uv downloads Python 3.12 if you don't have it, and
   creates a `.venv` folder with pytest and ruff):
   ```bash
   uv sync
   ```
4. **Check it works:**
   ```bash
   uv run pytest          # should say: 1 passed
   uv run expense-tracker # prints a "not built yet" message
   ```

## Everyday commands

| What | Command |
| --- | --- |
| Run the tests | `uv run pytest` |
| Find style problems and bugs | `uv run ruff check .` |
| Auto-fix what ruff can | `uv run ruff check . --fix` |
| Auto-format the code | `uv run ruff format .` |
| Run the app | `uv run expense-tracker <command>` |

`uv run` means "run this inside the project's environment", so you never need
to activate the virtual environment by hand.

## Project layout

```
expense-tracker-cli/
├── pyproject.toml            # project settings: Python version, tools, the CLI command
├── src/expense_tracker/
│   ├── __init__.py           # marks this folder as a package
│   ├── __main__.py           # lets `python -m expense_tracker` work
│   ├── models.py             # the Expense dataclass           (you write it)
│   ├── commands.py           # add / list / filter / summary   (you write it)
│   ├── storage.py            # load and save the JSON file     (you write it)
│   └── cli.py                # argparse: turns typed text into calls (you write it)
└── tests/
    ├── test_smoke.py         # an example passing test
    └── test_commands.py      # your tests go here
```

Every file has a `TODO` docstring that says what to build and which day it
belongs to. Search for `TODO` in your editor to find them all.

## Week 1 plan (3 to 9 Dec)

Aim for about 1 to 2 hours a day. Tick the boxes as you go
(`- [ ]` becomes `- [x]`), and commit at the end of each day.

### Thu 3 Dec: Setup and functions
- [ ] Install uv, clone this repo, run `uv sync` and `uv run pytest`
- [ ] Learn: defining functions, parameters, default values, `return`
- [ ] Write `add_expense` and `list_expenses` in `commands.py` (use plain dicts for now)
- [ ] Try them in `uv run python` by importing them
- [ ] First commit: `git commit -m "Add first commands"`

### Fri 4 Dec: Data structures
- [ ] Learn: lists, dicts, tuples, sets, list comprehensions, `sorted(key=...)`
- [ ] Write `filter_expenses` (by category and by date range)
- [ ] Write `summarize_expenses` (total per category, returned as a dict)
- [ ] Rewrite one for loop as a list comprehension

### Sat 5 Dec: Classes and dataclasses
- [ ] Learn: `class`, `__init__`, methods, then `@dataclass` and `@classmethod`
- [ ] Write the `Expense` dataclass in `models.py`, with `to_dict` and `from_dict`
- [ ] Change `commands.py` to use `Expense` objects instead of dicts

### Sun 6 Dec: Type hints and exceptions
- [ ] Learn: type hints (`list[Expense]`, `str | None`), `try` / `except` / `raise`
- [ ] Add type hints to every function in `commands.py` and `models.py`
- [ ] Raise `ValueError` for a negative amount or an empty category
- [ ] Bonus: try `uv add --dev mypy` and `uv run mypy src`

### Mon 7 Dec: Files and JSON
- [ ] Learn: `with open(...)`, `pathlib.Path`, `json.load` / `json.dump`
- [ ] Write `load_expenses` and `save_expenses` in `storage.py`
- [ ] Handle a missing file (return an empty list) and broken JSON (clear error)

### Tue 8 Dec: Modules and the CLI
- [ ] Learn: imports, packages, `if __name__ == "__main__":`, `argparse`
- [ ] Build `cli.py` with the four subcommands
- [ ] Use the app for real: add a few of today's expenses and run `summary`

### Wed 9 Dec: Testing and wrap-up
- [ ] Learn: pytest basics, `assert`, `pytest.raises`, the `tmp_path` fixture
- [ ] Write at least 6 tests in `tests/test_commands.py` (ideas are in that file)
- [ ] Make `uv run pytest` and `uv run ruff check .` both pass
- [ ] Update this README with a short "what I learned" note and push

## Daily log

A few lines a day is enough: what you did, what confused you, what's next.

| Date | Time spent | What I did | Stuck on / questions | Next |
| --- | --- | --- | --- | --- |
| Thu 3 Dec | | | | |
| Fri 4 Dec | | | | |
| Sat 5 Dec | | | | |
| Sun 6 Dec | | | | |
| Mon 7 Dec | | | | |
| Tue 8 Dec | | | | |
| Wed 9 Dec | | | | |

## What I learned

_Fill this in on Wed 9 Dec._
