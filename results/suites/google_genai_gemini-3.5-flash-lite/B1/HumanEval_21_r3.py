from solution import rescale_to_unit
import pytest

def test_rescale_to_unit_basic():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]

def test_rescale_to_unit_two_elements():
    assert rescale_to_unit([10.0, 20.0]) == [0.0, 1.0]

def test_rescale_to_unit_negative_numbers():
    assert rescale_to_unit([-5.0, 0.0, 5.0]) == [0.0, 0.5, 1.0]

def test_rescale_to_unit_floats():
    res = rescale_to_unit([1.5, 2.5, 3.5])
    assert res == [0.0, 0.5, 1.0]

def test_rescale_to_unit_unsorted():
    assert rescale_to_unit([3.0, 1.0, 5.0, 2.0, 4.0]) == [0.5, 0.0, 1.0, 0.25, 0.75]

def test_rescale_to_unit_same_elements():
    # If all numbers are identical, division by zero occurs (ZeroDivisionError)
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([2.0, 2.0])
