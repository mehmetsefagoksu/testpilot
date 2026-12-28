import pytest

from solution import *


def test_docstring_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_single_element():
    assert mean_absolute_deviation([5.0]) == 0.0
    assert mean_absolute_deviation([0.0]) == 0.0
    assert mean_absolute_deviation([-7.5]) == 0.0


def test_all_equal_values():
    assert mean_absolute_deviation([3.0, 3.0, 3.0]) == 0.0
    assert mean_absolute_deviation([-2.0, -2.0, -2.0, -2.0]) == 0.0


def test_two_elements():
    assert mean_absolute_deviation([0.0, 2.0]) == 1.0
    assert mean_absolute_deviation([-1.0, 1.0]) == 1.0


def test_negative_numbers():
    assert mean_absolute_deviation([-1.0, -2.0, -3.0, -4.0]) == 1.0


def test_mixed_signs():
    assert mean_absolute_deviation([-2.0, 0.0, 2.0]) == pytest.approx(4.0 / 3.0)


def test_zeros():
    assert mean_absolute_deviation([0.0, 0.0, 0.0]) == 0.0


def test_result_is_non_negative():
    data = [-5.0, 1.0, 2.5, 10.0, -0.75]
    assert mean_absolute_deviation(data) >= 0.0


def test_known_value():
    # mean = 2.5, deviations = 2.5, 0.5, 0.5, 2.5 -> average = 1.5
    assert mean_absolute_deviation([0.0, 2.0, 3.0, 5.0]) == 1.5


def test_fractional_values():
    # mean = 0.5, deviations = 0.5, 0.0, 0.5 -> average = 1/3
    assert mean_absolute_deviation([0.0, 0.5, 1.0]) == pytest.approx(1.0 / 3.0)


def test_does_not_mutate_input():
    data = [1.0, 2.0, 3.0, 4.0]
    mean_absolute_deviation(data)
    assert data == [1.0, 2.0, 3.0, 4.0]


def test_integer_input_list():
    assert mean_absolute_deviation([1, 2, 3, 4]) == pytest.approx(1.0)


def test_large_and_small_values():
    assert mean_absolute_deviation([1000.0, 0.0]) == 500.0
    assert mean_absolute_deviation([1e-6, -1e-6]) == pytest.approx(1e-6)
