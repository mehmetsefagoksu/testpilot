import pytest
from solution import *


def test_docstring_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_single_element():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_two_elements():
    # mean = 2.0, deviations = |0-2| + |4-2| = 4, /2 = 2.0
    assert mean_absolute_deviation([0.0, 4.0]) == 2.0


def test_all_equal_values():
    assert mean_absolute_deviation([3.0, 3.0, 3.0]) == 0.0


def test_negative_numbers():
    # mean = -3.0, deviations: |-1+3|+| -3+3|+|-5+3| = 2+0+2 = 4, /3
    result = mean_absolute_deviation([-1.0, -3.0, -5.0])
    assert result == pytest.approx(4 / 3)


def test_mixed_signs():
    # mean = 0.0, deviations: 1 + 2 + 3 = 6, /3 = 2.0
    assert mean_absolute_deviation([-1.0, 2.0, -3.0, 2.0]) == pytest.approx(
        (abs(-1.0) + abs(2.0) + abs(-3.0) + abs(2.0)) / 4
    )


def test_zeros():
    assert mean_absolute_deviation([0.0, 0.0, 0.0]) == 0.0


def test_floats_precision():
    # mean = 1.5, deviations: 0.5 + 0.5 + 0.5 + 0.5 = 2.0, /4 = 0.5
    assert mean_absolute_deviation([1.0, 2.0, 2.0, 1.0]) == pytest.approx(0.5)


def test_large_positive_values():
    # mean = 1000.0, deviations: 1000 + 1000 = 2000, /2 = 1000.0
    assert mean_absolute_deviation([0.0, 2000.0]) == pytest.approx(1000.0)


def test_symmetric_distribution():
    # mean = 0, deviations: 4 + 3 + 0 + 3 + 4 = 14, /5 = 2.8
    assert mean_absolute_deviation([-4.0, -3.0, 0.0, 3.0, 4.0]) == pytest.approx(2.8)


def test_unsorted_input():
    assert mean_absolute_deviation([4.0, 1.0, 3.0, 2.0]) == pytest.approx(1.0)


def test_non_integer_result():
    # mean = 5/3, deviations: |0-5/3| + |1-5/3| + |4-5/3|
    # = 5/3 + 2/3 + 7/3 = 14/3, divided by 3 = 14/9
    assert mean_absolute_deviation([0.0, 1.0, 4.0]) == pytest.approx(14 / 9)


def test_returns_float_for_integer_input():
    result = mean_absolute_deviation([1, 2, 3, 4])
    assert isinstance(result, float)
    assert result == 1.0
