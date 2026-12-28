import pytest
from solution import *


def test_example_from_docstring():
    assert add([4, 2, 6, 7]) == 2


def test_single_element_list():
    assert add([5]) == 0
    assert add([4]) == 0


def test_two_elements():
    assert add([3, 4]) == 4
    assert add([3, 5]) == 0
    assert add([4, 2]) == 2
    assert add([2, 3]) == 0


def test_three_elements_ignores_even_index():
    # only index 1 is considered
    assert add([4, 2, 6]) == 2
    assert add([5, 7, 8]) == 0


def test_four_elements():
    assert add([4, 2, 6, 7]) == 2
    assert add([1, 2, 3, 4]) == 6
    assert add([1, 1, 1, 1]) == 0
    assert add([1, 0, 1, 0]) == 0


def test_five_elements_odd_indices_1_and_3():
    assert add([1, 2, 3, 4, 5]) == 6
    assert add([1, 2, 3, 5, 4]) == 2
    assert add([1, 1, 3, 3, 5]) == 0


def test_zeros():
    assert add([0]) == 0
    assert add([0, 0]) == 0
    assert add([0, 0, 0, 0]) == 0


def test_negative_even_numbers():
    assert add([1, -2, 3, 4]) == 2
    assert add([1, -2, 3, -4]) == -6
    assert add([-1, -2]) == -2


def test_negative_odd_numbers_ignored():
    assert add([1, -3, 5, -7]) == 0


def test_all_even_list():
    # odd indices of [2,4,6,8,10] are 4 and 8
    assert add([2, 4, 6, 8, 10]) == 12


def test_all_odd_list():
    assert add([1, 3, 5, 7, 9]) == 0


def test_large_values():
    assert add([10**6, 10**6, 10**6, 10**6]) == 2 * 10**6


def test_long_list():
    lst = list(range(10))
    # odd indices: 1,3,5,7,9 -> only even ones 4? no: 1,3,5,7,9 are odd -> 0
    assert add(lst) == 0
    lst2 = [i * 2 for i in range(10)]
    # odd indices: 1,3,5,7,9 -> values 2,6,10,14,18 all even
    assert add(lst2) == 2 + 6 + 10 + 14 + 18
