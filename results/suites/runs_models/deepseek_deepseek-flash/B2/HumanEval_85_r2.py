from solution import *


def test_docstring_example():
    assert add([4, 2, 6, 7]) == 2


def test_single_element_list():
    assert add([5]) == 0
    assert add([0]) == 0


def test_two_elements_odd_index_even():
    assert add([1, 2]) == 2


def test_two_elements_odd_index_odd():
    assert add([1, 3]) == 0


def test_all_even_at_odd_indices():
    assert add([0, 2, 0, 4, 0, 6]) == 12


def test_odd_values_at_odd_indices_ignored():
    assert add([1, 3, 5, 7, 9]) == 0


def test_even_values_at_even_indices_ignored():
    assert add([2, 0, 4, 0, 6]) == 0


def test_mixed_values():
    assert add([1, 2, 3, 4, 5]) == 6


def test_negative_even_at_odd_index():
    assert add([1, -2, 3, -4]) == -6


def test_negative_odd_at_odd_index():
    assert add([1, -3, 3, -5]) == 0


def test_zeros_at_odd_indices():
    assert add([1, 0, 1, 0]) == 0


def test_list_ending_on_odd_index():
    assert add([10, 8]) == 8


def test_list_ending_on_even_index():
    assert add([10, 8, 6]) == 8


def test_does_not_mutate_input():
    lst = [4, 2, 6, 7]
    assert add(lst) == 2
    assert lst == [4, 2, 6, 7]


def test_returns_int():
    assert isinstance(add([4, 2, 6, 7]), int)
    assert isinstance(add([1]), int)


def test_large_values():
    assert add([10**9, 10**12, -10**12, 2]) == 10**12 + 2
