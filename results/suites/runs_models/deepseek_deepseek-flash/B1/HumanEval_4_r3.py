import pytest

from solution import *


def test_docstring_example():
    assert mean_absolute_deviation([1.0, 2.0, 3.0, 4.0]) == 1.0


def test_single_element():
    assert mean_absolute_deviation([5.0]) == 0.0


def test_identical_values():
    assert mean_absolute_deviation([3.0, 3.0, 3.0, 3.0]) == 0.0


def test_all_zeros():
    assert mean_absolute_deviation([0.0, 0.0, 0.0]) == 0.0


def test_all_negative_values():
    assert mean_absolute_deviation([-1.0, -2.0, -3.0, -4.0]) == 1.0


def test_symmetry_around_zero():
    # values symmetric about 0 -> mean 0
    result = mean_absolute_deviation([-2.0, -1.0, 1.0, 2.0])
    assert result == pytest.approx(1.5)


def test_two_elements():
    assert mean_absolute_deviation([0.0, 10.0]) == 5.0


def test_constant_offset_invariance():
    # MAD is invariant under shifting all values by a constant
    base = mean_absolute_deviation([1.0, 2.0, 3.0, 4.0])
    shifted = mean_absolute_deviation([101.0, 102.0, 103.0, 104.0])
    assert shifted == pytest.approx(base)


def test_result_is_non_negative():
    assert mean_absolute_deviation([-5.0, 3.0, 12.0, -8.0]) >= 0.0


def test_fractional_values():
    # mean = (0.5 + 1.5 + 2.5)/3 = 1.5 -> devs 1, 0, 1 -> 2/3
    assert mean_absolute_deviation([0.5, 1.5, 2.5]) == pytest.approx(2.0 / 3.0)


def test_known_dataset():
    # numbers: 2, 4, 4, 4, 5, 5, 7, 9 -> mean 5
    # deviations: 3, 1, 1, 1, 0, 0, 2, 4 -> sum 12 -> 1.5
    assert mean_absolute_deviation([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0]) == pytest.approx(1.5)


def test_large_magnitude_values():
    assert mean_absolute_deviation([1e6, 2e6, 3e6]) == pytest.approx(2e6 / 3.0)


def test_does_not_mutate_input():
    numbers = [1.0, 2.0, 3.0, 4.0]
    mean_absolute_deviation(numbers)
    assert numbers == [1.0, 2.0, 3.0, 4.0]


def test_accepts_tuple_or_sequence():
    assert mean_absolute_deviation((1.0, 2.0, 3.0, 4.0)) == 1.0


def test_accepts_integers():
    assert mean_absolute_deviation([1, 2, 3, 4]) == 1.0
