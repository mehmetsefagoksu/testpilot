import pytest
from solution import any_int


@pytest.mark.parametrize(
    "x, y, z, expected",
    [
        # Examples from docstring
        (5, 2, 7, True),
        (3, 2, 2, False),
        (3, -2, 1, True),
        (3.6, -2.2, 2, False),
        
        # Additional valid integer cases (different combinations)
        (2, 7, 5, True),   # z is sum of x and y
        (7, 2, 5, True),   # y is sum of x and z
        (0, 0, 0, True),   # 0 + 0 == 0
        (-1, -2, -3, True), # -1 + (-2) == -3
        (10, 5, 5, True),  # x = y + z
        
        # False cases with integers
        (1, 1, 1, False),
        (5, 5, 5, False),
        (1, 2, 4, False),
        
        # Non-integer cases (floats)
        (5.0, 2.0, 7.0, False),
        (3, 2, 2.0, False),
        (3.5, 1, 4.5, False),
        
        # Non-integer cases (strings, booleans, etc.)
        ("5", 2, 7, False),
        (5, "2", 7, False),
        (5, 2, "7", False),
        (True, False, True, False), # booleans are technically subclasses of int in Python, 
                                    # but isinstance(True, int) is True. 
                                    # Let's verify standard int behavior if needed.
    ],
)
def test_any_int(x, y, z, expected):
    assert any_int(x, y, z) == expected
