from solution import *


def test_add_example():
    assert add([4, 2, 6, 7]) == 2


def test_add_single_element():
    assert add([5]) == 0
    assert add([0]) == 0
    assert add([-2]) == 0


def test_add_two_elements():
    assert add([1, 2]) == 2
    assert add([1, 3]) == 0
    assert add([1, 0]) == 0
    assert add([1, -4]) == -4
    assert add([1, -3]) == 0


def test_add_all_even_at_odd_indices():
    assert add([1, 2, 1, 4, 1, 6]) == 12


def test_add_no_even_at_odd_indices():
    assert add([2, 1, 2, 3, 2, 5]) == 0


def test_add_mixed():
    assert add([1, 2, 3, 4, 5, 6, 7]) == 12
    assert add([10, 11, 12, 13, 14, 16]) == 29


def test_add_negatives_at_odd_indices():
    assert add([1, -2, 1, -4]) == -6
    assert add([0, -1, 0, -3]) == 0
    assert add([0, -2, 0, 3, 0, -8]) == -10


def test_add_zeros():
    assert add([0, 0, 0, 0, 0]) == 0
    assert add([1, 0, 2, 0]) == 0


def test_add_odd_length_last_index_even_not_counted():
    # index 4 is even, so its even value must be ignored
    assert add([1, 2, 3, 4, 100]) == 6


def test_add_even_length_last_index_odd_counted():
    # index 5 is odd, its even value must be counted
    assert add([1, 1, 1, 1, 1, 10]) == 10


def test_add_zeros_in_list():
    assert add([0, 0, 100]) == 0


def test_add_repeated_evens():
    assert add([0, 2, 0, 2, 0, 2]) == 6
    assert add([0, -2, 0, -2, 0, -2]) == -6


def test_add_big_values():
    assert add([0, 10**6, 0, 10**6]) == 2 * 10**6
