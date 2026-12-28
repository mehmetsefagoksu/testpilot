import pytest
from solution import rescale_to_unit


def test_rescale_to_unit_basic():
    result = rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0])
    assert result == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_rescale_to_unit_negative_numbers():
    result = rescale_to_unit([-10.0, 0.0, 10.0])
    assert result == [0.0, 0.5, 1.0]


def test_rescale_to_unit_floats():
    result = rescale_to_unit([1.5, 2.5, 3.5])
    assert result == [0.0, 0.5, 1.0]


def test_rescale_to_unit_two_elements():
    result = rescale_to_unit([5.0, 10.0])
    assert result == [0.0, 1.0]


def test_rescale_to_unit_unsorted():
    result = rescale_to_unit([3.0, 1.0, 5.0, 2.0, 4.0])
    assert result == [0.5, 0.0, 1.0, 0.25, 0.75]
