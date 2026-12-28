import pytest
from solution import sum_product


def test_sum_product_empty():
    assert sum_product([]) == (0, 1)


def test_sum_product_single_element():
    assert sum_product([5]) == (5, 5)


def test_sum_product_multiple_positive_elements():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_sum_product_with_zeros():
    assert sum_product([0, 5, 10]) == (15, 0)
    assert sum_product([0]) == (0, 0)


def test_sum_product_with_negative_numbers():
    # sum: (-1) + (-2) + (-3) = -6
    # product: (-1) * (-2) * (-3) = -6
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_sum_product_mixed_signs():
    # sum: 1 + (-2) + 3 = 2
    # product: 1 * (-2) * 3 = -6
    assert sum_product([1, -2, 3]) == (2, -6)
