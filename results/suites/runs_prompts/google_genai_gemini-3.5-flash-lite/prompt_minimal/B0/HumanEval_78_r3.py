import pytest
from solution import hex_key


@pytest.mark.parametrize(
    "num, expected",
    [
        ("AB", 1),
        ("1077E", 2),
        ("ABED1A33", 4),
        ("123456789ABCDEF0", 6),
        ("2020", 2),
        ("", 0),
        ("014689ACEF", 0),  # No prime hex digits
        ("2357BD", 6),      # All prime hex digits
        ("b", 0),           # Lowercase 'b' should not match since input assumes uppercase
    ],
)
def test_hex_key(num, expected):
    assert hex_key(num) == expected
