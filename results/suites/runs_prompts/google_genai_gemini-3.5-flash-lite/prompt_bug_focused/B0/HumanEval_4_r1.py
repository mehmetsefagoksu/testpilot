from solution import mean_absolute_deviation
import pytest


def test_docstring_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_single_element():
    # Mean of [5.0] is 5.0, absolute deviations: [0.0], sum/1 = 0.0
    assert mean_absolute_deviation([5.0]) == 0.0


def test_identical_elements():
    # Mean of [3.0, 3.0, 3.0] is 3.0, deviations are all 0.0
    assert mean_absolute_deviation([3.0, 3.0, 3.0]) == 0.0


def test_integers_input():
    # Even though type hint says List[float], Python lists of ints should work because of sum() and division
    assert mean_absolute_deviation([1, 2, 3, 4, 5]) == 1.2


def test_negative_numbers():
    # Numbers: [-2.0, 0.0, 2.0] -> mean = 0.0
    # Absolute differences: [|-2 - 0|, |0 - 0|, |2 - 0|] = [2.0, 0.0, 2.0]
    # Sum = 4.0, length = 3 -> 4.0 / 3
    expected = 4.0 / 3.0
    assert mean_absolute_deviation([-2.0, 0.0, 2.0]) == pytest.approx(expected)


def test_empty_list_raises_zero_division():
    # len(numbers) is 0, so division by zero occurs in mean calculation
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_floating_point_precision():
    # Test dataset with non-integer mean
    numbers = [1.5, 2.5, 5.0]
    # sum = 9.0, mean = 3.0
    # absolute diffs: |1.5 - 3.0| = 1.5, |2.5 - 3.0| = 0.5, |5.0 - 3.0| = 2.0
    # sum of abs diffs = 1.5 + 0.5 + 2.0 = 4.0
    # MAD = 4.0 / 3.0
    assert mean_absolute_deviation(numbers) == pytest.approx(4.0 / 3.0)
