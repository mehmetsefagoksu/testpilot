import pytest
from solution import *


def test_docstring_example():
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_two_elements():
    assert rescale_to_unit([2.0, 5.0]) == [0.0, 1.0]
    assert rescale_to_unit([5.0, 2.0]) == [1.0, 0.0]


def test_negative_numbers():
    assert rescale_to_unit([-5.0, 0.0, 5.0]) == [0.0, 0.5, 1.0]
    assert rescale_to_unit([-3.0, -1.0]) == [0.0, 1.0]


def test_all_negative():
    result = rescale_to_unit([-10.0, -6.0, -2.0])
    assert result == pytest.approx([0.0, 0.5, 1.0])


def test_already_unit_range():
    assert rescale_to_unit([0.0, 1.0]) == [0.0, 1.0]
    assert rescale_to_unit([1.0, 0.0]) == [1.0, 0.0]


def test_zeros_in_middle():
    assert rescale_to_unit([-2.0, 0.0, 2.0]) == [0.0, 0.5, 1.0]


def test_duplicate_values():
    assert rescale_to_unit([1.0, 1.0, 3.0, 3.0]) == [0.0, 0.0, 1.0, 1.0]


def test_preserves_order_and_length():
    numbers = [3.0, 1.0, 4.0, 1.0, 5.0]
    result = rescale_to_unit(numbers)
    assert len(result) == len(numbers)
    assert result == pytest.approx([0.5, 0.0, 0.75, 0.0, 1.0])


def test_min_is_zero_max_is_one():
    result = rescale_to_unit([10.0, 20.0, 30.0, 40.0, 50.0])
    assert min(result) == 0.0
    assert max(result) == 1.0


def test_large_values():
    result = rescale_to_unit([1000.0, 2000.0, 3000.0])
    assert result == pytest.approx([0.0, 0.5, 1.0])


def test_fractional_spacing():
    result = rescale_to_unit([0.0, 10.0])
    assert result == [0.0, 1.0]
    result = rescale_to_unit([2.0, 2.0, 2.5, 4.0])
    assert result == pytest.approx([0.0, 0.0, 0.25, 1.0])


def test_input_not_mutated():
    numbers = [1.0, 2.0, 3.0]
    original = list(numbers)
    rescale_to_unit(numbers)
    assert numbers == original
