import pytest
from solution import *


def test_docstring_example():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_two_elements():
    assert rescale_to_unit([3.0, 7.0]) == [0.0, 1.0]
    assert rescale_to_unit([7.0, 3.0]) == [1.0, 0.0]


def test_unsorted_input():
    assert rescale_to_unit([5.0, 1.0, 3.0]) == [1.0, 0.0, 0.5]


def test_duplicates():
    result = rescale_to_unit([2.0, 2.0, 4.0])
    assert result == [0.0, 0.0, 1.0]


def test_negative_numbers():
    assert rescale_to_unit([-5.0, 0.0, 5.0]) == [0.0, 0.5, 1.0]


def test_all_negative():
    assert rescale_to_unit([-10.0, -5.0, -1.0]) == [0.0, pytest.approx(5.0 / 9.0), 1.0]


def test_floats():
    result = rescale_to_unit([0.5, 1.5])
    assert result == [0.0, 1.0]


def test_min_at_start_max_in_middle():
    assert rescale_to_unit([0.0, 10.0, 5.0]) == [0.0, 1.0, 0.5]


def test_larger_range():
    assert rescale_to_unit([10.0, 20.0, 30.0, 40.0]) == [0.0, pytest.approx(1.0 / 3.0), pytest.approx(2.0 / 3.0), 1.0]


def test_result_length_preserved():
    nums = [1.0, 2.0, 3.0]
    assert len(rescale_to_unit(nums)) == len(nums)


def test_input_not_mutated():
    nums = [1.0, 2.0, 3.0]
    rescale_to_unit(nums)
    assert nums == [1.0, 2.0, 3.0]
