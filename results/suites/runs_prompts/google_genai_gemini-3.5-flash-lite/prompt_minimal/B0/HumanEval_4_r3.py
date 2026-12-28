import pytest
from solution import mean_absolute_deviation


def test_mean_absolute_deviation_basic():
    # Example from docstring
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_mean_absolute_deviation_identical_numbers():
    # When all numbers are the same, MAD should be 0.0
    assert mean_absolute_deviation([5.0, 5.0, 5.0, 5.0]) == 0.0


def test_mean_absolute_deviation_single_element():
    # A single element has a mean equal to itself, MAD should be 0.0
    assert mean_absolute_deviation([42.0]) == 0.0


def test_mean_absolute_deviation_negative_numbers():
    # Test with negative numbers and mixed signs
    # numbers: [-2.0, 0.0, 2.0] -> mean = 0.0
    # absolute differences: [|-2 - 0|, |0 - 0|, |2 - 0|] = [2.0, 0.0, 2.0]
    # sum = 4.0, mean absolute deviation = 4.0 / 3 ≈ 1.3333333333333333
    result = mean_absolute_deviation([-2.0, 0.0, 2.0])
    expected = 4.0 / 3.0
    assert result == pytest.approx(expected)


def test_mean_absolute_deviation_floats():
    # Test with standard floating-point values
    # numbers: [1.5, 2.5, 5.5] -> mean = 9.5 / 3 = 3.1666...
    # differences: |1.5 - 3.1666...| + |2.5 - 3.1666...| + |5.5 - 3.1666...|
    # = 1.666... + 0.666... + 2.333... = 4.666...
    # MAD = 4.666... / 3 = 1.5555...
    result = mean_absolute_deviation([1.5, 2.5, 5.5])
    expected = (abs(1.5 - 3.5) + abs(2.5 - 3.5) + abs(5.5 - 3.5)) / 3.0
    # Mean is actually (1.5 + 2.5 + 5.5) / 3 = 9.5 / 3 = 3.1666666666666665
    actual_mean = 9.5 / 3.0
    expected_mad = (
        abs(1.5 - actual_mean)
        + abs(2.5 - actual_mean)
        + abs(5.5 - actual_mean)
    ) / 3.0
    assert result == pytest.approx(expected_mad)
