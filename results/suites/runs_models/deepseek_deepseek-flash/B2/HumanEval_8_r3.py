from solution import *


def test_empty_list():
    assert sum_product([]) == (0, 1)


def test_docstring_example():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_single_element():
    assert sum_product([5]) == (5, 5)


def test_single_zero():
    assert sum_product([0]) == (0, 0)


def test_single_one():
    assert sum_product([1]) == (1, 1)


def test_single_negative():
    assert sum_product([-3]) == (-3, -3)


def test_two_elements():
    assert sum_product([2, 3]) == (5, 6)


def test_negative_product_odd_count():
    assert sum_product([-1, 2, 3]) == (4, -6)


def test_negative_product_even_count():
    assert sum_product([-2, -3]) == (-5, 6)


def test_all_negatives():
    assert sum_product([-1, -2, -3, -4]) == (-10, 24)


def test_zero_in_list():
    assert sum_product([1, 2, 0, 4]) == (7, 0)


def test_zero_and_negatives():
    assert sum_product([-5, 0, 3]) == (-2, 0)


def test_ones():
    assert sum_product([1, 1, 1]) == (3, 1)


def test_return_type_and_tuple_length():
    result = sum_product([1, 2, 3])
    assert isinstance(result, tuple)
    assert len(result) == 2
    assert result == (6, 6)


def test_does_not_mutate_input():
    numbers = [1, 2, 3]
    sum_product(numbers)
    assert numbers == [1, 2, 3]


def test_longer_list():
    numbers = list(range(1, 11))
    assert sum_product(numbers) == (55, 3628800)
