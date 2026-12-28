import pytest
from solution import *


def test_docstring_example():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_already_zero_to_one():
    assert rescale_to_unit([0.0, 1.0]) == [0.0, 1.0]


def test_two_elements_any_order():
    assert rescale_to_unit([5.0, 1.0]) == [1.0, 0.0]


def test_two_equal_elements_raises_zero_division():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([2.0, 2.0])


def test_negatives():
    assert rescale_to_unit([-3.0, -1.0, 1.0]) == [0.0, 0.5, 1.0]


def test_all_negative():
    result = rescale_to_unit([-10.0, -5.0, -1.0])
    assert result == [0.0, pytest.approx(5.0 / 9.0), 1.0]


def test_mixed_negative_positive():
    result = rescale_to_unit([-4.0, 0.0, 4.0])
    assert result == [0.0, 0.5, 1.0]


def test_unsorted_input():
    result = rescale_to_unit([4.0, 0.0, 2.0])
    assert result == [1.0, 0.0, 0.5]


def test_duplicate_min_and_max():
    result = rescale_to_unit([1.0, 1.0, 3.0, 3.0])
    assert result == [0.0, 0.0, 1.0, 1.0]


def test_large_values():
    result = rescale_to_unit([1000.0, 2000.0, 3000.0])
    assert result == [0.0, 0.5, 1.0]


def test_floats_precision():
    result = rescale_to_unit([0.1, 0.2, 0.3])
    assert result[0] == 0.0
    assert result[2] == 1.0
    assert result[1] == pytest.approx(0.5)


def test_input_not_mutated():
    data = [1.0, 3.0, 5.0]
    copy = list(data)
    rescale_to_unit(data)
    assert data == copy


def test_returns_list():
    result = rescale_to_unit([1.0, 2.0])
    assert isinstance(result, list)


def test_single_value_list_raises():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([3.0])


def test_all_equal_many_raises():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([4.0, 4.0, 4.0])


def test_min_first_and_last():
    result = rescale_to_unit([0.0, 0.5, 1.0, 0.25])
    assert result == [0.0, 0.5, 1.0, 0.25]
