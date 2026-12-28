from solution import *


def test_empty_list():
    assert sum_product([]) == (0, 1)


def test_single_element_one():
    assert sum_product([1]) == (1, 1)


def test_single_element_zero():
    assert sum_product([0]) == (0, 0)


def test_single_element_negative():
    assert sum_product([-5]) == (-5, -5)


def test_single_element_positive():
    assert sum_product([7]) == (7, 7)


def test_docstring_example():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_two_elements():
    assert sum_product([2, 3]) == (5, 6)


def test_negatives():
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_mixed_signs():
    assert sum_product([-1, 2, -3, 4]) == (2, 24)


def test_contains_zero():
    assert sum_product([1, 2, 0, 4]) == (7, 0)


def test_all_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


def test_ones():
    assert sum_product([1, 1, 1]) == (3, 1)


def test_larger_list():
    numbers = [1, 2, 3, 4, 5, 6]
    assert sum_product(numbers) == (21, 720)


def test_result_type():
    result = sum_product([1, 2, 3])
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert result[0] == 6
    assert result[1] == 6
