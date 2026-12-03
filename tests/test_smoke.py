"""An example test so you can see what a passing pytest run looks like.

Run all tests with:  uv run pytest
"""

import expense_tracker


def test_package_has_a_version():
    assert expense_tracker.__version__ == "0.1.0"
