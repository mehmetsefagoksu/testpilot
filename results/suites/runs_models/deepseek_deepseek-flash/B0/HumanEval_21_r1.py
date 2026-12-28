import pytest
from solution import *


def test_docstring_example():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_two_elements():
    assert rescale_to_unit([0.0, 10.0]) == [0.0, 1.0]
    assert rescale_to_unit([10.0, 0.0]) == [1.0, 0.0]


def test_order_preserved_unsorted():
    assert rescale_to_unit([3.0, 1.0, 2.0]) == [1.0, 0.0, 0.5]


def test_negative_values():
    assert rescale_to_unit([-5.0, 0.0, 5.0]) == [0.0, 0.5, 1.0]
    assert rescale_to_unit([-10.0, -5.0]) == [0.0, 1.0]


def test_all_negative():
    assert rescale_to_unit([-9.0, -3.0]) == [0.0, 1.0]


def test_floats_with_decimals():
    result = rescale_to_unit([0.5, 1.0, 1.5])
    assert result == [0.0, 0.5, 1.0]


def test_duplicates():
    assert rescale_to_unit([1.0, 1.0, 5.0, 5.0]) == [0.0, 0.0, 1.0, 1.0]


def test_does_not_mutate_input():
    numbers = [1.0, 2.0, 3.0]
    rescale_to_unit(numbers)
    assert numbers == [1.0, 2.0, 3.0]


def test_returns_new_list():
    numbers = [1.0, 2.0, 3.0]
    result = rescale_to_unit(numbers)
    assert result is not numbers


def test_integers_are_accepted():
    assert rescale_to_unit([1, 2, 3]) == [0.0, 0.5, 1.0]


def test_unsorted_with_min_max_in_middle():
    assert rescale_to_unit([2.0, 10.0, 0.0, 4.0]) == [0.2, 1.0, 0.0, 0.4]
