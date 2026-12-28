import pytest

from solution import *


def test_docstring_example():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_two_elements():
    assert rescale_to_unit([0.0, 10.0]) == [0.0, 1.0]
    assert rescale_to_unit([10.0, 0.0]) == [1.0, 0.0]


def test_returns_new_list_preserving_order():
    numbers = [5.0, 1.0, 3.0]
    result = rescale_to_unit(numbers)
    assert result == [1.0, 0.0, 0.5]
    assert numbers == [5.0, 1.0, 3.0]
    assert result is not numbers


def test_min_and_max_positions():
    result = rescale_to_unit([3.0, -1.0, 7.0])
    assert result[0] == pytest.approx(0.5)
    assert result[1] == 0.0
    assert result[2] == 1.0


def test_negative_numbers():
    result = rescale_to_unit([-10.0, -5.0, -2.5])
    assert result[0] == 0.0
    assert result[1] == pytest.approx(5.0 / 7.5)
    assert result[2] == 1.0


def test_crossing_zero():
    result = rescale_to_unit([-1.0, 0.0, 1.0])
    assert result == [0.0, 0.5, 1.0]


def test_duplicates():
    result = rescale_to_unit([1.0, 1.0, 2.0, 2.0])
    assert result == [0.0, 0.0, 1.0, 1.0]


def test_duplicated_min_and_max_positions():
    result = rescale_to_unit([2.0, 0.0, 4.0, 0.0, 4.0, 2.0])
    assert result == [0.5, 0.0, 1.0, 0.0, 1.0, 0.5]


def test_all_between_min_max():
    result = rescale_to_unit([0.0, 0.25, 0.5, 0.75, 1.0])
    assert result == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_zero_min():
    assert rescale_to_unit([0.0, 5.0]) == [0.0, 1.0]


def test_large_values_precision():
    result = rescale_to_unit([1000.0, 2000.0, 3000.0, 4000.0])
    assert result[0] == 0.0
    assert result[1] == pytest.approx(1.0 / 3.0)
    assert result[2] == pytest.approx(2.0 / 3.0)
    assert result[3] == 1.0


def test_all_elements_equal_raises():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([2.0, 2.0])


def test_single_element_raises():
    with pytest.raises(ZeroDivisionError):
        rescale_to_unit([1.5])


def test_empty_input_raises():
    with pytest.raises(ValueError):
        rescale_to_unit([])


def test_fractional_shifts():
    result = rescale_to_unit([0.4, 0.8, 1.2])
    assert result[0] == 0.0
    assert result[1] == pytest.approx(0.5)
    assert result[2] == 1.0


def test_tiny_and_large_mix():
    result = rescale_to_unit([-1e6, 0.0, 1e6])
    assert result[0] == 0.0
    assert result[1] == pytest.approx(0.5)
    assert result[2] == 1.0
