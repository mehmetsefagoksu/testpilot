import pytest
from solution import mean_absolute_deviation


def test_mean_absolute_deviation_basic():
    # Example from docstring
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_mean_absolute_deviation_identical_numbers():
    # If all numbers are the same, MAD should be 0.0
    assert mean_absolute_deviation([5.0, 5.0, 5.0, 5.0]) == 0.0


def test_mean_absolute_deviation_single_element():
    # Single element means mean is the element itself, deviation is 0.0
    assert mean_absolute_deviation([42.0]) == 0.0


def test_mean_absolute_deviation_negative_numbers():
    # Test with a mix of negative and positive numbers
    # Numbers: [-2.0, 0.0, 2.0] -> Mean = 0.0
    # Absolute differences: [|-2 - 0|, |0 - 0|, |2 - 0|] = [2, 0, 2]
    # Sum = 4, Length = 3 -> MAD = 4 / 3 ≈ 1.3333333333333333
    result = mean_absolute_deviation([-2.0, 0.0, 2.0])
    expected = 4.0 / 3.0
    assert result == pytest.approx(expected)


def test_mean_absolute_deviation_integers():
    # Even though the type hint says List[float], Python lists of ints should work if division permits
    assert mean_absolute_deviation([1, 2, 3]) == pytest.approx(2.0 / 3.0)


def test_mean_absolute_deviation_empty_list():
    # Empty list should raise ZeroDivisionError due to division by len(numbers)
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])
