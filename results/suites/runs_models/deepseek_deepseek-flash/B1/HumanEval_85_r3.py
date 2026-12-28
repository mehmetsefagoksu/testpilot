from solution import *


def test_example():
    assert add([4, 2, 6, 7]) == 2


def test_single_element():
    assert add([5]) == 0


def test_single_element_even():
    assert add([2]) == 0


def test_empty_list():
    assert add([]) == 0


def test_all_odd_at_odd_indices():
    assert add([1, 3, 5, 7]) == 0


def test_all_even_at_odd_indices():
    assert add([1, 2, 3, 4]) == 6


def test_mix():
    assert add([0, 1, 0, 2, 0, 4]) == 6


def test_multiple_even_and_odd():
    assert add([11, 22, 33, 44, 55, 66, 77]) == 132


def test_negative_even_at_odd_index():
    assert add([1, -2, 3, -4]) == -6


def test_negative_odd_at_odd_index():
    assert add([1, -3, 3, 4]) == 4


def test_zeros_at_odd_indices():
    assert add([7, 0, 9, 0]) == 0


def test_last_element_is_odd_index():
    assert add([5, 10]) == 10


def test_two_elements_odd_second():
    assert add([5, 3]) == 0


def test_zero_at_index_zero_even():
    assert add([0, 0]) == 0


def test_large_list():
    # lst = [1, 2, ..., 20]; odd indices hold 2, 4, 6, ..., 20 (all even)
    assert add(list(range(1, 21))) == sum(range(2, 21, 2))


def test_result_not_affected_by_even_elements_at_even_indices():
    assert add([2, 1, 4, 5, 6, 8]) == 8
