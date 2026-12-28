from solution import mean_absolute_deviation
import pytest


def test_mean_absolute_deviation_basic():
    # Example from the docstring
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_mean_absolute_deviation_identical_elements():
    # When all elements are the same, MAD should be 0.0
    assert mean_absolute_deviation([5.0, 5.0, 5.0, 5.0]) == 0.0


def test_mean_absolute_deviation_single_element():
    # A single element has a mean equal to itself, MAD should be 0.0
    assert mean_absolute_deviation([42.0]) == 0.0


def test_mean_absolute_deviation_negative_numbers():
    # Test with a mix of negative and positive numbers
    # numbers: [-2.0, 0.0, 2.0] -> mean = 0.0
    # absolute differences: [|-2 - 0|, |0 - 0|, |2 - 0|] = [2.0, 0.0, 2.0]
    # sum = 4.0, mean absolute deviation = 4.0 / 3 = 1.3333333333333333
    result = mean_absolute_deviation([-2.0, 0.0, 2.0])
    expected = 4.0 / 3.0
    assert result == pytest.approx(expected)


def test_mean_absolute_deviation_integers():
    # Even though type hint says List[float], Python lists of ints should also work due to duck typing
    assert mean_absolute_deviation([1, 2, 3]) == pytest.approx(2.0 / 3.0)


def test_mean_absolute_deviation_zero_sum_mean():
    # Symmetric dataset around zero
    # [-10.0, 10.0] -> mean = 0.0
    # absolute differences: [10.0, 10.0] -> sum = 20.0 -> MAD = 10.0
    assert mean_absolute_deviation([-10.0, 10.0]) == 10.0
