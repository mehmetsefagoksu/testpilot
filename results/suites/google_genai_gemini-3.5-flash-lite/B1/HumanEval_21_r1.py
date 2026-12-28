from solution import rescale_to_unit
import pytest


def test_rescale_basic():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_rescale_two_elements():
    assert rescale_to_unit([10.0, 20.0]) == [0.0, 1.0]


def test_rescale_negatives():
    assert rescale_to_unit([-5.0, 0.0, 5.0]) == [0.0, 0.5, 1.0]


def test_rescale_unordered():
    assert rescale_to_unit([3.0, 1.0, 5.0, 2.0, 4.0]) == [0.5, 0.0, 1.0, 0.25, 0.75]


def test_rescale_floats_and_ints():
    assert rescale_to_unit([1, 2, 3]) == [0.0, 0.5, 1.0]
