import pytest
from solution import *


def test_docstring_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_single_element():
    assert mean_absolute_deviation([5.0]) == 0.0
    assert mean_absolute_deviation([0.0]) == 0.0
    assert mean_absolute_deviation([-3.5]) == 0.0


def test_identical_elements():
    assert mean_absolute_deviation([2.0, 2.0, 2.0]) == 0.0
    assert mean_absolute_deviation([-7.0, -7.0, -7.0]) == 0.0


def test_two_elements():
    # mean = 2.0, deviations 1 and 1 -> 1.0
    assert mean_absolute_deviation([1.0, 3.0]) == 1.0
    assert mean_absolute_deviation([0.0, 10.0]) == 5.0
    assert mean_absolute_deviation([-1.0, 1.0]) == 1.0


def test_negatives():
    # mean = -2, deviations 1, 0, 1 -> 2/3
    assert mean_absolute_deviation([-3.0, -2.0, -1.0]) == pytest.approx(2 / 3)
    # mean = 0, deviations 2, 2 -> 2.0
    assert mean_absolute_deviation([-2.0, 2.0]) == 2.0


def test_mixed_signs():
    # mean = 0, deviations 1, 2, 3 -> 2.0
    assert mean_absolute_deviation([-1.0, 2.0, -3.0, 0.0, 2.0]) == pytest.approx(1.6)


def test_zero_mean():
    assert mean_absolute_deviation([-1.0, 0.0, 1.0]) == pytest.approx(2 / 3)


def test_non_integer_values():
    # mean = 1.5, deviations 0.5, 0.5, 0.5, 0.5 -> 0.5
    assert mean_absolute_deviation([1.0, 1.0, 2.0, 2.0]) == 0.5
    # mean = 1.0, deviations 0.5, 0.5 -> 0.5
    assert mean_absolute_deviation([0.5, 1.5]) == 0.5


def test_constant_shift_invariance():
    base = [1.0, 2.0, 3.0, 4.0]
    shifted = [x + 10.0 for x in base]
    assert mean_absolute_deviation(shifted) == mean_absolute_deviation(base)


def test_scale_invariance():
    base = [1.0, 2.0, 3.0, 4.0]
    scaled = [x * 3.0 for x in base]
    assert mean_absolute_deviation(scaled) == pytest.approx(3.0 * mean_absolute_deviation(base))


def test_known_values():
    # mean = 3, deviations 2,1,0,1,2 -> 6/5
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0, 5.0]) == pytest.approx(1.2)
    # mean = 5, deviations 4,2,0,2,4 -> 12/5
    assert mean_absolute_deviation([1.0, 3.0, 5.0, 7.0, 9.0]) == pytest.approx(2.4)


def test_non_negative_result():
    assert mean_absolute_deviation([-100.0, 3.0, 42.0, -0.5]) >= 0.0


def test_empty_list_raises():
    with pytest.raises(ZeroDivisionError):
        mean_absolute_deviation([])


def test_large_dataset():
    numbers = [float(i) for i in range(101)]
    # mean = 50, average |i - 50| over 101 elements = (2 * sum(1..50)) / 101
    expected = (2 * sum(range(1, 51))) / 101
    assert mean_absolute_deviation(numbers) == pytest.approx(expected)
