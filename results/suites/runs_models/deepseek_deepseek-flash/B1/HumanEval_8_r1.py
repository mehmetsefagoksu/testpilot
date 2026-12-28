from solution import *


def test_empty_list():
    assert sum_product([]) == (0, 1)


def test_single_element():
    assert sum_product([5]) == (5, 5)


def test_single_zero():
    assert sum_product([0]) == (0, 0)


def test_single_negative():
    assert sum_product([-7]) == (-7, -7)


def test_docstring_example():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_two_elements():
    assert sum_product([2, 3]) == (5, 6)


def test_all_ones():
    assert sum_product([1, 1, 1, 1]) == (4, 1)


def test_contains_zero():
    assert sum_product([1, 0, 5]) == (6, 0)


def test_contains_zero_first():
    assert sum_product([0, 4, 4]) == (8, 0)


def test_negatives():
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_mixed_signs():
    assert sum_product([-2, 3, -4]) == (-3, 24)


def test_odd_number_of_negatives():
    assert sum_product([-1, -2, -3, -4]) == (-10, 24)


def test_larger_list():
    numbers = list(range(1, 11))
    assert sum_product(numbers) == (55, 3628800)


def test_returns_tuple():
    result = sum_product([1, 2])
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_does_not_mutate_input():
    numbers = [1, 2, 3]
    sum_product(numbers)
    assert numbers == [1, 2, 3]
