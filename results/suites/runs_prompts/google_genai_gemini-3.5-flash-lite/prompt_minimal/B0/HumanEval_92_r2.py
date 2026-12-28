import pytest
from solution import any_int

@pytest.mark.parametrize("x, y, z, expected", [
    (5, 2, 7, True),       # x + y == z
    (7, 2, 5, True),       # y + z == x
    (2, 5, 7, True),       # x + z == y
    (3, -2, 1, True),      # Negative integers with sum condition
    (0, 0, 0, True),       # Zeroes (0 + 0 == 0)
    (3, 2, 2, False),      # No number equals the sum of the other two
    (5, 2, 8, False),      # Incorrect sum
    (3.6, -2.2, 2, False), # Floats are not integers
    (3, 2, 2.0, False),    # Mixed int and float (float 2.0)
    ("5", 2, 7, False),    # String instead of int
    (5, "2", 7, False),    # String instead of int
    (5, 2, "7", False),    # String instead of int
    (None, 2, 7, False),   # NoneType instead of int
])
def test_any_int(x, y, z, expected):
    assert any_int(x, y, z) == expected
