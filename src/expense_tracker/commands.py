
def add_expense(expenses, amount, category, description, date):
    """Add one expense and return the updated list."""

    new_expense = {
        "amount": float(amount),
        "category": category,
        "description": description,
        "date": date
    }

    updated_expenses = expenses.copy()
    updated_expenses.append(new_expense)

    return updated_expenses


def list_expenses(expenses):
    """Return all expenses, newest first."""

    return sorted(
        expenses,
        key=lambda expense: expense["date"],
        reverse=True
    )


def filter_expenses(expenses, category=None, start=None, end=None):
    """Filter expenses by category and date range."""

    filtered_expenses = []

    for expense in expenses:

        if category and expense["category"].lower() != category.lower():
            continue

        if start and expense["date"] < start:
            continue

        if end and expense["date"] > end:
            continue

        filtered_expenses.append(expense)

    return filtered_expenses


def summarize_expenses(expenses):
    """Calculate total spending per category."""

    summary = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category not in summary:
            summary[category] = 0.0

        summary[category] += amount

    return summary


