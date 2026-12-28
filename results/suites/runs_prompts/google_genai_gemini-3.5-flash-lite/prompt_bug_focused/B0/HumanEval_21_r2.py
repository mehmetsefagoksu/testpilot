from solution import *
import pytest


def test_rescale_basic():
    # Docstring example
    result = rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0])
    assert result == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_rescale_negative_and_positive():
    result = rescale_to_unit([-10.0, 0.0, 10.0])
    assert result == [0.0, 0.5, 1.0]


def test_rescale_all_negative():
    result = rescale_to_unit([-5.0, -3.0, -1.0])
    assert result == [0.0, 0.5, 1.0]


def test_rescale_two_elements():
    # Minimum required length per docstring ("of at least two elements")
    result = rescale_to_unit([10.0, 20.0])
    assert result == [0.0, 1.0]


def test_rescale_floats_precision():
    result = rescale_to_unit([1.5, 2.5, 3.5])
    assert result == [0.0, 0.5, 1.0]


def test_rescale_unsorted():
    result = rescale_to_unit([3.0, 1.0, 5.0, 2.0, 4.0])
    assert result == [0.5, 0.0, 1.0, 0.25, 0.75]
