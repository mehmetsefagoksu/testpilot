from solution import mean_absolute_deviation
import pytest


def test_mean_absolute_deviation_basic():
    # Example from the docstring
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_mean_absolute_deviation_identical_elements():
    # When all elements are the same, MAD should be 0.0
    assert mean_absolute_deviation([5.0, 5.0, 5.0, 5.0]) == 0.0
    assert mean_absolute_deviation([42.0]) == 0.0


def test_mean_absolute_deviation_negative_numbers():
    # Including negative numbers
    # Mean of [-2.0, 0.0, 2.0] is 0.0
    # Absolute differences: |-2 - 0|, |0 - 0|, |2 - 0| -> 2.0, 0.0, 2.0
    # Sum = 4.0, length = 3, MAD = 4.0 / 3
    result = mean_absolute_deviation([-2.0, 0.0, 2.0])
    expected = 4.0 / 3.0
    assert result == pytest.approx(expected)


def test_mean_absolute_deviation_single_element():
    # Single element list has mean equal to that element, MAD should be 0.0
    assert mean_absolute_deviation([7.5]) == 0.0


def test_mean_absolute_deviation_integers_as_floats():
    # Works with integer values if passed as floats or mixed
    assert mean_absolute_deviation([0.0, 0.0, 6.0, 6.0]) == 3.0


def test_mean_absolute_deviation_empty_list():
    # Empty list should raise ZeroDivisionError due to division by len(numbers)
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])
