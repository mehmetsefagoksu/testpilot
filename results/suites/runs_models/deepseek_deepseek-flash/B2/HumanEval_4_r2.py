from solution import *

import pytest


def test_docstring_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_single_element():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_two_elements():
    assert mean_absolute_deviation([0.0, 10.0]) == 5.0


def test_all_equal():
    assert mean_absolute_deviation([3.0, 3.0, 3.0, 3.0]) == 0.0


def test_negatives():
    assert mean_absolute_deviation([-1.0, -2.0, -3.0, -4.0]) == 1.0


def test_mixed_signs():
    assert mean_absolute_deviation([-5.0, 0.0, 5.0]) == pytest.approx(10.0 / 3.0)


def test_zeros():
    assert mean_absolute_deviation([0.0, 0.0, 0.0]) == 0.0


def test_fractional_values():
    assert mean_absolute_deviation([0.5, 1.5]) == 0.5


def test_non_integer_mean():
    assert mean_absolute_deviation([1.0, 2.0]) == 0.5


def test_larger_dataset():
    nums = [2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]
    # mean = 5.0, deviations: 3,1,1,1,0,0,2,4 -> sum 12 -> 1.5
    assert mean_absolute_deviation(nums) == 1.5


def test_asymmetric():
    # mean = 4, deviations |1-4|+|9-4| = 3+5 = 8 -> 8/2 = 4
    assert mean_absolute_deviation([1.0, 9.0]) == 4.0


def test_does_not_mutate_input():
    nums = [1.0, 2.0, 3.0]
    original = list(nums)
    mean_absolute_deviation(nums)
    assert nums == original


def test_empty_raises_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_float_precision():
    # mean = 1/3
    nums = [0.0, 1.0, 0.0]
    expected = sum(abs(x - 1.0 / 3.0) for x in nums) / 3
    assert mean_absolute_deviation(nums) == pytest.approx(expected)


def test_integer_inputs_accepted():
    assert mean_absolute_deviation([1, 2, 3, 4]) == 1.0


def test_returns_float():
    result = mean_absolute_deviation([1, 2, 3, 4])
    assert isinstance(result, float)
