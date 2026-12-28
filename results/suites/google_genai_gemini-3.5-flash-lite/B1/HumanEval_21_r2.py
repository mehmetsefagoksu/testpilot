from solution import rescale_to_unit
import pytest

def test_docstring_example():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]

def test_negative_numbers():
    assert rescale_to_unit([-2.0, 0.0, 2.0]) == [0.0, 0.5, 1.0]

def test_two_elements():
    assert rescale_to_unit([10.0, 20.0]) == [0.0, 1.0]

def test_floats_and_integers():
    assert rescale_to_unit([0, 5, 10]) == [0.0, 0.5, 1.0]

def test_identical_numbers_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([5.0, 5.0])

def test_unsorted_list():
    assert rescale_to_unit([3.0, 1.0, 5.0, 2.0, 4.0]) == [0.5, 0.0, 1.0, 0.25, 0.75]
