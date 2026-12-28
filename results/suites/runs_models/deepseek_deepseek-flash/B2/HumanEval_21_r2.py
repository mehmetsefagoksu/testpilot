import pytest
from solution import *


def test_docstring_example():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_two_elements():
    assert rescale_to_unit([2.0, 5.0]) == [0.0, 1.0]


def test_preserves_order_of_input():
    assert rescale_to_unit([5.0, 1.0, 3.0]) == [1.0, 0.0, 0.5]


def test_negative_numbers():
    assert rescale_to_unit([-2.0, 0.0, 2.0]) == [0.0, 0.5, 1.0]


def test_all_negative():
    assert rescale_to_unit([-5.0, -1.0]) == [0.0, 1.0]


def test_duplicated_values():
    assert rescale_to_unit([0.0, 5.0, 5.0, 10.0]) == [0.0, 0.5, 0.5, 1.0]


def test_float_precision():
    result = rescale_to_unit([0.1, 0.2, 0.3])
    assert result[0] == 0.0
    assert result[2] == 1.0
    assert result[1] == pytest.approx(0.5)


def test_ints_accepted():
    assert rescale_to_unit([0, 1, 2, 3, 4]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_unchanged_when_only_min_and_max():
    assert rescale_to_unit([-1.0, 1.0]) == [0.0, 1.0]


def test_large_range():
    assert rescale_to_unit([-1000.0, 0.0, 1000.0]) == [0.0, 0.5, 1.0]
