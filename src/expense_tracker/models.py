"""The data model: what one expense looks like.

TODO (Sat 5 Dec, classes and dataclasses):
    Create an `Expense` dataclass with these fields:
        - amount: a float (or Decimal, if you want to explore that)
        - category: a short string, e.g. "food", "travel"
        - description: free text
        - date: a `datetime.date`

    Then add two methods so it can be saved as JSON later:
        - `to_dict(self)`: return a plain dict (turn the date into an ISO
          string with `.isoformat()`).
        - `from_dict(cls, data)`: a @classmethod that builds an Expense back
          from that dict (use `date.fromisoformat()`).

    Stretch: validate in `__post_init__` that amount is positive and raise a
    ValueError if not (you'll learn about this on Sun 6 Dec).
"""

# Write your Expense dataclass below.
