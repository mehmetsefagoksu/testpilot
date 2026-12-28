from solution import *
import pytest


def test_rescale_basic():
    # Example from the docstring
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_rescale_two_elements():
    # Minimum required length (at least two elements)
    assert rescale_to_unit([10.0, 20.0]) == [0.0, 1.0]


def test_rescale_negative_numbers():
    # Handling negative numbers
    assert rescale_to_unit([-5.0, 0.0, 5.0]) == [0.0, 0.5, 1.0]


def test_rescale_floats_precision():
    # Floating point values with decimals
    result = rescale_to_unit([1.5, 2.5, 3.5])
    expected = [0.0, 0.5, 1.0]
    for r, e in zip(result, expected):
        assert r == pytest.approx(e)


def test_rescale_unsorted():
    # Order of elements should not matter for the transformation values
    assert rescale_to_unit([3.0, 1.0, 5.0, 2.0, 4.0]) == [0.5, 0.0, 1.0, 0.25, 0.75]


def test_rescale_with_duplicates():
    # Multiple occurrences of min or max values
    assert rescale_to_unit([1.0, 1.0, 5.0, 5.0]) == [0.0, 0.0, 1.0, 1.0]


def test_rescale_integers_as_floats():
    # Passing integers if accepted by type annotation/duck typing
    assert rescale_to_unit([0, 10, 20]) == [0.0, 0.5, 1.0]
