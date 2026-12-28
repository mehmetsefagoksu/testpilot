import pytest
from solution import closest_integer


@pytest.mark.parametrize(
    "input_val, expected",
    [
        ("10", 10),
        ("15.3", 15),
        ("14.5", 15),
        ("-14.5", -15),
        ("14.4", 14),
        ("-14.4", -14),
        ("14.6", 15),
        ("-14.6", -15),
        ("0", 0),
        ("0.0", 0),
        ("0.5", 1),
        ("-0.5", -1),
        ("15.500", 15),  # Testing trailing zeros behavior handled by the code
        ("-15.500", -15),
    ],
)
def test_closest_integer(input_val, expected):
    assert closest_integer(input_val) == expected
