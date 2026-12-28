import pytest
from solution import *


def test_empty_list():
    assert sum_product([]) == (0, 1)


def test_single_element():
    assert sum_product([5]) == (5, 5)


def test_single_zero():
    assert sum_product([0]) == (0, 0)


def test_single_negative():
    assert sum_product([-3]) == (-3, -3)


def test_positive_numbers():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_two_numbers():
    assert sum_product([2, 3]) == (5, 6)


def test_with_zero():
    assert sum_product([1, 2, 0, 4]) == (7, 0)


def test_multiple_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


def test_negative_numbers():
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_mixed_signs_even_negatives():
    assert sum_product([-1, 2, -3]) == (-2, 6)


def test_mixed_signs_odd_negatives():
    assert sum_product([-1, 2, 3]) == (4, -6)


def test_mixed_signs_with_zero():
    assert sum_product([-1, 2, 0]) == (1, 0)


def test_all_ones():
    assert sum_product([1, 1, 1, 1]) == (4, 1)


def test_negative_ones():
    assert sum_product([-1, -1, -1, -1]) == (-4, 1)


def test_large_numbers():
    assert sum_product([1000, 2000, 3000]) == (6000, 6000000000)


def test_order_independence_sum_and_product():
    assert sum_product([3, 1, 2]) == (6, 6)


def test_tuple_type_returned():
    result = sum_product([1, 2])
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert result[0] == 3
    assert result[1] == 2


def test_result_indices():
    s, p = sum_product([2, 4, 6])
    assert s == 12
    assert p == 48


def test_list_with_one_negative_and_positive():
    assert sum_product([-5, 5]) == (0, -25)


def test_many_elements():
    numbers = [1, 2, 3, 4, 5, 6]
    assert sum_product(numbers) == (21, 720)
