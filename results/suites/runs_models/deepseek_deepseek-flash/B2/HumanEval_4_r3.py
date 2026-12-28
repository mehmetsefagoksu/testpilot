import pytest

from solution import *


def test_docstring_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_single_element():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_all_equal_values():
    assert mean_absolute_deviation([2.0, 2.0, 2.0]) == 0.0


def test_two_elements():
    # mean = 2.0 -> |0-2| + |4-2| = 4 -> /2 = 2.0
    assert mean_absolute_deviation([0.0, 4.0]) == 2.0


def test_zeros():
    assert mean_absolute_deviation([0.0, 0.0, 0.0]) == 0.0


def test_negative_numbers():
    # mean = -2.0 -> |-4+2| + |-2+2| + |0+2| = 4 -> /3
    result = mean_absolute_deviation([-4.0, -2.0, 0.0])
    assert result == pytest.approx(4.0 / 3.0)


def test_mixed_signs():
    # mean = 0.0 -> (2 + 1 + 0 + 1 + 2) / 5 = 1.2
    result = mean_absolute_deviation([-2.0, -1.0, 0.0, 1.0, 2.0])
    assert result == pytest.approx(1.2)


def test_integers_list():
    # mean = 2 -> (1 + 0 + 1) / 3
    result = mean_absolute_deviation([1, 2, 3])
    assert result == pytest.approx(2.0 / 3.0)


def test_floats_precision():
    # mean = 0.5 -> (0.5 + 0.5) / 2 = 0.5
    assert mean_absolute_deviation([0.0, 1.0]) == pytest.approx(0.5)


def test_large_values():
    result = mean_absolute_deviation([1000.0, 2000.0, 3000.0, 4000.0])
    assert result == pytest.approx(1000.0)


def test_non_symmetric():
    # mean = (1+1+7)/3 = 3 -> (2+2+4)/3 = 8/3
    result = mean_absolute_deviation([1.0, 1.0, 7.0])
    assert result == pytest.approx(8.0 / 3.0)


def test_empty_list_raises():
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])
