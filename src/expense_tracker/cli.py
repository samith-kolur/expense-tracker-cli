"""The command-line interface: reads what the user typed and calls a command.

TODO (Tue 8 Dec, modules):
    Use the standard library `argparse` module with "subcommands" so these work:

        uv run expense-tracker add 12.50 food "Lunch" --date 2026-12-08
        uv run expense-tracker list
        uv run expense-tracker filter --category food
        uv run expense-tracker summary

    Steps:
        1. Create an `argparse.ArgumentParser`.
        2. Call `parser.add_subparsers(dest="command")` and add one subparser
           per command with its arguments.
        3. Parse the args, load the expenses (storage.py), call the matching
           function (commands.py), print the result, and save if needed.
        4. Catch errors (bad amount, bad date) and print a friendly message
           instead of a crash.
"""


def main() -> None:
    """Entry point for the `expense-tracker` command."""
    # Replace this placeholder with your argparse code.
    print("expense-tracker: not built yet. Start with commands.py!")
