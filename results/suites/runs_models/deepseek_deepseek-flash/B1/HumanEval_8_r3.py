import pytest

from solution import *


def test_empty_list():
    assert sum_product([]) == (0, 1)


def test_single_element():
    assert sum_product([5]) == (5, 5)


def test_single_zero():
    assert sum_product([0]) == (0, 0)


def test_single_one():
    assert sum_product([1]) == (1, 1)


def test_docstring_example():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_two_elements():
    assert sum_product([3, 4]) == (7, 12)


def test_negative_numbers():
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_mixed_positives_and_negatives():
    assert sum_product([-1, 2, -3, 4]) == (2, 24)


def test_contains_zero():
    assert sum_product([1, 0, 5]) == (6, 0)


def test_multiple_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


def test_all_ones():
    assert sum_product([1, 1, 1, 1, 1]) == (5, 1)


def test_all_negative_ones():
    assert sum_product([-1, -1, -1]) == (-3, -1)


def test_result_is_tuple():
    result = sum_product([2, 3])
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert sum_product([]) == (0, 1)


def test_larger_list():
    assert sum_product(list(range(1, 11))) == (55, 3628800)


def test_non_one_negative_product_sign():
    assert sum_product([-2, 3]) == (1, -6)


def test_duplicate_values():
    assert sum_product([2, 2, 2]) == (6, 8)


def test_negative_sum_positive_product():
    assert sum_product([-5, -4]) == (-9, 20)


def test_input_not_mutated():
    numbers = [1, 2, 3]
    sum_product(numbers)
    assert numbers == [1, 2, 3]


def test_two_zeros_and_a_value():
    assert sum_product([0, 7, 0]) == (7, 0)


def test_single_negative():
    assert sum_product([-7]) == (-7, -7)
