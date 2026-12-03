"""Saving and loading expenses to and from a JSON file.

TODO (Mon 7 Dec, files and JSON):
    Write two functions here:

    load_expenses(path) -> list of Expense
        - If the file doesn't exist yet, return an empty list.
        - Otherwise open it, use `json.load` to read a list of dicts, and turn
          each dict into an Expense with `Expense.from_dict`.
        - Think about what should happen if the file contains broken JSON.
          (Hint: catch `json.JSONDecodeError` and raise a clearer error.)

    save_expenses(path, expenses) -> None
        - Turn each Expense into a dict with `to_dict()` and write the list
          with `json.dump(..., indent=2)` so it's easy to read.

    Tip: use `pathlib.Path` for the file path instead of plain strings.
"""

# Default place to store data. expenses.json is in .gitignore so your real
# spending never gets committed.
DEFAULT_DATA_FILE = "expenses.json"
