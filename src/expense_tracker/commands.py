"""The four things the app can do: add, list, filter and summary.

Each command should be a plain function that takes data in and gives data back.
Keep printing out of these functions; cli.py does the printing. That makes
them easy to test.
"""


def add_expense():
    """TODO (Thu 3 Dec, functions): add one expense.

    Decide on the parameters: probably the existing list of expenses plus the
    amount, category, description and date of the new one.
    Return the updated list (or the new Expense).
    Later: once storage.py works, load, append, and save.
    """
    raise NotImplementedError("add_expense is yours to write!")


def list_expenses():
    """TODO (Thu 3 Dec, functions): return all expenses, newest first.

    Hint: `sorted(expenses, key=..., reverse=True)`.
    """
    raise NotImplementedError("list_expenses is yours to write!")


def filter_expenses():
    """TODO (Fri 4 Dec, data structures): return only the matching expenses.

    Support filtering by category, and by a date range (start / end).
    Try writing it with a for loop first, then with a list comprehension.
    """
    raise NotImplementedError("filter_expenses is yours to write!")


def summarize_expenses():
    """TODO (Fri 4 Dec, data structures): total spend per category.

    Return a dict like {"food": 42.5, "travel": 120.0}.
    Hint: a plain dict works; then try `collections.defaultdict` or `Counter`.
    Stretch: also return the overall total.
    """
    raise NotImplementedError("summarize_expenses is yours to write!")
