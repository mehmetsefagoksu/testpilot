import pytest
from solution import *


def test_docstring_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_single_element():
    assert mean_absolute_deviation([5.0]) == 0.0
    assert mean_absolute_deviation([-3.0]) == 0.0
    assert mean_absolute_deviation([0.0]) == 0.0


def test_all_equal():
    assert mean_absolute_deviation([2.0, 2.0, 2.0]) == 0.0
    assert mean_absolute_deviation([-7.5, -7.5]) == 0.0


def test_two_elements():
    assert mean_absolute_deviation([0.0, 10.0]) == 5.0


def test_negatives():
    assert mean_absolute_deviation([-1.0, -2.0, -3.0, -4.0]) == 1.0


def test_mixed_signs():
    assert mean_absolute_deviation([-2.0, 2.0]) == 2.0
    assert mean_absolute_deviation([-1.0, 0.0, 1.0]) == pytest.approx(2.0 / 3.0)


def test_integers_as_input():
    assert mean_absolute_deviation([1, 2, 3, 4]) == 1.0


def test_known_value():
    # mean = 3, deviations = 4, 2, 0, 2, 4 -> average = 12/5
    assert mean_absolute_deviation([-1.0, 1.0, 3.0, 5.0, 7.0]) == pytest.approx(2.4)


def test_known_value_including_zero():
    # mean = 2.5, deviations = 2.5, 1.5, 1.5, 2.5 -> sum 8.0 / 4 = 2.0
    assert mean_absolute_deviation([0.0, 1.0, 4.0, 5.0]) == pytest.approx(2.0)


def test_floats():
    assert mean_absolute_deviation([1.5, 2.5]) == 0.5
    assert mean_absolute_deviation([0.5, 1.5, 2.5]) == pytest.approx(2.0 / 3.0)


def test_zero_mean():
    assert mean_absolute_deviation([-1.0, 0.0, 1.0]) == pytest.approx(2.0 / 3.0)


def test_result_is_average_not_sum():
    # sum of deviations would be 4.0; average is 1.0
    result = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    assert result != 4.0
    assert result == 1.0


def test_empty_raises():
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_larger_dataset():
    numbers = [2.0, 3.0, 5.0, 7.0, 11.0]
    # mean = 5.6; deviations = 3.6, 2.6, 0.6, 1.4, 5.4 -> sum 13.6 / 5 = 2.72
    assert mean_absolute_deviation(numbers) == pytest.approx(2.72)
