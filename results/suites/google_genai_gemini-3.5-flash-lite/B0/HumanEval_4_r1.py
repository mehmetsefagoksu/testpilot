from solution import mean_absolute_deviation
import pytest


def test_mean_absolute_deviation_basic():
    # Example from the docstring
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_mean_absolute_deviation_integers():
    # Test with integer inputs that return a clean float
    assert mean_absolute_deviation([2, 2, 2, 2]) == 0.0


def test_mean_absolute_deviation_single_element():
    # A single element has a mean equal to itself, MAD should be 0.0
    assert mean_absolute_deviation([5.0]) == 0.0


def test_mean_absolute_deviation_negative_numbers():
    # Test with a mix of negative and positive numbers
    # numbers: [-10.0, 0.0, 10.0] -> mean: 0.0
    # absolute differences: |-10 - 0|, |0 - 0|, |10 - 0| -> 10, 0, 10
    # sum: 20, len: 3 -> MAD: 20/3 ≈ 6.666666666666667
    result = mean_absolute_deviation([-10.0, 0.0, 10.0])
    expected = 20.0 / 3.0
    assert result == pytest.approx(expected)


def test_mean_absolute_deviation_symmetric():
    # Symmetric dataset around zero
    assert mean_absolute_deviation([-2.0, 2.0]) == 2.0


def test_mean_absolute_deviation_floats():
    # Decimal values
    numbers = [1.5, 2.5, 3.5]
    # mean = 2.5
    # diffs = [|-1.0|, |0.0|, |1.0|] -> sum = 2.0, len = 3
    assert mean_absolute_deviation(numbers) == pytest.approx(2.0 / 3.0)


def test_mean_absolute_deviation_empty_list():
    # An empty list should raise a ZeroDivisionError due to len(numbers) == 0
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])
