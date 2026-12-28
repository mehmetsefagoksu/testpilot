import pytest
from solution import *


def test_docstring_example():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_two_elements():
    assert rescale_to_unit([1.0, 2.0]) == [0.0, 1.0]


def test_two_elements_reversed():
    assert rescale_to_unit([2.0, 1.0]) == [1.0, 0.0]


def test_unsorted_input():
    assert rescale_to_unit([3.0, 1.0, 5.0, 2.0, 4.0]) == [0.5, 0.0, 1.0, 0.25, 0.75]


def test_negatives():
    assert rescale_to_unit([-2.0, -1.0, 0.0, 1.0, 2.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_all_negative():
    assert rescale_to_unit([-5.0, -3.0, -1.0]) == [0.0, 0.5, 1.0]


def test_floats_and_duplicates():
    assert rescale_to_unit([0.5, 0.5, 1.5]) == [0.0, 0.0, 1.0]


def test_mixed_duplicates():
    assert rescale_to_unit([2.0, 2.0, 4.0, 4.0]) == [0.0, 0.0, 1.0, 1.0]


def test_zeros_and_positive():
    assert rescale_to_unit([0.0, 0.0, 10.0]) == [0.0, 0.0, 1.0]


def test_min_and_max_at_ends():
    assert rescale_to_unit([-1.0, 0.0, 1.0]) == [0.0, 0.5, 1.0]


def test_three_elements_float():
    assert rescale_to_unit([1.0, 3.0, 5.0]) == [0.0, 0.5, 1.0]


def test_does_not_mutate_input():
    numbers = [1.0, 2.0, 3.0]
    result = rescale_to_unit(numbers)
    assert numbers == [1.0, 2.0, 3.0]
    assert result == [0.0, 0.5, 1.0]


def test_close_to_expected_float():
    result = rescale_to_unit([1.0, 2.0, 4.0])
    assert pytest.approx(result) == [0.0, 1.0 / 3.0, 1.0]
