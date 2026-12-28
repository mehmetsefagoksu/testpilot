from solution import rescale_to_unit
import pytest


def test_basic_example():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_two_elements():
    assert rescale_to_unit([10.0, 20.0]) == [0.0, 1.0]


def test_negative_numbers():
    assert rescale_to_unit([-5.0, 0.0, 5.0]) == [0.0, 0.5, 1.0]


def test_all_negative_numbers():
    assert rescale_to_unit([-10.0, -6.0, -2.0]) == [0.0, 0.5, 1.0]


def test_floats_precision():
    res = rescale_to_unit([1.5, 2.0, 3.5])
    expected = [0.0, 0.25, 1.0]
    for r, e in zip(res, expected):
        assert pytest.approx(r) == e


def test_unsorted_list():
    assert rescale_to_unit([3.0, 1.0, 5.0, 2.0, 4.0]) == [0.5, 0.0, 1.0, 0.25, 0.75]


def test_duplicates():
    # If all numbers are identical, max_number - min_number is 0 leading to ZeroDivisionError
    # We test what happens or if it's expected behavior according to implementation (which will raise ZeroDivisionError).
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([2.0, 2.0])
