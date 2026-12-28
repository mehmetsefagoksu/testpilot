from solution import *


def test_empty_list():
    assert sum_product([]) == (0, 1)


def test_single_element():
    assert sum_product([5]) == (5, 5)


def test_single_zero():
    assert sum_product([0]) == (0, 0)


def test_docstring_example():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_two_elements():
    assert sum_product([3, 4]) == (7, 12)


def test_all_ones():
    assert sum_product([1, 1, 1, 1]) == (4, 1)


def test_with_zero():
    assert sum_product([1, 2, 0, 4]) == (7, 0)


def test_negatives():
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_mixed_signs():
    assert sum_product([-2, 3, -4]) == (-3, 24)


def test_negative_single():
    assert sum_product([-7]) == (-7, -7)


def test_zeros_only():
    assert sum_product([0, 0, 0]) == (0, 0)


def test_larger_list():
    numbers = [1, 2, 3, 4, 5]
    assert sum_product(numbers) == (15, 120)


def test_returns_tuple():
    result = sum_product([2, 3])
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert result == (5, 6)


def test_no_mutation_of_input():
    numbers = [1, 2, 3]
    sum_product(numbers)
    assert numbers == [1, 2, 3]


def test_negative_sum_positive_product():
    assert sum_product([-1, 2]) == (1, -2)
