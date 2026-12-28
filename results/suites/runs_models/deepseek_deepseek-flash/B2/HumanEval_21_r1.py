import pytest

from solution import *


def test_docstring_example():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_two_elements():
    assert rescale_to_unit([1.0, 2.0]) == [0.0, 1.0]
    assert rescale_to_unit([2.0, 1.0]) == [1.0, 0.0]


def test_negative_values():
    assert rescale_to_unit([-1.0, 0.0, 1.0]) == [0.0, 0.5, 1.0]


def test_all_negative():
    assert rescale_to_unit([-5.0, -3.0, -1.0]) == [0.0, 0.5, 1.0]


def test_zeros_and_positives():
    assert rescale_to_unit([0.0, 0.0, 5.0]) == [0.0, 0.0, 1.0]


def test_unordered_input():
    assert rescale_to_unit([5.0, 1.0, 3.0]) == [1.0, 0.0, 0.5]


def test_duplicates():
    assert rescale_to_unit([2.0, 2.0, 4.0, 4.0]) == [0.0, 0.0, 1.0, 1.0]


def test_custom_bounds():
    result = rescale_to_unit([10.0, 20.0, 30.0])
    assert result == pytest.approx([0.0, 0.5, 1.0])


def test_repeated_values_in_middle():
    assert rescale_to_unit([0.0, 2.0, 2.0, 4.0]) == [0.0, 0.5, 0.5, 1.0]


def test_float_precision():
    result = rescale_to_unit([0.1, 1.1, 2.1])
    assert result == pytest.approx([0.0, 0.5, 1.0])


def test_large_spread():
    result = rescale_to_unit([-1e6, 0.0, 1e6])
    assert result == pytest.approx([0.0, 0.5, 1.0])


def test_input_not_mutated():
    numbers = [1.0, 2.0, 3.0]
    rescale_to_unit(numbers)
    assert numbers == [1.0, 2.0, 3.0]
