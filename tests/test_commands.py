"""Tests for commands.py. You'll fill these in on Wed 9 Dec (testing day).

A pytest test is just a function whose name starts with `test_` and that uses
`assert`. Example of what one of yours might look like:

    def test_summary_totals_by_category():
        expenses = [
            Expense(10.0, "food", "lunch", date(2026, 12, 3)),
            Expense(5.0, "food", "coffee", date(2026, 12, 4)),
        ]
        assert summarize_expenses(expenses) == {"food": 15.0}

Ideas to test:
    - add_expense adds exactly one item
    - list_expenses returns newest first
    - filter_expenses by category and by date range
    - summarize_expenses on an empty list
    - storage: save then load gives back the same expenses (use pytest's
      `tmp_path` fixture so you don't touch your real file)
    - a negative amount raises ValueError (`with pytest.raises(ValueError):`)
"""
