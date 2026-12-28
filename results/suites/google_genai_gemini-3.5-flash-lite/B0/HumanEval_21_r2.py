from solution import *


def test_rescale_to_unit_basic():
    # Example from docstring
    result = rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0])
    assert result == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_rescale_to_unit_two_elements():
    # Minimum required elements length (2)
    result = rescale_to_unit([10.0, 20.0])
    assert result == [0.0, 1.0]


def test_rescale_to_unit_negative_numbers():
    # List containing negative numbers
    result = rescale_to_unit([-5.0, 0.0, 5.0])
    assert result == [0.0, 0.5, 1.0]


def test_rescale_to_unit_floats_and_integers():
    # Handling standard floats
    result = rescale_to_unit([1.5, 2.5, 3.5])
    assert result == [0.0, 0.5, 1.0]


def test_rescale_to_unit_unsorted():
    # Unsorted list input
    result = rescale_to_unit([3.0, 1.0, 5.0, 2.0, 4.0])
    assert result == [0.5, 0.0, 1.0, 0.25, 0.75]
