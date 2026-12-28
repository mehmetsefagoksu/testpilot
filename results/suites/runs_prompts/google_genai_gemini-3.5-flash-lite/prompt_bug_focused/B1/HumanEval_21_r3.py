from solution import rescale_to_unit
import pytest


def test_basic_example():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_two_elements():
    assert rescale_to_unit([10.0, 20.0]) == [0.0, 1.0]


def test_negative_and_positive_numbers():
    assert rescale_to_unit([-5.0, 0.0, 5.0]) == [0.0, 0.5, 1.0]


def test_all_negative_numbers():
    assert rescale_to_unit([-10.0, -6.0, -2.0]) == [0.0, 0.5, 1.0]


def test_floating_point_precision():
    res = rescale_to_unit([1.5, 2.5, 3.5])
    assert res == [0.0, 0.5, 1.0]


def test_unsorted_list():
    assert rescale_to_unit([3.0, 1.0, 5.0, 2.0, 4.0]) == [0.5, 0.0, 1.0, 0.25, 0.75]
