from solution import mean_absolute_deviation
import pytest


def test_mad_docstring_example():
    """Test the example provided in the docstring."""
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_mad_identical_numbers():
    """Test a list where all numbers are the same (MAD should be 0.0)."""
    assert mean_absolute_deviation([5.0, 5.0, 5.0, 5.0]) == 0.0
    assert mean_absolute_deviation([42.0]) == 0.0


def test_mad_negative_numbers():
    """Test a list containing negative numbers."""
    # numbers: [-2.0, 0.0, 2.0] -> mean = 0.0
    # absolute differences: |-2 - 0|, |0 - 0|, |2 - 0| -> 2, 0, 2 -> sum = 4.0
    # MAD = 4.0 / 3.0
    result = mean_absolute_deviation([-2.0, 0.0, 2.0])
    expected = 4.0 / 3.0
    assert result == pytest.approx(expected)


def test_mad_mixed_floats_and_integers():
    """Test with a mix of positive and negative floats/ints."""
    # numbers: [1.0, -1.0, 2.0, -2.0] -> mean = 0.0
    # absolute differences: 1, 1, 2, 2 -> sum = 6.0
    # MAD = 6.0 / 4.0 = 1.5
    assert mean_absolute_deviation([1.0, -1.0, 2.0, -2.0]) == 1.5


def test_mad_single_element():
    """Test list with a single element (mean equals the element, MAD is 0.0)."""
    assert mean_absolute_deviation([10.5]) == 0.0


def test_mad_empty_list_raises_zero_division():
    """Test that an empty list raises ZeroDivisionError (due to len(numbers))."""
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])
