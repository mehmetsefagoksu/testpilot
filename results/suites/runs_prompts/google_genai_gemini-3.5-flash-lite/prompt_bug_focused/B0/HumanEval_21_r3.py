from solution import *
import pytest


def test_rescale_basic():
    # Docstring example
    result = rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0])
    assert result == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_rescale_two_elements():
    # Minimum required elements: at least two elements
    assert rescale_to_unit([10.0, 20.0]) == [0.0, 1.0]
    assert rescale_to_unit([-5.0, 5.0]) == [0.0, 1.0]


def test_rescale_negative_numbers():
    # Negative numbers and mixed signs
    assert rescale_to_unit([-2.0, -1.0, 0.0]) == [0.0, 0.5, 1.0]


def test_rescale_floats_precision():
    # Floating point numbers
    result = rescale_to_unit([0.5, 1.5, 2.5])
    assert result == [0.0, 0.5, 1.0]


def test_rescale_unsorted():
    # Unsorted input to ensure order is preserved
    assert rescale_to_unit([3.0, 1.0, 5.0, 2.0, 4.0]) == [0.5, 0.0, 1.0, 0.25, 0.75]


def test_rescale_duplicates():
    # Duplicate min or max values
    assert rescale_to_unit([1.0, 1.0, 3.0, 3.0]) == [0.0, 0.0, 1.0, 1.0]


def test_rescale_zero_division():
    # When all elements are identical, max_number - min_number is 0,
    # leading to ZeroDivisionError. This tests that behavior (or documents it).
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([5.0, 5.0])
