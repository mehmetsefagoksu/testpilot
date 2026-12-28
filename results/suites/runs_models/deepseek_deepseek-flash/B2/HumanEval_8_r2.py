from solution import *


def test_empty_list():
    assert sum_product([]) == (0, 1)


def test_docstring_example():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_single_element():
    assert sum_product([5]) == (5, 5)


def test_single_zero():
    assert sum_product([0]) == (0, 0)


def test_zero_in_list():
    assert sum_product([1, 0, 3]) == (4, 0)


def test_negatives():
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_mixed_signs():
    assert sum_product([-2, 5]) == (3, -10)


def test_negatives_and_positive():
    assert sum_product([-1, 2, -3, 4]) == (2, 24)


def test_negative_single():
    assert sum_product([-7]) == (-7, -7)


def test_ones():
    assert sum_product([1, 1, 1]) == (3, 1)


def test_negative_ones():
    assert sum_product([-1, -1]) == (-2, 1)


def test_multiple_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


def test_larger_values():
    assert sum_product([10, 20, 30]) == (60, 6000)


def test_two_elements():
    assert sum_product([2, 3]) == (5, 6)


def test_return_type_is_tuple():
    result = sum_product([1, 2])
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_empty_return_values():
    result = sum_product([])
    assert isinstance(result, tuple)
    assert result[0] == 0
    assert result[1] == 1
