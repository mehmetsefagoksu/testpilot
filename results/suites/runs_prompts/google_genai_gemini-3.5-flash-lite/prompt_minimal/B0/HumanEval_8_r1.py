import pytest
from solution import sum_product


def test_sum_product_empty_list():
    assert sum_product([]) == (0, 1)


def test_sum_product_positive_numbers():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_sum_product_single_element():
    assert sum_product([5]) == (5, 5)


def test_sum_product_with_zeros():
    # Sum: 0 + 0 + 5 = 5
    # Product: 0 * 0 * 5 = 0
    assert sum_product([0, 0, 5]) == (5, 0)


def test_sum_product_negative_numbers():
    # Sum: -1 + -2 + -3 = -6
    # Product: (-1) * (-2) * (-3) = -6
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_sum_product_mixed_numbers():
    # Sum: 1 + (-2) + 3 = 2
    # Product: 1 * (-2) * 3 = -6
    assert sum_product([1, -2, 3]) == (2, -6)
