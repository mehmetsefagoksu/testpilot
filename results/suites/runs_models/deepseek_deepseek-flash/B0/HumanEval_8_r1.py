import pytest
from solution import sum_product


def test_empty_list():
    assert sum_product([]) == (0, 1)


def test_single_positive():
    assert sum_product([5]) == (5, 5)


def test_single_zero():
    assert sum_product([0]) == (0, 0)


def test_single_negative():
    assert sum_product([-3]) == (-3, -3)


def test_docstring_example():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_contains_zero_product():
    assert sum_product([1, 2, 0, 4]) == (7, 0)


def test_negatives():
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_mixed_signs_odd_count():
    assert sum_product([-2, 3, -4]) == (-3, 24)


def test_mixed_signs_even_negatives():
    assert sum_product([-2, -3, 4]) == (-1, 24)


def test_all_ones():
    assert sum_product([1, 1, 1]) == (3, 1)


def test_all_minus_ones():
    assert sum_product([-1, -1, -1, -1]) == (-4, 1)


def test_multiple_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


def test_zero_and_negative():
    assert sum_product([-5, 0]) == (-5, 0)


def test_return_type_is_tuple():
    result = sum_product([2, 3])
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_larger_list():
    numbers = list(range(1, 6))
    assert sum_product(numbers) == (15, 120)


def test_negative_sum_positive_product():
    assert sum_product([-10, -1]) == (-11, 10)


def test_positive_sum_negative_product():
    assert sum_product([10, -1]) == (9, -10)
