import pytest
from solution import mean_absolute_deviation


def test_mean_absolute_deviation_basic():
    # Example from the docstring
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_mean_absolute_deviation_identical_numbers():
    # If all numbers are the same, the mean is that number and MAD should be 0.0
    assert mean_absolute_deviation([5.0, 5.0, 5.0, 5.0]) == 0.0


def test_mean_absolute_deviation_single_element():
    # Single element list should result in a mean equal to that element and MAD of 0.0
    assert mean_absolute_deviation([42.0]) == 0.0


def test_mean_absolute_deviation_negative_numbers():
    # Test with a mix of negative and positive numbers
    # numbers: [-2.0, 0.0, 2.0] -> mean = 0.0
    # absolute differences: [|-2 - 0|, |0 - 0|, |2 - 0|] = [2, 0, 2]
    # sum = 4, len = 3 -> MAD = 4/3
    result = mean_absolute_deviation([-2.0, 0.0, 2.0])
    expected = 4.0 / 3.0
    assert result == pytest.approx(expected)


def test_mean_absolute_deviation_integers():
    # Although type hint is List[float], Python lists of ints should work as well
    assert mean_absolute_deviation([1, 2, 3]) == pytest.approx(2.0 / 3.0)
